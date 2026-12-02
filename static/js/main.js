/**
 * 厦大智慧导览系统 - 通用JavaScript
 * 作者：大作业简化版
 * 日期：2024
 */

// ==================== 全局配置 ====================
const CONFIG = {
    API_BASE_URL: '',
    TOAST_DURATION: 3000,
    MAX_FILE_SIZE: 16 * 1024 * 1024, // 16MB
    ALLOWED_IMAGE_TYPES: ['image/jpeg', 'image/png', 'image/gif']
};

// ==================== 工具函数 ====================

/**
 * 显示Toast提示
 */
function showToast(message, type = 'info') {
    const toastContainer = getOrCreateToastContainer();

    const toast = document.createElement('div');
    toast.className = `alert alert-${type} alert-dismissible fade show`;
    toast.style.cssText = 'position: relative; margin-bottom: 10px; animation: fadeInUp 0.3s ease-out;';

    const iconMap = {
        success: 'fa-check-circle',
        danger: 'fa-exclamation-circle',
        warning: 'fa-exclamation-triangle',
        info: 'fa-info-circle'
    };

    toast.innerHTML = `
        <i class="fas ${iconMap[type] || iconMap.info}"></i>
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;

    toastContainer.appendChild(toast);

    // 自动移除
    setTimeout(() => {
        toast.classList.remove('show');
        setTimeout(() => toast.remove(), 300);
    }, CONFIG.TOAST_DURATION);
}

/**
 * 获取或创建Toast容器
 */
function getOrCreateToastContainer() {
    let container = document.getElementById('toast-container');
    if (!container) {
        container = document.createElement('div');
        container.id = 'toast-container';
        container.style.cssText = `
            position: fixed;
            top: 20px;
            right: 20px;
            z-index: 10000;
            min-width: 300px;
        `;
        document.body.appendChild(container);
    }
    return container;
}

/**
 * 显示加载遮罩
 */
function showLoading(message = '加载中...') {
    let overlay = document.getElementById('loading-overlay');
    if (!overlay) {
        overlay = document.createElement('div');
        overlay.id = 'loading-overlay';
        overlay.className = 'loading-overlay';
        overlay.innerHTML = `
            <div class="text-center">
                <div class="spinner-border text-primary" style="width: 3rem; height: 3rem;" role="status">
                    <span class="visually-hidden">Loading...</span>
                </div>
                <p class="mt-3 fw-bold">${message}</p>
            </div>
        `;
        document.body.appendChild(overlay);
    }
    overlay.style.display = 'flex';
}

/**
 * 隐藏加载遮罩
 */
function hideLoading() {
    const overlay = document.getElementById('loading-overlay');
    if (overlay) {
        overlay.style.display = 'none';
    }
}

/**
 * 格式化时间
 */
function formatTime(date) {
    const d = date instanceof Date ? date : new Date(date);
    const hours = String(d.getHours()).padStart(2, '0');
    const minutes = String(d.getMinutes()).padStart(2, '0');
    return `${hours}:${minutes}`;
}

/**
 * 格式化日期
 */
function formatDate(date) {
    const d = date instanceof Date ? date : new Date(date);
    const year = d.getFullYear();
    const month = String(d.getMonth() + 1).padStart(2, '0');
    const day = String(d.getDate()).padStart(2, '0');
    return `${year}-${month}-${day}`;
}

/**
 * 验证文件
 */
function validateFile(file) {
    if (!file) {
        return { valid: false, message: '请选择文件' };
    }

    if (file.size > CONFIG.MAX_FILE_SIZE) {
        return { valid: false, message: '文件大小不能超过16MB' };
    }

    if (!CONFIG.ALLOWED_IMAGE_TYPES.includes(file.type)) {
        return { valid: false, message: '只支持JPG、PNG、GIF格式的图片' };
    }

    return { valid: true };
}

/**
 * 防抖函数
 */
function debounce(func, wait = 300) {
    let timeout;
    return function executedFunction(...args) {
        const later = () => {
            clearTimeout(timeout);
            func(...args);
        };
        clearTimeout(timeout);
        timeout = setTimeout(later, wait);
    };
}

/**
 * 节流函数
 */
function throttle(func, limit = 300) {
    let inThrottle;
    return function(...args) {
        if (!inThrottle) {
            func.apply(this, args);
            inThrottle = true;
            setTimeout(() => inThrottle = false, limit);
        }
    };
}

/**
 * API请求封装
 */
async function apiRequest(url, options = {}) {
    const defaultOptions = {
        method: 'GET',
        headers: {
            'Content-Type': 'application/json'
        }
    };

    const config = { ...defaultOptions, ...options };

    // 如果是FormData，删除Content-Type让浏览器自动设置
    if (config.body instanceof FormData) {
        delete config.headers['Content-Type'];
    }

    try {
        const response = await fetch(CONFIG.API_BASE_URL + url, config);
        const data = await response.json();

        if (data.code !== 200) {
            throw new Error(data.message || '请求失败');
        }

        return data;
    } catch (error) {
        console.error('API Error:', error);
        throw error;
    }
}

// ==================== 页面通用功能 ====================

/**
 * 初始化页面
 */
function initPage() {
    // 高亮当前导航
    highlightCurrentNav();

    // 初始化所有工具提示
    initTooltips();

    // 图片懒加载
    initLazyLoad();

    // 返回顶部按钮
    initBackToTop();
}

/**
 * 高亮当前导航项
 */
function highlightCurrentNav() {
    const currentPath = window.location.pathname;
    const navLinks = document.querySelectorAll('.nav-link');

    navLinks.forEach(link => {
        const href = link.getAttribute('href');
        if (href === currentPath || (currentPath !== '/' && href !== '/' && currentPath.startsWith(href))) {
            link.classList.add('active');
            link.style.fontWeight = 'bold';
        } else {
            link.classList.remove('active');
        }
    });
}

/**
 * 初始化Bootstrap工具提示
 */
function initTooltips() {
    const tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });
}

/**
 * 图片懒加载
 */
function initLazyLoad() {
    const images = document.querySelectorAll('img[data-src]');

    const imageObserver = new IntersectionObserver((entries, observer) => {
        entries.forEach(entry => {
            if (entry.isIntersecting) {
                const img = entry.target;
                img.src = img.dataset.src;
                img.removeAttribute('data-src');
                observer.unobserve(img);
            }
        });
    });

    images.forEach(img => imageObserver.observe(img));
}

/**
 * 返回顶部按钮
 */
function initBackToTop() {
    // 创建按钮
    const backToTop = document.createElement('button');
    backToTop.id = 'back-to-top';
    backToTop.innerHTML = '<i class="fas fa-arrow-up"></i>';
    backToTop.style.cssText = `
        position: fixed;
        bottom: 30px;
        right: 30px;
        width: 50px;
        height: 50px;
        border-radius: 50%;
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        cursor: pointer;
        display: none;
        align-items: center;
        justify-content: center;
        font-size: 20px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.3);
        z-index: 1000;
        transition: all 0.3s ease;
    `;

    document.body.appendChild(backToTop);

    // 滚动显示/隐藏
    window.addEventListener('scroll', throttle(() => {
        if (window.pageYOffset > 300) {
            backToTop.style.display = 'flex';
        } else {
            backToTop.style.display = 'none';
        }
    }, 100));

    // 点击返回顶部
    backToTop.addEventListener('click', () => {
        window.scrollTo({
            top: 0,
            behavior: 'smooth'
        });
    });
}

/**
 * 数字动画
 */
function animateNumber(element, target, duration = 1000) {
    const start = 0;
    const increment = target / (duration / 16);
    let current = start;

    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = Math.round(target);
            clearInterval(timer);
        } else {
            element.textContent = Math.round(current);
        }
    }, 16);
}

/**
 * 图片预览
 */
function previewImage(input, previewElement) {
    if (input.files && input.files[0]) {
        const validation = validateFile(input.files[0]);

        if (!validation.valid) {
            showToast(validation.message, 'danger');
            input.value = '';
            return false;
        }

        const reader = new FileReader();

        reader.onload = function(e) {
            previewElement.src = e.target.result;
            previewElement.style.display = 'block';

            // 添加淡入动画
            previewElement.style.opacity = '0';
            setTimeout(() => {
                previewElement.style.transition = 'opacity 0.5s ease';
                previewElement.style.opacity = '1';
            }, 10);
        };

        reader.readAsDataURL(input.files[0]);
        return true;
    }
    return false;
}

// ==================== 页面加载完成后初始化 ====================
document.addEventListener('DOMContentLoaded', function() {
    initPage();

    console.log('%c厦大智慧导览系统', 'color: #667eea; font-size: 24px; font-weight: bold;');
    console.log('%c大作业简化版 v1.0', 'color: #764ba2; font-size: 14px;');
});

// ==================== 导出到全局 ====================
window.XMUTourist = {
    showToast,
    showLoading,
    hideLoading,
    formatTime,
    formatDate,
    validateFile,
    debounce,
    throttle,
    apiRequest,
    animateNumber,
    previewImage
};