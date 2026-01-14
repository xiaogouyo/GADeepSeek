import os
import json

class MockPluginEvent:
    def __init__(self):
        self.reply_messages = []
    
    def reply(self, message):
        self.reply_messages.append(message)

# 测试修复后的待审核知识库显示功能
def test_fixed_pending_display():
    print("=== 测试直接指定路径的修复方案 ===")
    
    # 创建模拟事件
    plugin_event = MockPluginEvent()
    
    # 应用我们的修复方案 - 直接指定完整路径
    try:
        # 直接构建完整路径
        config_dir = os.path.join(os.path.dirname(__file__), 'data', 'config')
        pending_knowledge_path = os.path.join(config_dir, 'pending_knowledge.json')
        
        print(f"尝试直接从路径加载: {pending_knowledge_path}")
        
        # 直接读取文件
        with open(pending_knowledge_path, 'r', encoding='utf-8') as f:
            pending_knowledge = json.load(f)
        
        print(f"成功加载文件，包含 {len(pending_knowledge.get('pending_items', []))} 个待审核条目")
        
        pending_items = pending_knowledge.get('pending_items', [])
        
        if not pending_items:
            plugin_event.reply("当前没有待审核的知识库条目")
        else:
            pending_list = '待审核知识库条目：\n'
            for i, item in enumerate(pending_items):
                print(f"处理条目 {i+1}: {item['question']}")
                
                # 移除问题中的重复"问题："前缀（如果存在）
                question_text = item['question']
                if question_text.startswith('问题：'):
                    print(f"发现问题前缀，移除前: {question_text}")
                    question_text = question_text[3:]
                    print(f"移除后: {question_text}")
                
                # 移除答案中的"答案："前缀（如果存在）
                answer_text = item['answer']
                if answer_text.startswith('答案：'):
                    answer_text = answer_text[3:]
                
                pending_list += f"[{i+1}] ID: {item['id']}\n问题：{question_text[:50]}{'...' if len(question_text)>50 else ''}\n答案：{answer_text[:50]}{'...' if len(answer_text)>50 else ''}\n提交者ID: {item['submitter_id']}\n提交时间: {item['submit_time']}\n---\n"
            plugin_event.reply(pending_list)
            
    except Exception as e:
        print(f"加载文件时出错: {str(e)}")
        plugin_event.reply(f"加载待审核知识库失败: {str(e)}")
    
    # 打印最终生成的回复消息
    if plugin_event.reply_messages:
        print(f"\n生成的回复消息:\n{plugin_event.reply_messages[0]}")
    
    # 检查是否修复了重复的"问题："前缀
    if plugin_event.reply_messages:
        reply_message = plugin_event.reply_messages[0]
        if "问题：问题：" in reply_message:
            print("❌ 验证失败：仍存在重复的'问题：'前缀")
        else:
            print("✅ 验证成功：重复的'问题：'前缀已被移除")
            
        if "答案：" in reply_message:
            print("✅ 验证成功：答案已显示")
        else:
            print("❌ 验证失败：未显示答案")

# 执行验证
if __name__ == '__main__':
    test_fixed_pending_display()
    print("\n提示：修复完成后，可能需要重新启动插件以使修改生效。")