# مكتبة cuanalytics للغة APL

مكتبة cuanalytics للغة APL. كلمات عربية للغة APL تلف حزمة Python الحقيقية `cuanalytics`.

## التثبيت

```
عمار مكتبة تحميل cuanalytics
```

أو من داخل مشروعك:

```apl
استورد cuanalytics
```

## الاستخدام

المكتبة بتلف حزمة Python اسمها `cuanalytics`، فلازم تكون متسطبة:

```
pip install cuanalytics
```

## الكلمات اللي بتضيفها

**178 عنصراً عربياً** (الدوال: 178، الثوابت: 0).

| الكلمة | تقابل في Python | النوع |
|---|---|---|
| `كواناليتيكس_بريبروسيسينج_سكال_سكال_بيانات` | `cuanalytics.preprocessing.scale.scale_data` | دالة |
| `كواناليتيكس_بريبروسيسينج_قسّم_قسّم_بيانات` | `cuanalytics.preprocessing.split.split_data` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري` | `cuanalytics.trees.decision_tree.SimpleDecisionTree` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_بريديكت` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.predict` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_بريديكت_بروبا` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.predict_proba` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_روليس` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.get_rules` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_سكور` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.get_score` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_فيتور_يمبورتانك` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.get_feature_importance` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_كونفوسيون_ماتريكس` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.get_confusion_matrix` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_ميتريكس` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.get_metrics` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_سكور` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.score` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_سوماري` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.summary` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_فيسواليز` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.visualize` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_فيسواليز_فيتوريس` | `cuanalytics.trees.decision_tree.SimpleDecisionTree.visualize_features` | دالة |
| `كواناليتيكس_تريس_ديسيسيون_تري_فيت_تري` | `cuanalytics.trees.decision_tree.fit_tree` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_بريست_كانسير_بيانات` | `cuanalytics.datasets.loaders.load_breast_cancer_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_داتاسيت` | `cuanalytics.datasets.loaders.load_dataset` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_ريل_يستات_بيانات` | `cuanalytics.datasets.loaders.load_real_estate_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_سمس_سبام_بيانات` | `cuanalytics.datasets.loaders.load_sms_spam_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_موشروم_بيانات` | `cuanalytics.datasets.loaders.load_mushroom_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_موفي_ريفيوس_بيانات` | `cuanalytics.datasets.loaders.load_movie_reviews_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_حمّل_يريس_بيانات` | `cuanalytics.datasets.loaders.load_iris_data` | دالة |
| `كواناليتيكس_داتاسيتس_لوديرس_قائمة_داتاسيتس` | `cuanalytics.datasets.loaders.list_datasets` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_فيت_لوجيت` | `cuanalytics.regression.logistic.fit_logit` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل` | `cuanalytics.regression.logistic.LogisticRegressionModel` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_بريديكت` | `cuanalytics.regression.logistic.LogisticRegressionModel.predict` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_بريديكت_بروبا` | `cuanalytics.regression.logistic.LogisticRegressionModel.predict_proba` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_سكور` | `cuanalytics.regression.logistic.LogisticRegressionModel.get_score` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_كونفوسيون_ماتريكس` | `cuanalytics.regression.logistic.LogisticRegressionModel.get_confusion_matrix` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_كويفيسينتس` | `cuanalytics.regression.logistic.LogisticRegressionModel.get_coefficients` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_ميتريكس` | `cuanalytics.regression.logistic.LogisticRegressionModel.get_metrics` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_سكور` | `cuanalytics.regression.logistic.LogisticRegressionModel.score` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_سوماري` | `cuanalytics.regression.logistic.LogisticRegressionModel.summary` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز` | `cuanalytics.regression.logistic.LogisticRegressionModel.visualize` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز_فيتوريس` | `cuanalytics.regression.logistic.LogisticRegressionModel.visualize_features` | دالة |
| `كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز_كل_فيتوريس` | `cuanalytics.regression.logistic.LogisticRegressionModel.visualize_all_features` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_فيت_لم` | `cuanalytics.regression.linear.fit_lm` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل` | `cuanalytics.regression.linear.LinearRegressionModel` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_بريديكت` | `cuanalytics.regression.linear.LinearRegressionModel.predict` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_سكور` | `cuanalytics.regression.linear.LinearRegressionModel.get_score` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_كويفيسينتس` | `cuanalytics.regression.linear.LinearRegressionModel.get_coefficients` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_ميتريكس` | `cuanalytics.regression.linear.LinearRegressionModel.get_metrics` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_يكواتيون` | `cuanalytics.regression.linear.LinearRegressionModel.get_equation` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_سكور` | `cuanalytics.regression.linear.LinearRegressionModel.score` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_سوماري` | `cuanalytics.regression.linear.LinearRegressionModel.summary` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز` | `cuanalytics.regression.linear.LinearRegressionModel.visualize` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز_فيتور` | `cuanalytics.regression.linear.LinearRegressionModel.visualize_feature` | دالة |
| `كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز_كل_فيتوريس` | `cuanalytics.regression.linear.LinearRegressionModel.visualize_all_features` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل` | `cuanalytics.svm.classifier.SVMModel` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_بريديكت` | `cuanalytics.svm.classifier.SVMModel.predict` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_بريديكت_بروبا` | `cuanalytics.svm.classifier.SVMModel.predict_proba` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_سكور` | `cuanalytics.svm.classifier.SVMModel.get_score` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_سوبورت_فيكتورس` | `cuanalytics.svm.classifier.SVMModel.get_support_vectors` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_كونفوسيون_ماتريكس` | `cuanalytics.svm.classifier.SVMModel.get_confusion_matrix` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_كويفيسينتس` | `cuanalytics.svm.classifier.SVMModel.get_coefficients` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_مارجين_ويدث` | `cuanalytics.svm.classifier.SVMModel.get_margin_width` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_ميتريكس` | `cuanalytics.svm.classifier.SVMModel.get_metrics` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_سكور` | `cuanalytics.svm.classifier.SVMModel.score` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_سوماري` | `cuanalytics.svm.classifier.SVMModel.summary` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_فيسواليز` | `cuanalytics.svm.classifier.SVMModel.visualize` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_SVM_موديل_فيسواليز_فيتوريس` | `cuanalytics.svm.classifier.SVMModel.visualize_features` | دالة |
| `كواناليتيكس_سفم_كلاسيفير_فيت_سفم` | `cuanalytics.svm.classifier.fit_svm` | دالة |
| `كواناليتيكس_سيميلاريتي_ميتريكس_جاكارد` | `cuanalytics.similarity.metrics.jaccard` | دالة |
| `كواناليتيكس_سيميلاريتي_ميتريكس_كوسين` | `cuanalytics.similarity.metrics.cosine` | دالة |
| `كواناليتيكس_سيميلاريتي_ميتريكس_مانهاتان` | `cuanalytics.similarity.metrics.manhattan` | دالة |
| `كواناليتيكس_سيميلاريتي_ميتريكس_يوكليدين` | `cuanalytics.similarity.metrics.euclidean` | دالة |
| `كواناليتيكس_فورمولا_الو_كاتيجوريكال_فروم_فورمولا` | `cuanalytics.formula.allow_categorical_from_formula` | دالة |
| `كواناليتيكس_فورمولا_موديل_فورمولا` | `cuanalytics.formula.ModelFormula` | دالة |
| `كواناليتيكس_فورمولا_موديل_فورمولا_ترانسفورم` | `cuanalytics.formula.ModelFormula.transform` | دالة |
| `كواناليتيكس_فورمولا_موديل_فورمولا_فاليدات_ريجريسيون_تارجيت` | `cuanalytics.formula.ModelFormula.validate_regression_target` | دالة |
| `كواناليتيكس_فورمولا_موديل_فورمولا_فاليدات_نوميريك_فيتوريس` | `cuanalytics.formula.ModelFormula.validate_numeric_features` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل` | `cuanalytics.clustering.kmeans.KMeansModel` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_بريديكت` | `cuanalytics.clustering.kmeans.KMeansModel.predict` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_جلب_ميتريكس` | `cuanalytics.clustering.kmeans.KMeansModel.get_metrics` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_ديسكريب_كلوستيرس` | `cuanalytics.clustering.kmeans.KMeansModel.describe_clusters` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_سكور` | `cuanalytics.clustering.kmeans.KMeansModel.score` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_سوماري` | `cuanalytics.clustering.kmeans.KMeansModel.summary` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_فيسواليز` | `cuanalytics.clustering.kmeans.KMeansModel.visualize` | دالة |
| `كواناليتيكس_كلوستيرينج_كمينس_فيت_كمينس` | `cuanalytics.clustering.kmeans.fit_kmeans` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_فيت_هيرارتشيكال` | `cuanalytics.clustering.hierarchical.fit_hierarchical` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_بريديكت` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.predict` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_جلب_ميتريكس` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.get_metrics` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_سكور` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.score` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_سوماري` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.summary` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_فيسواليز` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.visualize` | دالة |
| `كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_فيسواليز_كل_فيتوريس` | `cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.visualize_all_features` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل` | `cuanalytics.knn.regressor.KNNRegressorModel` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_بريديكت` | `cuanalytics.knn.regressor.KNNRegressorModel.predict` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_جلب_سكور` | `cuanalytics.knn.regressor.KNNRegressorModel.get_score` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_جلب_ميتريكس` | `cuanalytics.knn.regressor.KNNRegressorModel.get_metrics` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_سكور` | `cuanalytics.knn.regressor.KNNRegressorModel.score` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_سوماري` | `cuanalytics.knn.regressor.KNNRegressorModel.summary` | دالة |
| `كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_فيسواليز` | `cuanalytics.knn.regressor.KNNRegressorModel.visualize` | دالة |
| `كواناليتيكس_كن_ريجريسور_فيت_كن_ريجريسور` | `cuanalytics.knn.regressor.fit_knn_regressor` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل` | `cuanalytics.knn.classifier.KNNClassifierModel` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_بريديكت` | `cuanalytics.knn.classifier.KNNClassifierModel.predict` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_بريديكت_بروبا` | `cuanalytics.knn.classifier.KNNClassifierModel.predict_proba` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_سكور` | `cuanalytics.knn.classifier.KNNClassifierModel.get_score` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_كونفوسيون_ماتريكس` | `cuanalytics.knn.classifier.KNNClassifierModel.get_confusion_matrix` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_ميتريكس` | `cuanalytics.knn.classifier.KNNClassifierModel.get_metrics` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_سكور` | `cuanalytics.knn.classifier.KNNClassifierModel.score` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_سوماري` | `cuanalytics.knn.classifier.KNNClassifierModel.summary` | دالة |
| `كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_فيسواليز` | `cuanalytics.knn.classifier.KNNClassifierModel.visualize` | دالة |
| `كواناليتيكس_كن_كلاسيفير_فيت_كن_كلاسيفير` | `cuanalytics.knn.classifier.fit_knn_classifier` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل` | `cuanalytics.lda.discriminant.LDAModel` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_بريديكت` | `cuanalytics.lda.discriminant.LDAModel.predict` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_بريديكت_بروبا` | `cuanalytics.lda.discriminant.LDAModel.predict_proba` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_ترانسفورم` | `cuanalytics.lda.discriminant.LDAModel.transform` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_سكور` | `cuanalytics.lda.discriminant.LDAModel.get_score` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_فيتور_يمبورتانك` | `cuanalytics.lda.discriminant.LDAModel.get_feature_importance` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_كونفوسيون_ماتريكس` | `cuanalytics.lda.discriminant.LDAModel.get_confusion_matrix` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_ميتريكس` | `cuanalytics.lda.discriminant.LDAModel.get_metrics` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_سكور` | `cuanalytics.lda.discriminant.LDAModel.score` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_سوماري` | `cuanalytics.lda.discriminant.LDAModel.summary` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_فيسواليز` | `cuanalytics.lda.discriminant.LDAModel.visualize` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_فيسواليز_فيتوريس` | `cuanalytics.lda.discriminant.LDAModel.visualize_features` | دالة |
| `كواناليتيكس_لدا_ديسكريمينانت_فيت_لدا` | `cuanalytics.lda.discriminant.fit_lda` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_بلوت_بروفيت` | `cuanalytics.model_selection.plot_profit` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_بلوت_روك` | `cuanalytics.model_selection.plot_roc` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_بلوت_كومولاتيف_ريسبونس` | `cuanalytics.model_selection.plot_cumulative_response` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_بلوت_ليرنينج_كورفيس` | `cuanalytics.model_selection.plot_learning_curves` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_بلوت_ليفت` | `cuanalytics.model_selection.plot_lift` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_جريد_سيرتش_كف` | `cuanalytics.model_selection.grid_search_cv` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كالكولات_كورف` | `cuanalytics.model_selection.calculate_curve` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كروس_فاليدات` | `cuanalytics.model_selection.cross_validate` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة` | `cuanalytics.model_selection.CurveAnalysisResult` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_بروفيت` | `cuanalytics.model_selection.CurveAnalysisResult.get_profit` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_روك` | `cuanalytics.model_selection.CurveAnalysisResult.get_roc` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_كومولاتيف_ريسبونس` | `cuanalytics.model_selection.CurveAnalysisResult.get_cumulative_response` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_ليفت` | `cuanalytics.model_selection.CurveAnalysisResult.get_lift` | دالة |
| `كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_سوماري_تابل` | `cuanalytics.model_selection.CurveAnalysisResult.summary_table` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_إلى_داتافرام` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix.to_dataframe` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_جلب_ميتريكس` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix.get_metrics` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_جلب_يكسبيكتيد_قيمة` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix.get_expected_value` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_سوماري` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix.summary` | دالة |
| `كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_فروم_ماتريكس` | `cuanalytics.metrics.confusion_matrix.ConfusionMatrix.from_matrix` | دالة |
| `كواناليتيكس_ن_نيورالنيت_فيت_ن` | `cuanalytics.nn.neuralnet.fit_nn` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل` | `cuanalytics.nn.neuralnet.NeuralNetModel` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_بريديكت` | `cuanalytics.nn.neuralnet.NeuralNetModel.predict` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_بريديكت_بروبا` | `cuanalytics.nn.neuralnet.NeuralNetModel.predict_proba` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_سكور` | `cuanalytics.nn.neuralnet.NeuralNetModel.get_score` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_كونفوسيون_ماتريكس` | `cuanalytics.nn.neuralnet.NeuralNetModel.get_confusion_matrix` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_ميتريكس` | `cuanalytics.nn.neuralnet.NeuralNetModel.get_metrics` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_سكور` | `cuanalytics.nn.neuralnet.NeuralNetModel.score` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_سوماري` | `cuanalytics.nn.neuralnet.NeuralNetModel.summary` | دالة |
| `كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_فيسواليز` | `cuanalytics.nn.neuralnet.NeuralNetModel.visualize` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_فيت_توبيك_لدا` | `cuanalytics.text.topic_lda.fit_topic_lda` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_بريديكت` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.predict` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_بريديكت_بروبا` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.predict_proba` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم_كويري` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform_query` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم_نص` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform_text` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_توب_تيرمس` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.top_terms` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_توب_تيرمس_حسب_توبيك` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.top_terms_by_topic` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_جلب_ميتريكس` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.get_metrics` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ديسكريب_توبيكس` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.describe_topics` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_سكور` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.score` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_سوماري` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.summary` | دالة |
| `كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_فيسواليز` | `cuanalytics.text.topic_lda.LatentDirichletAllocationModel.visualize` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_فيت_نص_فيكتوريزير` | `cuanalytics.text.vectorizer.fit_text_vectorizer` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير` | `cuanalytics.text.vectorizer.TextVectorizer` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم` | `cuanalytics.text.vectorizer.TextVectorizer.transform` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم_كويري` | `cuanalytics.text.vectorizer.TextVectorizer.transform_query` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم_نص` | `cuanalytics.text.vectorizer.TextVectorizer.transform_text` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_توب_تيرمس` | `cuanalytics.text.vectorizer.TextVectorizer.top_terms` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_توب_تيرمس_حسب_كلاس` | `cuanalytics.text.vectorizer.TextVectorizer.top_terms_by_class` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_جلب_فيتور_ناميس` | `cuanalytics.text.vectorizer.TextVectorizer.get_feature_names` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_سوماري` | `cuanalytics.text.vectorizer.TextVectorizer.summary` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_سيميلاريتي_سيرتش` | `cuanalytics.text.vectorizer.TextVectorizer.similarity_search` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_فيت` | `cuanalytics.text.vectorizer.TextVectorizer.fit` | دالة |
| `كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_فيت_ترانسفورم` | `cuanalytics.text.vectorizer.TextVectorizer.fit_transform` | دالة |
| `كواناليتيكس_ينتروبي_فيسواليزاتيون_بلوت_ينتروبي` | `cuanalytics.entropy.visualization.plot_entropy` | دالة |
| `كواناليتيكس_ينتروبي_فيسواليزاتيون_بلوت_ينتروبي_ريكتانجليس` | `cuanalytics.entropy.visualization.plot_entropy_rectangles` | دالة |
| `كواناليتيكس_ينتروبي_ميتريكس_كالكولات_ينتروبي` | `cuanalytics.entropy.metrics.calculate_entropy` | دالة |
| `كواناليتيكس_ينتروبي_ميتريكس_ينفورماتيون_جين` | `cuanalytics.entropy.metrics.information_gain` | دالة |
