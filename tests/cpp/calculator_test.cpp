#include <gtest/gtest.h>

#include "my_project.hpp"

namespace my_project {
namespace testing {

class CalculatorTest : public ::testing::Test {
   protected:
    Calculator calculator;
};

TEST_F(CalculatorTest, AddTest) {
    // 정수 덧셈 테스트
    EXPECT_DOUBLE_EQ(calculator.add(2.0, 3.0), 5.0);

    // 음수 덧셈 테스트
    EXPECT_DOUBLE_EQ(calculator.add(-2.0, 3.0), 1.0);

    // 소수점 덧셈 테스트
    EXPECT_DOUBLE_EQ(calculator.add(2.5, 3.7), 6.2);
}

TEST_F(CalculatorTest, SubtractTest) {
    // 정수 뺄셈 테스트
    EXPECT_DOUBLE_EQ(calculator.subtract(5.0, 3.0), 2.0);

    // 음수 뺄셈 테스트
    EXPECT_DOUBLE_EQ(calculator.subtract(-2.0, 3.0), -5.0);

    // 소수점 뺄셈 테스트
    EXPECT_DOUBLE_EQ(calculator.subtract(5.5, 2.2), 3.3);
}

}  // namespace testing
}  // namespace my_project
