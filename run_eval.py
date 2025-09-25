from evalscope import run_task, TaskConfig
from evalscope.constants import EvalType
from dotenv import dotenv_values

# 从 .env 文件加载 API Key（推荐方式）
env = dotenv_values('.env')


# 配置任务参数
task_cfg = TaskConfig(
    model='Qwen3-30B-A3B-Instruct-2507',
    api_url='http://180.76.115.111:9999/v1',
    api_key='EMPTY',
    eval_type=EvalType.SERVICE,
    datasets=["general_mcq"],  # ← 加 ./ 明确是本地路径,
    dataset_args={
            'general_mcq': {
                # 'prompt_template': 'xxx',  # 可以自定义prompt模板
                "local_path": r"E:\evalscope_new1\csvData",  # 自定义数据集路径
                "subset_list": [
                    "agronomy"  # 评测数据集名称，上述subset_name
                    # , "anatomy"
                    # , "ancient_chinese"
                    # , "arts"
                    # , "astronomy"
                    # , "business_ethics"
                    # , "chinese_civil_service_exam"
                    # , "chinese_driving_rule"
                    # , "chinese_food_culture"
                    # , "chinese_foreign_policy"
                    # , "chinese_history"
                    # , "chinese_literature"
                    # , "chinese_teacher_qualification"
                    # , "college_actuarial_science"
                    # , "college_education"
                    # , "college_engineering_hydrology"
                    # , "college_law"
                    # , "college_mathematics"
                    # , "college_medical_statistics"
                    # , "clinical_knowledge"
                    # , "college_medicine"
                    # , "computer_science"
                    # , "computer_security"
                    # , "conceptual_physics"
                    # , "construction_project_management"
                    # , "economics"
                    # , "education"
                    # , "elementary_chinese"
                    # , "elementary_commonsense"
                    # , "elementary_information_and_technology"
                    # , "electrical_engineering"
                    # , "elementary_mathematics"
                    # , "ethnology"
                    # , "food_science"
                    # , "genetics"
                    # , "global_facts"
                    # , "high_school_biology"
                    # , "high_school_chemistry"
                    # , "high_school_geography"
                    # , "high_school_mathematics"
                    # , "high_school_physics"
                    # , "high_school_politics"
                    # , "human_sexuality"
                    # , "international_law"
                    # , "journalism"
                    # , "jurisprudence"
                    # , "legal_and_moral_basis"
                    # , "logical"
                    # , "machine_learning"
                    # , "management"
                    # , "marketing"
                    # , "marxist_theory"
                    # , "modern_chinese"
                    # , "nutrition"
                    # , "philosophy"
                    # , "professional_accounting"
                    # , "professional_law"
                    # , "professional_medicine"
                    # , "professional_psychology"
                    # , "public_relations"
                    # , "security_study"
                    # , "sociology"
                    # , "sports_science"
                    # , "traditional_chinese_medicine"
                    # , "virology"
                    # , "world_history"
                    # , "world_religions"
                                    ]
                                }
                            },
    limit=5,
    generation_config={
        'temperature': 0.0,
        'max_tokens': 2048
    },
    debug=True
)

# 运行评估任务
result = run_task(task_cfg=task_cfg)
print("评估结果：", result)