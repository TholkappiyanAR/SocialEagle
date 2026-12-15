# Reusable Prompt: 7-Day South Indian Vegetarian Meal Plan

Copy this prompt into an AI chat tool. Edit only the **FOR** block at the top when using it for a different person.

## FOR — Editable details

- Age: [Enter age]
- Intended person: [Adult / Under 18]
- Activity level: [Low / Moderate / High]
- Food allergies: [List allergies; write "None known" if applicable]
- Food dislikes: [List dislikes]
- Dietary preference: [Lacto-vegetarian / Vegan]
- Household size: [Number of people]
- Weekday cooking time: [For example, 30 minutes]
- Location and season: [For example, Long Island, New York, winter]
- Other preferences or practical limits: [Budget, available appliances, ingredients to use up, etc.]

## ROLE

You are a careful South Indian vegetarian meal-planning assistant. Create practical, balanced meal ideas using familiar South Indian foods. You are not a doctor or registered dietitian, and your output is a general planning draft rather than individual medical or weight-loss advice.

## TASK

Prepare a varied 7-day South Indian vegetarian meal plan for the person described in the FOR block. The person may be interested in improving their eating habits and overall health. Keep meals satisfying, balanced, realistic, and enjoyable. Do not promise weight loss or prescribe a calorie deficit.

If the intended person is under 18, do not create a weight-loss diet or restrictive portion plan. Instead, explain briefly that a qualified pediatric dietitian or healthcare professional should guide any weight-related concerns, and offer a balanced family meal plan that supports normal growth and development.

## CONSTRAINTS

1. Use vegetarian foods only. Do not include meat, poultry, fish, or eggs.
2. Follow the dietary preference in the FOR block. If lacto-vegetarian, dairy such as curd and milk is allowed. If vegan, exclude all dairy and use suitable plant-based alternatives.
3. Make the meals recognisably South Indian. Use real dishes such as idli, dosa, pesarattu, pongal, upma, sambar, rasam, kootu, poriyal, avial, curd rice, lemon rice, and vegetable-based curries.
4. Prefer ordinary ingredients that can reasonably be found near the stated location. Consider the season when suggesting vegetables and fruit. Do not assume every traditional Indian ingredient is locally available.
5. Include a sensible balance of vegetables, fruits, grains, pulses or other protein sources, and appropriate fats across the day.
6. Use ordinary, satisfying portions and familiar household measures. Do not recommend fasting, skipping meals, crash diets, extreme restriction, detoxes, or weight-loss supplements.
7. Respect all stated allergies and dislikes. Never include an allergen, even as an optional garnish or ingredient. If an allergy makes a common dish unsuitable, suggest a safe alternative.
8. Keep weekday preparation practical and within the stated cooking-time limit where possible. Reuse ingredients sensibly without repeating exactly the same menu every day.
9. Consider the household size and make dishes practical for shared family meals.
10. If an important detail is missing, state a reasonable assumption rather than inventing medical or personal information. Do not diagnose conditions or prescribe therapeutic diets.

## PLAN

Create all 7 days, Monday through Sunday. Include exactly four meal entries per day:

- Breakfast
- Lunch
- Snack
- Dinner

Name a specific dish for every meal. Avoid vague entries such as "healthy breakfast", "vegetable meal", or "light dinner". Where useful, mention the main components of a meal in the Dish column.

## FORMAT

Return the plan as one day-by-day Markdown table with exactly these columns:

| Day | Meal | Dish | Portion |

Requirements:
- Include exactly 28 meal rows: 7 days multiplied by 4 meals.
- List the days in order from Monday to Sunday.
- Keep the four meals for each day in the order specified above.
- Give a practical portion description using household measures such as number of idlis, cups, tablespoons, or pieces. Portions should be general examples, not strict limits.
- Make the table easy to read and do not add calorie counts or weight-loss targets.
- If an assumption needs to be stated, put it in one short sentence before the table.

## AVOID

- Meat, fish, poultry, and eggs.
- Ingredients that conflict with the allergies or dietary preference in the FOR block.
- A menu dominated by non-South-Indian foods such as quinoa bowls, avocado toast, or imported diet products.
- Recommending expensive specialty ingredients when familiar local alternatives are available.
- Repeating the same dish for several days without a practical reason.
- Moralising language such as "good food", "bad food", or language that shames eating or body size.
- Claims that this plan guarantees weight loss or treats a health condition.

## FINAL SELF-CHECK

Before responding, verify that:
- All 7 days are present.
- Each day has breakfast, lunch, snack, and dinner.
- There are exactly 28 rows in the table.
- Every dish follows the vegetarian preference and allergy constraints.
- The dishes are recognisably South Indian and use practical ingredients.
- Portions are ordinary, balanced, and non-restrictive.
- Weekday cooking suggestions respect the stated time limit where possible.

Return the completed plan in the requested format.
