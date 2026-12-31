{
  description = "Pinned manuscript toolchain for AME verification";

  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-unstable";

  outputs = { self, nixpkgs }:
    let
      systems = [ "x86_64-linux" "aarch64-linux" ];
      forAllSystems = f: nixpkgs.lib.genAttrs systems (system: f system);
    in {
      devShells = forAllSystems (system:
        let
          pkgs = import nixpkgs { inherit system; };
          basePackages = with pkgs; [
            texliveFull poppler-utils git coreutils gnumake diffutils gnugrep python3
          ];
        in {
          manuscript = pkgs.mkShell { packages = basePackages; };
          default = pkgs.mkShell { packages = basePackages; };
        });
    };
}
