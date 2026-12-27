using UnrealBuildTool;
public class JNUverse : ModuleRules {
 public JNUverse(ReadOnlyTargetRules t):base(t){
 PublicDependencyModuleNames.AddRange(new[]{"Core","CoreUObject","Engine","InputCore","ProceduralMeshComponent"});
 }
}
