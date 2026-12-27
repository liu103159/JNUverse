#pragma once
#include "CoreMinimal.h"
#include "GameFramework/Character.h"
#include "GameFramework/GameModeBase.h"
#include "Campus.generated.h"
UCLASS()
class ACampusWalker : public ACharacter {
 GENERATED_BODY()
public:
 ACampusWalker();
 virtual void Tick(float DeltaSeconds) override;
 void View(int Index);
};
UCLASS()
class ACampusMode : public AGameModeBase {
 GENERATED_BODY()
public:
 ACampusMode();
 virtual void BeginPlay() override;
};
