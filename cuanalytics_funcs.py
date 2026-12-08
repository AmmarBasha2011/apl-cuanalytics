"""مولّد تلقائياً — مكتبة cuanalytics لـ APL.

مكتبة cuanalytics للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية cuanalytics، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

CUANALYTICS_FUNCS = {
    "كواناليتيكس_بريبروسيسينج_سكال_سكال_بيانات": "cuanalytics.preprocessing.scale.scale_data",
    "كواناليتيكس_بريبروسيسينج_قسّم_قسّم_بيانات": "cuanalytics.preprocessing.split.split_data",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري": "cuanalytics.trees.decision_tree.SimpleDecisionTree",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_بريديكت": "cuanalytics.trees.decision_tree.SimpleDecisionTree.predict",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_بريديكت_بروبا": "cuanalytics.trees.decision_tree.SimpleDecisionTree.predict_proba",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_روليس": "cuanalytics.trees.decision_tree.SimpleDecisionTree.get_rules",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_سكور": "cuanalytics.trees.decision_tree.SimpleDecisionTree.get_score",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_فيتور_يمبورتانك": "cuanalytics.trees.decision_tree.SimpleDecisionTree.get_feature_importance",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_كونفوسيون_ماتريكس": "cuanalytics.trees.decision_tree.SimpleDecisionTree.get_confusion_matrix",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_جلب_ميتريكس": "cuanalytics.trees.decision_tree.SimpleDecisionTree.get_metrics",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_سكور": "cuanalytics.trees.decision_tree.SimpleDecisionTree.score",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_سوماري": "cuanalytics.trees.decision_tree.SimpleDecisionTree.summary",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_فيسواليز": "cuanalytics.trees.decision_tree.SimpleDecisionTree.visualize",
    "كواناليتيكس_تريس_ديسيسيون_تري_سيمبل_ديسيسيون_تري_فيسواليز_فيتوريس": "cuanalytics.trees.decision_tree.SimpleDecisionTree.visualize_features",
    "كواناليتيكس_تريس_ديسيسيون_تري_فيت_تري": "cuanalytics.trees.decision_tree.fit_tree",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_بريست_كانسير_بيانات": "cuanalytics.datasets.loaders.load_breast_cancer_data",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_داتاسيت": "cuanalytics.datasets.loaders.load_dataset",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_ريل_يستات_بيانات": "cuanalytics.datasets.loaders.load_real_estate_data",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_سمس_سبام_بيانات": "cuanalytics.datasets.loaders.load_sms_spam_data",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_موشروم_بيانات": "cuanalytics.datasets.loaders.load_mushroom_data",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_موفي_ريفيوس_بيانات": "cuanalytics.datasets.loaders.load_movie_reviews_data",
    "كواناليتيكس_داتاسيتس_لوديرس_حمّل_يريس_بيانات": "cuanalytics.datasets.loaders.load_iris_data",
    "كواناليتيكس_داتاسيتس_لوديرس_قائمة_داتاسيتس": "cuanalytics.datasets.loaders.list_datasets",
    "كواناليتيكس_ريجريسيون_لوجيستيك_فيت_لوجيت": "cuanalytics.regression.logistic.fit_logit",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل": "cuanalytics.regression.logistic.LogisticRegressionModel",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_بريديكت": "cuanalytics.regression.logistic.LogisticRegressionModel.predict",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_بريديكت_بروبا": "cuanalytics.regression.logistic.LogisticRegressionModel.predict_proba",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_سكور": "cuanalytics.regression.logistic.LogisticRegressionModel.get_score",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_كونفوسيون_ماتريكس": "cuanalytics.regression.logistic.LogisticRegressionModel.get_confusion_matrix",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_كويفيسينتس": "cuanalytics.regression.logistic.LogisticRegressionModel.get_coefficients",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_جلب_ميتريكس": "cuanalytics.regression.logistic.LogisticRegressionModel.get_metrics",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_سكور": "cuanalytics.regression.logistic.LogisticRegressionModel.score",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_سوماري": "cuanalytics.regression.logistic.LogisticRegressionModel.summary",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز": "cuanalytics.regression.logistic.LogisticRegressionModel.visualize",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز_فيتوريس": "cuanalytics.regression.logistic.LogisticRegressionModel.visualize_features",
    "كواناليتيكس_ريجريسيون_لوجيستيك_لوجيستيك_ريجريسيون_موديل_فيسواليز_كل_فيتوريس": "cuanalytics.regression.logistic.LogisticRegressionModel.visualize_all_features",
    "كواناليتيكس_ريجريسيون_لينير_فيت_لم": "cuanalytics.regression.linear.fit_lm",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل": "cuanalytics.regression.linear.LinearRegressionModel",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_بريديكت": "cuanalytics.regression.linear.LinearRegressionModel.predict",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_سكور": "cuanalytics.regression.linear.LinearRegressionModel.get_score",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_كويفيسينتس": "cuanalytics.regression.linear.LinearRegressionModel.get_coefficients",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_ميتريكس": "cuanalytics.regression.linear.LinearRegressionModel.get_metrics",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_جلب_يكواتيون": "cuanalytics.regression.linear.LinearRegressionModel.get_equation",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_سكور": "cuanalytics.regression.linear.LinearRegressionModel.score",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_سوماري": "cuanalytics.regression.linear.LinearRegressionModel.summary",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز": "cuanalytics.regression.linear.LinearRegressionModel.visualize",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز_فيتور": "cuanalytics.regression.linear.LinearRegressionModel.visualize_feature",
    "كواناليتيكس_ريجريسيون_لينير_لينير_ريجريسيون_موديل_فيسواليز_كل_فيتوريس": "cuanalytics.regression.linear.LinearRegressionModel.visualize_all_features",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل": "cuanalytics.svm.classifier.SVMModel",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_بريديكت": "cuanalytics.svm.classifier.SVMModel.predict",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_بريديكت_بروبا": "cuanalytics.svm.classifier.SVMModel.predict_proba",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_سكور": "cuanalytics.svm.classifier.SVMModel.get_score",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_سوبورت_فيكتورس": "cuanalytics.svm.classifier.SVMModel.get_support_vectors",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_كونفوسيون_ماتريكس": "cuanalytics.svm.classifier.SVMModel.get_confusion_matrix",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_كويفيسينتس": "cuanalytics.svm.classifier.SVMModel.get_coefficients",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_مارجين_ويدث": "cuanalytics.svm.classifier.SVMModel.get_margin_width",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_جلب_ميتريكس": "cuanalytics.svm.classifier.SVMModel.get_metrics",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_سكور": "cuanalytics.svm.classifier.SVMModel.score",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_سوماري": "cuanalytics.svm.classifier.SVMModel.summary",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_فيسواليز": "cuanalytics.svm.classifier.SVMModel.visualize",
    "كواناليتيكس_سفم_كلاسيفير_SVM_موديل_فيسواليز_فيتوريس": "cuanalytics.svm.classifier.SVMModel.visualize_features",
    "كواناليتيكس_سفم_كلاسيفير_فيت_سفم": "cuanalytics.svm.classifier.fit_svm",
    "كواناليتيكس_سيميلاريتي_ميتريكس_جاكارد": "cuanalytics.similarity.metrics.jaccard",
    "كواناليتيكس_سيميلاريتي_ميتريكس_كوسين": "cuanalytics.similarity.metrics.cosine",
    "كواناليتيكس_سيميلاريتي_ميتريكس_مانهاتان": "cuanalytics.similarity.metrics.manhattan",
    "كواناليتيكس_سيميلاريتي_ميتريكس_يوكليدين": "cuanalytics.similarity.metrics.euclidean",
    "كواناليتيكس_فورمولا_الو_كاتيجوريكال_فروم_فورمولا": "cuanalytics.formula.allow_categorical_from_formula",
    "كواناليتيكس_فورمولا_موديل_فورمولا": "cuanalytics.formula.ModelFormula",
    "كواناليتيكس_فورمولا_موديل_فورمولا_ترانسفورم": "cuanalytics.formula.ModelFormula.transform",
    "كواناليتيكس_فورمولا_موديل_فورمولا_فاليدات_ريجريسيون_تارجيت": "cuanalytics.formula.ModelFormula.validate_regression_target",
    "كواناليتيكس_فورمولا_موديل_فورمولا_فاليدات_نوميريك_فيتوريس": "cuanalytics.formula.ModelFormula.validate_numeric_features",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل": "cuanalytics.clustering.kmeans.KMeansModel",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_بريديكت": "cuanalytics.clustering.kmeans.KMeansModel.predict",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_جلب_ميتريكس": "cuanalytics.clustering.kmeans.KMeansModel.get_metrics",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_ديسكريب_كلوستيرس": "cuanalytics.clustering.kmeans.KMeansModel.describe_clusters",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_سكور": "cuanalytics.clustering.kmeans.KMeansModel.score",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_سوماري": "cuanalytics.clustering.kmeans.KMeansModel.summary",
    "كواناليتيكس_كلوستيرينج_كمينس_K_مينس_موديل_فيسواليز": "cuanalytics.clustering.kmeans.KMeansModel.visualize",
    "كواناليتيكس_كلوستيرينج_كمينس_فيت_كمينس": "cuanalytics.clustering.kmeans.fit_kmeans",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_فيت_هيرارتشيكال": "cuanalytics.clustering.hierarchical.fit_hierarchical",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_بريديكت": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.predict",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_جلب_ميتريكس": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.get_metrics",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_سكور": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.score",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_سوماري": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.summary",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_فيسواليز": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.visualize",
    "كواناليتيكس_كلوستيرينج_هيرارتشيكال_هيرارتشيكال_كلوستيرينج_موديل_فيسواليز_كل_فيتوريس": "cuanalytics.clustering.hierarchical.HierarchicalClusteringModel.visualize_all_features",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل": "cuanalytics.knn.regressor.KNNRegressorModel",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_بريديكت": "cuanalytics.knn.regressor.KNNRegressorModel.predict",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_جلب_سكور": "cuanalytics.knn.regressor.KNNRegressorModel.get_score",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_جلب_ميتريكس": "cuanalytics.knn.regressor.KNNRegressorModel.get_metrics",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_سكور": "cuanalytics.knn.regressor.KNNRegressorModel.score",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_سوماري": "cuanalytics.knn.regressor.KNNRegressorModel.summary",
    "كواناليتيكس_كن_ريجريسور_KNN_ريجريسور_موديل_فيسواليز": "cuanalytics.knn.regressor.KNNRegressorModel.visualize",
    "كواناليتيكس_كن_ريجريسور_فيت_كن_ريجريسور": "cuanalytics.knn.regressor.fit_knn_regressor",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل": "cuanalytics.knn.classifier.KNNClassifierModel",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_بريديكت": "cuanalytics.knn.classifier.KNNClassifierModel.predict",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_بريديكت_بروبا": "cuanalytics.knn.classifier.KNNClassifierModel.predict_proba",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_سكور": "cuanalytics.knn.classifier.KNNClassifierModel.get_score",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_كونفوسيون_ماتريكس": "cuanalytics.knn.classifier.KNNClassifierModel.get_confusion_matrix",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_جلب_ميتريكس": "cuanalytics.knn.classifier.KNNClassifierModel.get_metrics",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_سكور": "cuanalytics.knn.classifier.KNNClassifierModel.score",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_سوماري": "cuanalytics.knn.classifier.KNNClassifierModel.summary",
    "كواناليتيكس_كن_كلاسيفير_KNN_كلاسيفير_موديل_فيسواليز": "cuanalytics.knn.classifier.KNNClassifierModel.visualize",
    "كواناليتيكس_كن_كلاسيفير_فيت_كن_كلاسيفير": "cuanalytics.knn.classifier.fit_knn_classifier",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل": "cuanalytics.lda.discriminant.LDAModel",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_بريديكت": "cuanalytics.lda.discriminant.LDAModel.predict",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_بريديكت_بروبا": "cuanalytics.lda.discriminant.LDAModel.predict_proba",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_ترانسفورم": "cuanalytics.lda.discriminant.LDAModel.transform",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_سكور": "cuanalytics.lda.discriminant.LDAModel.get_score",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_فيتور_يمبورتانك": "cuanalytics.lda.discriminant.LDAModel.get_feature_importance",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_كونفوسيون_ماتريكس": "cuanalytics.lda.discriminant.LDAModel.get_confusion_matrix",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_جلب_ميتريكس": "cuanalytics.lda.discriminant.LDAModel.get_metrics",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_سكور": "cuanalytics.lda.discriminant.LDAModel.score",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_سوماري": "cuanalytics.lda.discriminant.LDAModel.summary",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_فيسواليز": "cuanalytics.lda.discriminant.LDAModel.visualize",
    "كواناليتيكس_لدا_ديسكريمينانت_LDA_موديل_فيسواليز_فيتوريس": "cuanalytics.lda.discriminant.LDAModel.visualize_features",
    "كواناليتيكس_لدا_ديسكريمينانت_فيت_لدا": "cuanalytics.lda.discriminant.fit_lda",
    "كواناليتيكس_موديل_سيليكتيون_بلوت_بروفيت": "cuanalytics.model_selection.plot_profit",
    "كواناليتيكس_موديل_سيليكتيون_بلوت_روك": "cuanalytics.model_selection.plot_roc",
    "كواناليتيكس_موديل_سيليكتيون_بلوت_كومولاتيف_ريسبونس": "cuanalytics.model_selection.plot_cumulative_response",
    "كواناليتيكس_موديل_سيليكتيون_بلوت_ليرنينج_كورفيس": "cuanalytics.model_selection.plot_learning_curves",
    "كواناليتيكس_موديل_سيليكتيون_بلوت_ليفت": "cuanalytics.model_selection.plot_lift",
    "كواناليتيكس_موديل_سيليكتيون_جريد_سيرتش_كف": "cuanalytics.model_selection.grid_search_cv",
    "كواناليتيكس_موديل_سيليكتيون_كالكولات_كورف": "cuanalytics.model_selection.calculate_curve",
    "كواناليتيكس_موديل_سيليكتيون_كروس_فاليدات": "cuanalytics.model_selection.cross_validate",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة": "cuanalytics.model_selection.CurveAnalysisResult",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_بروفيت": "cuanalytics.model_selection.CurveAnalysisResult.get_profit",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_روك": "cuanalytics.model_selection.CurveAnalysisResult.get_roc",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_كومولاتيف_ريسبونس": "cuanalytics.model_selection.CurveAnalysisResult.get_cumulative_response",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_جلب_ليفت": "cuanalytics.model_selection.CurveAnalysisResult.get_lift",
    "كواناليتيكس_موديل_سيليكتيون_كورف_اناليسيس_نتيجة_سوماري_تابل": "cuanalytics.model_selection.CurveAnalysisResult.summary_table",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_إلى_داتافرام": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix.to_dataframe",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_جلب_ميتريكس": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix.get_metrics",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_جلب_يكسبيكتيد_قيمة": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix.get_expected_value",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_سوماري": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix.summary",
    "كواناليتيكس_ميتريكس_كونفوسيون_ماتريكس_كونفوسيون_ماتريكس_فروم_ماتريكس": "cuanalytics.metrics.confusion_matrix.ConfusionMatrix.from_matrix",
    "كواناليتيكس_ن_نيورالنيت_فيت_ن": "cuanalytics.nn.neuralnet.fit_nn",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل": "cuanalytics.nn.neuralnet.NeuralNetModel",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_بريديكت": "cuanalytics.nn.neuralnet.NeuralNetModel.predict",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_بريديكت_بروبا": "cuanalytics.nn.neuralnet.NeuralNetModel.predict_proba",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_سكور": "cuanalytics.nn.neuralnet.NeuralNetModel.get_score",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_كونفوسيون_ماتريكس": "cuanalytics.nn.neuralnet.NeuralNetModel.get_confusion_matrix",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_جلب_ميتريكس": "cuanalytics.nn.neuralnet.NeuralNetModel.get_metrics",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_سكور": "cuanalytics.nn.neuralnet.NeuralNetModel.score",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_سوماري": "cuanalytics.nn.neuralnet.NeuralNetModel.summary",
    "كواناليتيكس_ن_نيورالنيت_نيورال_نيت_موديل_فيسواليز": "cuanalytics.nn.neuralnet.NeuralNetModel.visualize",
    "كواناليتيكس_نص_توبيك_لدا_فيت_توبيك_لدا": "cuanalytics.text.topic_lda.fit_topic_lda",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_بريديكت": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.predict",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_بريديكت_بروبا": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.predict_proba",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم_كويري": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform_query",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ترانسفورم_نص": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.transform_text",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_توب_تيرمس": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.top_terms",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_توب_تيرمس_حسب_توبيك": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.top_terms_by_topic",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_جلب_ميتريكس": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.get_metrics",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_ديسكريب_توبيكس": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.describe_topics",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_سكور": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.score",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_سوماري": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.summary",
    "كواناليتيكس_نص_توبيك_لدا_لاتينت_ديريتشليت_الوكاتيون_موديل_فيسواليز": "cuanalytics.text.topic_lda.LatentDirichletAllocationModel.visualize",
    "كواناليتيكس_نص_فيكتوريزير_فيت_نص_فيكتوريزير": "cuanalytics.text.vectorizer.fit_text_vectorizer",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير": "cuanalytics.text.vectorizer.TextVectorizer",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم": "cuanalytics.text.vectorizer.TextVectorizer.transform",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم_كويري": "cuanalytics.text.vectorizer.TextVectorizer.transform_query",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_ترانسفورم_نص": "cuanalytics.text.vectorizer.TextVectorizer.transform_text",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_توب_تيرمس": "cuanalytics.text.vectorizer.TextVectorizer.top_terms",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_توب_تيرمس_حسب_كلاس": "cuanalytics.text.vectorizer.TextVectorizer.top_terms_by_class",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_جلب_فيتور_ناميس": "cuanalytics.text.vectorizer.TextVectorizer.get_feature_names",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_سوماري": "cuanalytics.text.vectorizer.TextVectorizer.summary",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_سيميلاريتي_سيرتش": "cuanalytics.text.vectorizer.TextVectorizer.similarity_search",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_فيت": "cuanalytics.text.vectorizer.TextVectorizer.fit",
    "كواناليتيكس_نص_فيكتوريزير_نص_فيكتوريزير_فيت_ترانسفورم": "cuanalytics.text.vectorizer.TextVectorizer.fit_transform",
    "كواناليتيكس_ينتروبي_فيسواليزاتيون_بلوت_ينتروبي": "cuanalytics.entropy.visualization.plot_entropy",
    "كواناليتيكس_ينتروبي_فيسواليزاتيون_بلوت_ينتروبي_ريكتانجليس": "cuanalytics.entropy.visualization.plot_entropy_rectangles",
    "كواناليتيكس_ينتروبي_ميتريكس_كالكولات_ينتروبي": "cuanalytics.entropy.metrics.calculate_entropy",
    "كواناليتيكس_ينتروبي_ميتريكس_ينفورماتيون_جين": "cuanalytics.entropy.metrics.information_gain",
}

CUANALYTICS_CONSTS = {
}

IMPORT_MODULES = ['cuanalytics', 'cuanalytics.clustering.hierarchical', 'cuanalytics.clustering.kmeans', 'cuanalytics.datasets.loaders', 'cuanalytics.entropy.metrics', 'cuanalytics.entropy.visualization', 'cuanalytics.formula', 'cuanalytics.knn.classifier', 'cuanalytics.knn.regressor', 'cuanalytics.lda.discriminant', 'cuanalytics.metrics.confusion_matrix', 'cuanalytics.model_selection', 'cuanalytics.nn.neuralnet', 'cuanalytics.preprocessing.scale', 'cuanalytics.preprocessing.split', 'cuanalytics.regression.linear', 'cuanalytics.regression.logistic', 'cuanalytics.similarity.metrics', 'cuanalytics.svm.classifier', 'cuanalytics.text.topic_lda', 'cuanalytics.text.vectorizer', 'cuanalytics.trees.decision_tree']
IMPORT_CHECK = r"(?<![\w.])(?:cuanalytics)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

CUANALYTICS_HELP = [
    "# cuanalytics - مكتبة cuanalytics للغة APL",
]

_CUANALYTICS_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _cuanalytics_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in CUANALYTICS_CONSTS:
        return CUANALYTICS_CONSTS[word]
    if word in CUANALYTICS_FUNCS:
        return CUANALYTICS_FUNCS[word] + (open_paren or "")
    return match.group(0)


def CUANALYTICS_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _CUANALYTICS_TOKEN.sub(_cuanalytics_replace, text)
