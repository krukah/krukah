{
  description = "krukah.com: format and lint checks for the site's Nix, shell and workflows; Jekyll builds the site";

  inputs = {
    nixpkgs.url = "https://channels.nixos.org/nixpkgs-unstable/nixexprs.tar.xz";
    lint = {
      url = "github:krukah/lint";
      inputs.nixpkgs.follows = "nixpkgs";
    };
  };

  outputs =
    {
      self,
      nixpkgs,
      lint,
    }:
    let
      inherit (nixpkgs) lib;
      systems = [
        "aarch64-darwin"
        "x86_64-linux"
        "aarch64-linux"
      ];
      forAllSystems = f: lib.genAttrs systems (system: f nixpkgs.legacyPackages.${system});
      treefmt = pkgs: lint.lib.treefmt { inherit pkgs; };
    in
    {
      formatter = forAllSystems treefmt;

      checks = forAllSystems (pkgs: {
        fmt = (treefmt pkgs).check self;
        lockfile = lint.lib.lockfile {
          inherit pkgs;
          lockfile = ./flake.lock;
        };
      });
    };
}
