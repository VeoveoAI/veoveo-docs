struct type_5 {
    member: vec3<f32>,
    member_1: u32,
    member_2: vec3<f32>,
    member_3: u32,
}

struct type_6 {
    member: u32,
    member_1: u32,
    member_2: u32,
    member_3: u32,
    member_4: u32,
    member_5: u32,
    member_6: u32,
    member_7: u32,
    member_8: u32,
    member_9: u32,
    member_10: u32,
    member_11: u32,
    member_12: u32,
    member_13: u32,
    member_14: u32,
    member_15: u32,
    member_16: u32,
    member_17: u32,
    member_18: u32,
    member_19: u32,
    member_20: u32,
    member_21: u32,
    member_22: u32,
    member_23: u32,
    member_24: u32,
}

struct type_7 {
    member: type_6,
}

struct type_13 {
    member: vec4<f32>,
    member_1: vec3<f32>,
    member_2: u32,
}

struct type_15 {
    member: array<type_13>,
}

struct type_21 {
    member: vec3<f32>,
    member_1: vec3<f32>,
    member_2: vec3<f32>,
}

struct type_22 {
    member: u32,
    member_1: u32,
}

struct type_27 {
    member: array<f32>,
}

struct type_30 {
    member: u32,
    member_1: u32,
    member_2: u32,
    member_3: u32,
    member_4: u32,
    member_5: u32,
    member_6: u32,
    member_7: u32,
    member_8: u32,
    member_9: u32,
    member_10: u32,
    member_11: u32,
    member_12: u32,
    member_13: u32,
    member_14: u32,
    member_15: u32,
    member_16: u32,
    member_17: u32,
    member_18: u32,
    member_19: u32,
}

struct type_32 {
    member: array<type_30>,
}

struct type_39 {
    member: array<vec4<u32>>,
}

struct type_44 {
    member: array<vec4<f32>>,
}

struct type_46 {
    member: f32,
}

struct type_48 {
    member: u32,
    member_1: u32,
    member_2: u32,
    member_3: u32,
    member_4: u32,
    member_5: u32,
}

struct type_51 {
    member: u32,
    member_1: type_22,
}

struct type_52 {
    member: type_22,
    member_1: u32,
    member_2: bool,
}

@group(0) @binding(0) 
var<storage> global: type_32;
var<private> global_1: vec3<u32>;
@group(0) @binding(1) 
var<storage> global_2: type_39;
@group(0) @binding(2) 
var<storage, read_write> global_3: type_44;
var<private> global_4: vec3<u32>;
@group(0) @binding(5) 
var<storage, read_write> global_5: type_27;
@group(0) @binding(7) 
var<storage> global_6: type_27;
@group(0) @binding(9) 
var<uniform> global_7: type_7;
@group(0) @binding(3) 
var<storage, read_write> global_8: type_15;
@group(0) @binding(4) 
var<storage, read_write> global_9: type_27;
@group(0) @binding(6) 
var<storage, read_write> global_10: type_27;
@group(0) @binding(8) 
var<uniform> global_11: type_46;

fn function_() {
    var local: array<u32, 2>;
    var local_1: array<u32, 2>;
    var local_2: array<f32, 6>;
    var local_3: array<f32, 6>;
    var phi_248_: u32;
    var phi_277_: type_30;
    var phi_1910_: type_22;
    var phi_1913_: type_13;
    var phi_1911_: type_22;
    var phi_1936_: type_22;
    var phi_1961_: vec3<f32>;
    var phi_2058_: type_13;
    var phi_1914_: type_13;
    var local_4: type_13;
    var local_5: type_13;
    var phi_2154_: type_13;
    var phi_2262_: type_22;
    var phi_2263_: type_22;
    var phi_2286_: type_22;
    var phi_3792_: type_22;
    var phi_3795_: type_13;
    var phi_3793_: type_22;
    var phi_3818_: type_22;
    var phi_3843_: vec3<f32>;
    var phi_3940_: type_13;
    var phi_3796_: type_13;
    var local_6: type_13;
    var local_7: type_13;
    var phi_4535_: type_51;
    var phi_4539_: type_51;
    var phi_4556_: u32;
    var phi_4563_: type_52;
    var phi_4564_: type_52;
    var phi_4595_: type_22;
    var phi_4618_: u32;
    var phi_4621_: type_22;
    var phi_4624_: u32;
    var phi_4622_: type_22;
    var phi_4647_: type_22;
    var phi_4794_: u32;
    var phi_4808_: u32;
    var phi_4809_: u32;
    var phi_4625_: u32;
    var local_8: u32;
    var local_9: u32;
    var phi_5871_: vec4<f32>;
    var phi_5907_: type_22;
    var phi_5910_: vec3<f32>;
    var phi_5912_: u32;
    var phi_5908_: type_22;
    var phi_5935_: type_22;
    var phi_5962_: vec3<f32>;
    var phi_6014_: vec3<f32>;
    var phi_6016_: vec3<f32>;
    var phi_6017_: u32;
    var phi_5911_: vec3<f32>;
    var phi_5913_: u32;
    var phi_6129_: type_22;
    var phi_6132_: vec3<f32>;
    var phi_6130_: type_22;
    var phi_6155_: type_22;
    var local_10: u32;
    var phi_6177_: vec3<f32>;
    var phi_6178_: vec3<f32>;
    var phi_6133_: vec3<f32>;
    var phi_6179_: vec3<f32>;
    var local_11: u32;
    var phi_6043_: vec3<f32>;
    var phi_6095_: vec3<f32>;
    var phi_6180_: vec3<f32>;
    var phi_6219_: u32;
    var phi_6222_: type_22;
    var phi_6223_: type_22;
    var phi_6246_: type_22;
    var local_12: vec3<f32>;
    var phi_6375_: vec3<f32>;
    var phi_6385_: f32;
    var phi_6386_: f32;
    var phi_6387_: f32;
    var local_13: vec3<f32>;
    var phi_6461_: vec3<f32>;
    var phi_6471_: f32;
    var phi_6472_: f32;
    var phi_6473_: f32;
    var phi_20679_: bool;
    var phi_6529_: type_22;
    var phi_6530_: type_22;
    var phi_6553_: type_22;
    var phi_7664_: type_22;
    var phi_7667_: vec3<f32>;
    var phi_7669_: u32;
    var phi_7665_: type_22;
    var phi_7692_: type_22;
    var phi_7722_: vec3<f32>;
    var phi_7735_: vec3<f32>;
    var phi_7736_: u32;
    var phi_7668_: vec3<f32>;
    var phi_7670_: u32;
    var local_14: u32;
    var phi_7813_: vec3<f32>;
    var local_15: u32;
    var phi_7765_: vec3<f32>;
    var phi_7814_: vec3<f32>;
    var local_16: vec3<f32>;
    var local_17: vec3<f32>;
    var local_18: vec3<f32>;
    var local_19: vec3<f32>;
    var phi_8394_: type_5;
    var phi_8395_: type_5;
    var phi_8468_: type_48;
    var phi_8485_: type_22;
    var phi_8486_: type_22;
    var phi_8509_: type_22;
    var phi_8536_: type_22;
    var phi_8537_: type_22;
    var phi_8560_: type_22;
    var phi_8606_: u32;
    var phi_8609_: type_22;
    var phi_8612_: u32;
    var phi_8610_: type_22;
    var phi_8635_: type_22;
    var phi_8782_: u32;
    var phi_8796_: u32;
    var phi_8797_: u32;
    var phi_8613_: u32;
    var local_20: u32;
    var phi_8823_: u32;
    var phi_8826_: type_22;
    var phi_8829_: type_21;
    var phi_8831_: vec3<f32>;
    var phi_8833_: f32;
    var phi_8827_: type_22;
    var phi_8856_: type_22;
    var phi_15603_: f32;
    var phi_15609_: f32;
    var phi_15615_: f32;
    var phi_15756_: type_21;
    var phi_15757_: vec3<f32>;
    var phi_15758_: f32;
    var phi_15759_: type_21;
    var phi_15760_: vec3<f32>;
    var phi_15761_: f32;
    var phi_15845_: f32;
    var phi_15851_: f32;
    var phi_15857_: f32;
    var phi_15998_: type_21;
    var phi_15999_: vec3<f32>;
    var phi_16000_: f32;
    var phi_16001_: type_21;
    var phi_16002_: vec3<f32>;
    var phi_16003_: f32;
    var phi_16004_: type_21;
    var phi_16005_: vec3<f32>;
    var phi_16006_: f32;
    var phi_8830_: type_21;
    var phi_8832_: vec3<f32>;
    var phi_8834_: f32;
    var phi_20743_: bool;
    var local_21: u32;
    var local_22: f32;
    var local_23: f32;
    var local_24: f32;
    var local_25: vec3<f32>;
    var local_26: vec3<f32>;
    var local_27: vec3<f32>;
    var local_28: type_21;
    var local_29: type_21;
    var local_30: type_21;
    var phi_16134_: u32;
    var phi_16137_: type_22;
    var phi_16138_: type_22;
    var phi_16161_: type_22;
    var phi_16324_: type_22;
    var phi_16325_: type_22;
    var phi_16348_: type_22;
    var phi_16559_: type_22;
    var phi_16560_: type_22;
    var phi_16583_: type_22;
    var phi_16606_: type_22;
    var phi_16607_: type_22;
    var phi_16630_: type_22;
    var phi_16644_: f32;
    var phi_16654_: bool;
    var phi_17002_: f32;
    var phi_17008_: f32;
    var phi_17014_: f32;
    var phi_17128_: type_48;
    var phi_17196_: type_22;
    var phi_17197_: type_22;
    var phi_17220_: type_22;
    var phi_17397_: type_22;
    var phi_17398_: type_22;
    var phi_17421_: type_22;
    var phi_17448_: type_22;
    var phi_17449_: type_22;
    var phi_17472_: type_22;
    var phi_17965_: type_21;
    var phi_17966_: f32;
    var phi_19215_: type_22;
    var phi_19218_: vec3<f32>;
    var phi_19220_: u32;
    var phi_19216_: type_22;
    var phi_19243_: type_22;
    var phi_19270_: vec3<f32>;
    var phi_19322_: vec3<f32>;
    var phi_19324_: vec3<f32>;
    var phi_19325_: u32;
    var phi_19219_: vec3<f32>;
    var phi_19221_: u32;
    var phi_19437_: type_22;
    var phi_19440_: vec3<f32>;
    var phi_19438_: type_22;
    var phi_19463_: type_22;
    var local_31: u32;
    var phi_19485_: vec3<f32>;
    var phi_19486_: vec3<f32>;
    var phi_19441_: vec3<f32>;
    var phi_19487_: vec3<f32>;
    var local_32: u32;
    var phi_19351_: vec3<f32>;
    var phi_19403_: vec3<f32>;
    var phi_19488_: vec3<f32>;
    var local_33: vec3<f32>;
    var local_34: vec3<f32>;
    var local_35: vec3<f32>;
    var phi_17987_: type_22;
    var phi_17988_: type_22;
    var phi_18011_: type_22;
    var phi_18031_: type_22;
    var phi_18032_: type_22;
    var phi_18055_: type_22;
    var phi_19915_: type_22;
    var phi_19916_: type_22;
    var phi_19939_: type_22;
    var phi_20247_: type_22;
    var phi_20248_: type_22;
    var phi_20271_: type_22;
    var phi_20281_: type_22;
    var phi_20284_: f32;
    var phi_20282_: type_22;
    var phi_20307_: type_22;
    var phi_20285_: f32;
    var local_36: f32;
    var phi_20384_: type_48;
    var phi_20421_: u32;
    var phi_20424_: type_22;
    var phi_20427_: u32;
    var phi_20425_: type_22;
    var phi_20450_: type_22;
    var phi_20465_: type_22;
    var phi_20466_: type_22;
    var phi_20489_: type_22;
    var phi_20428_: u32;
    var phi_20548_: type_22;
    var phi_20549_: type_22;
    var phi_20572_: type_22;
    var local_37: vec3<f32>;
    var local_38: vec3<f32>;

    switch bitcast<i32>(0u) {
        default: {
            let _e70 = global_4;
            let _e71 = global_1;
            let _e79 = global_7.member.member_18;
            let _e81 = (_e79 == 0u);
            if _e81 {
                break;
            }
            if _e81 {
                break;
            }
            let _e83 = (_e71.x % _e79);
            if _e81 {
                break;
            }
            let _e87 = global_7.member.member_8;
            let _e90 = global_7.member.member;
            let _e91 = (_e87 * _e90);
            let _e94 = ((_e70.x * (64u / _e79)) + (_e71.x / _e79));
            let _e95 = (_e94 < _e91);
            if _e95 {
                phi_248_ = _e94;
            } else {
                phi_248_ = (_e91 - 1u);
            }
            let _e98 = phi_248_;
            let _e99 = (_e87 == 0u);
            if _e99 {
                break;
            }
            let _e100 = (_e98 / _e87);
            if _e99 {
                break;
            }
            let _e102 = global_11.member;
            if _e95 {
                let _e106 = global.member[(((_e98 % _e87) * _e90) + _e100)];
                phi_277_ = _e106;
            } else {
                phi_277_ = type_30(0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u, 0u);
            }
            let _e108 = phi_277_;
            let _e116 = ((_e108.member_4 * _e90) + (_e100 * ((_e108.member_1 * 6u) * _e108.member_3)));
            let _e121 = (_e100 * ((_e108.member_1 * 3u) * _e108.member_3));
            let _e122 = ((_e108.member_7 * _e90) + _e121);
            let _e125 = global_7.member.member_10;
            let _e128 = (((_e125 + _e108.member_7) * _e90) + _e121);
            let _e135 = ((((2u * _e125) + _e108.member_8) * _e90) + (_e100 * (6u * _e108.member_3)));
            let _e140 = global_7.member.member_11;
            if _e95 {
                if (_e108.member_1 > 0u) {
                    if (_e83 == 0u) {
                        let _e150 = (_e108.member * 26u);
                        let _e154 = global_2.member[((_e150 * _e90) + _e100)];
                        let _e160 = global_2.member[(((_e150 + 2u) * _e90) + _e100)];
                        let _e162 = bitcast<f32>(_e160.x);
                        let _e166 = (_e160.x ^ ((_e160.x ^ _e160.y) & 4294967295u));
                        let _e167 = bitcast<f32>(_e166);
                        let _e172 = bitcast<f32>((_e160.x ^ ((_e160.x ^ _e160.z) & 4294967295u)));
                        let _e180 = bitcast<f32>((_e166 ^ ((_e166 ^ (_e160.z ^ ((_e160.z ^ _e160.w) & 4294967295u))) & 4294967295u)));
                        let _e185 = global_2.member[(((_e150 + 3u) * _e90) + _e100)];
                        let _e202 = global_2.member[(((_e150 + 4u) * _e90) + _e100)];
                        let _e208 = (_e202.x ^ ((_e202.x ^ _e202.y) & 4294967295u));
                        let _e222 = bitcast<f32>((_e208 ^ ((_e208 ^ (_e202.z ^ ((_e202.z ^ _e202.w) & 4294967295u))) & 4294967295u)));
                        let _e227 = global_2.member[(((_e150 + 5u) * _e90) + _e100)];
                        let _e244 = global_2.member[(((_e150 + 6u) * _e90) + _e100)];
                        let _e250 = global_2.member[(((_e150 + 25u) * _e90) + _e100)];
                        let _e252 = bitcast<f32>(_e250.x);
                        let _e257 = bitcast<f32>((_e250.x ^ ((_e250.x ^ _e250.y) & 4294967295u)));
                        let _e262 = bitcast<f32>((_e250.x ^ ((_e250.x ^ _e250.z) & 4294967295u)));
                        if (_e108.member_6 == 0u) {
                            let _e543 = global_8.member[((_e154.x * _e90) + _e100)];
                            phi_2154_ = _e543;
                        } else {
                            let _e265 = (_e108.member * 18u);
                            let _e270 = global_3.member[((_e265 * _e90) + _e100)];
                            let _e280 = global_3.member[(((_e265 + 1u) * _e90) + _e100)];
                            let _e286 = global_3.member[(((_e265 + 2u) * _e90) + _e100)];
                            local_2 = array<f32, 6>(_e280.x, _e280.y, _e280.z, _e280.w, _e286.x, _e286.y);
                            let _e294 = -(bitcast<f32>(_e202.x));
                            let _e295 = -(bitcast<f32>(_e208));
                            let _e296 = -(bitcast<f32>((_e202.x ^ ((_e202.x ^ _e202.z) & 4294967295u))));
                            let _e297 = -(bitcast<f32>(_e227.x));
                            let _e298 = -(bitcast<f32>((_e227.x ^ ((_e227.x ^ _e227.y) & 4294967295u))));
                            let _e299 = -(bitcast<f32>((_e227.x ^ ((_e227.x ^ _e227.z) & 4294967295u))));
                            let _e306 = ((_e222 * _e222) - (((_e294 * _e294) + (_e295 * _e295)) + (_e296 * _e296)));
                            let _e315 = ((((_e297 * _e294) + (_e298 * _e295)) + (_e299 * _e296)) * 2f);
                            let _e331 = (_e222 * 2f);
                            let _e335 = (((_e297 * _e306) + (_e294 * _e315)) + (((_e295 * _e299) - (_e298 * _e296)) * _e331));
                            let _e336 = (((_e298 * _e306) + (_e295 * _e315)) + (((_e296 * _e297) - (_e299 * _e294)) * _e331));
                            let _e337 = (((_e299 * _e306) + (_e296 * _e315)) + (((_e294 * _e298) - (_e297 * _e295)) * _e331));
                            let _e373 = ((_e270.w * _e270.w) - (((_e270.x * _e270.x) + (_e270.y * _e270.y)) + (_e270.z * _e270.z)));
                            let _e382 = ((((_e335 * _e270.x) + (_e336 * _e270.y)) + (_e337 * _e270.z)) * 2f);
                            let _e398 = (_e270.w * 2f);
                            phi_1910_ = type_22(0u, 3u);
                            phi_1913_ = type_13(vec4<f32>(((((_e270.w * _e294) + (_e270.x * _e222)) + (_e270.y * _e296)) - (_e270.z * _e295)), ((((_e270.w * _e295) - (_e270.x * _e296)) + (_e270.y * _e222)) + (_e270.z * _e294)), ((((_e270.w * _e296) + (_e270.x * _e295)) - (_e270.y * _e294)) + (_e270.z * _e222)), ((((_e270.w * _e222) - (_e270.x * _e294)) - (_e270.y * _e295)) - (_e270.z * _e296))), vec3<f32>((((_e335 * _e373) + (_e270.x * _e382)) + (((_e270.y * _e337) - (_e336 * _e270.z)) * _e398)), (((_e336 * _e373) + (_e270.y * _e382)) + (((_e270.z * _e335) - (_e337 * _e270.x)) * _e398)), (((_e337 * _e373) + (_e270.z * _e382)) + (((_e270.x * _e336) - (_e335 * _e270.y)) * _e398))), 0u);
                            loop {
                                let _e408 = phi_1910_;
                                let _e410 = phi_1913_;
                                local_4 = _e410;
                                local_5 = _e410;
                                if (_e408.member < _e408.member_1) {
                                    phi_1911_ = type_22((_e408.member + 1u), _e408.member_1);
                                    phi_1936_ = type_22(1u, _e408.member);
                                } else {
                                    phi_1911_ = _e408;
                                    phi_1936_ = type_22(0u, type_22().member_1);
                                }
                                let _e423 = phi_1911_;
                                let _e425 = phi_1936_;
                                let _e429 = (bitcast<i32>(_e425.member) != 0i);
                                if _e429 {
                                    if ((_e244.x & (1u << bitcast<u32>((_e425.member_1 & 31u)))) == 0u) {
                                        let _e436 = local_2[_e425.member_1];
                                        switch bitcast<i32>(_e425.member_1) {
                                            case 0: {
                                                phi_1961_ = vec3<f32>(_e436, 0f, 0f);
                                                break;
                                            }
                                            case 1: {
                                                phi_1961_ = vec3<f32>(0f, _e436, 0f);
                                                break;
                                            }
                                            case 2: {
                                                phi_1961_ = vec3<f32>(0f, 0f, _e436);
                                                break;
                                            }
                                            default: {
                                                phi_1961_ = vec3<f32>(0f, 0f, 0f);
                                                break;
                                            }
                                        }
                                        let _e442 = phi_1961_;
                                        phi_2058_ = type_13(_e410.member, (_e442 + _e410.member_1), 0u);
                                    } else {
                                        phi_2058_ = _e410;
                                    }
                                    let _e448 = phi_2058_;
                                    phi_1914_ = _e448;
                                } else {
                                    phi_1914_ = type_13();
                                }
                                let _e450 = phi_1914_;
                                continue;
                                continuing {
                                    phi_1910_ = _e423;
                                    phi_1913_ = _e450;
                                    break if !(_e429);
                                }
                            }
                            let _e453 = local_4;
                            let _e489 = local_5;
                            let _e497 = ((_e180 * _e180) - (((_e162 * _e162) + (_e167 * _e167)) + (_e172 * _e172)));
                            let _e509 = ((((_e489.member_1.x * _e162) + (_e489.member_1.y * _e167)) + (_e489.member_1.z * _e172)) * 2f);
                            let _e525 = (_e180 * 2f);
                            let _e536 = type_13(vec4<f32>(((((_e180 * _e453.member.x) + (_e162 * _e453.member.w)) + (_e167 * _e453.member.z)) - (_e172 * _e453.member.y)), ((((_e180 * _e453.member.y) - (_e162 * _e453.member.z)) + (_e167 * _e453.member.w)) + (_e172 * _e453.member.x)), ((((_e180 * _e453.member.z) + (_e162 * _e453.member.y)) - (_e167 * _e453.member.x)) + (_e172 * _e453.member.w)), ((((_e180 * _e453.member.w) - (_e162 * _e453.member.x)) - (_e167 * _e453.member.y)) - (_e172 * _e453.member.z))), vec3<f32>((bitcast<f32>(_e185.x) + (((_e489.member_1.x * _e497) + (_e162 * _e509)) + (((_e167 * _e489.member_1.z) - (_e489.member_1.y * _e172)) * _e525))), (bitcast<f32>((_e185.x ^ ((_e185.x ^ _e185.y) & 4294967295u))) + (((_e489.member_1.y * _e497) + (_e167 * _e509)) + (((_e172 * _e489.member_1.x) - (_e489.member_1.z * _e162)) * _e525))), (bitcast<f32>((_e185.x ^ ((_e185.x ^ _e185.z) & 4294967295u))) + (((_e489.member_1.z * _e497) + (_e172 * _e509)) + (((_e162 * _e489.member_1.y) - (_e489.member_1.x * _e167)) * _e525)))), 0u);
                            global_8.member[((_e154.x * _e90) + _e100)] = _e536;
                            phi_2154_ = _e536;
                        }
                        let _e545 = phi_2154_;
                        let _e547 = (_e108.member * 18u);
                        global_3.member[(((_e547 + 3u) * _e90) + _e100)] = _e545.member;
                        let _e564 = vec4<f32>(_e545.member_1.x, _e545.member_1.y, _e545.member_1.z, 0f);
                        global_3.member[(((_e547 + 4u) * _e90) + _e100)] = _e564;
                        global_3.member[(((_e547 + 5u) * _e90) + _e100)] = _e545.member;
                        global_3.member[(((_e547 + 6u) * _e90) + _e100)] = _e564;
                        let _e583 = ((_e545.member.w * _e545.member.w) - (((_e545.member.x * _e545.member.x) + (_e545.member.y * _e545.member.y)) + (_e545.member.z * _e545.member.z)));
                        let _e592 = ((((_e252 * _e545.member.x) + (_e257 * _e545.member.y)) + (_e262 * _e545.member.z)) * 2f);
                        let _e608 = (_e545.member.w * 2f);
                        global_3.member[(((_e547 + 15u) * _e90) + _e100)] = vec4<f32>(((((_e252 * _e583) + (_e545.member.x * _e592)) + (((_e545.member.y * _e262) - (_e257 * _e545.member.z)) * _e608)) + _e545.member_1.x), ((((_e257 * _e583) + (_e545.member.y * _e592)) + (((_e545.member.z * _e252) - (_e262 * _e545.member.x)) * _e608)) + _e545.member_1.y), ((((_e262 * _e583) + (_e545.member.z * _e592)) + (((_e545.member.x * _e257) - (_e252 * _e545.member.y)) * _e608)) + _e545.member_1.z), 0f);
                        phi_2262_ = type_22(1u, _e108.member_1);
                        loop {
                            let _e626 = phi_2262_;
                            if (_e626.member < _e626.member_1) {
                                phi_2263_ = type_22((_e626.member + 1u), _e626.member_1);
                                phi_2286_ = type_22(1u, _e626.member);
                            } else {
                                phi_2263_ = _e626;
                                phi_2286_ = type_22(0u, type_22().member_1);
                            }
                            let _e639 = phi_2263_;
                            let _e641 = phi_2286_;
                            let _e645 = (bitcast<i32>(_e641.member) != 0i);
                            if _e645 {
                                let _e646 = (_e108.member + _e641.member_1);
                                let _e647 = (_e646 * 26u);
                                let _e651 = global_2.member[((_e647 * _e90) + _e100)];
                                let _e661 = global_2.member[(((_e647 + 2u) * _e90) + _e100)];
                                let _e663 = bitcast<f32>(_e661.x);
                                let _e667 = (_e661.x ^ ((_e661.x ^ _e661.y) & 4294967295u));
                                let _e668 = bitcast<f32>(_e667);
                                let _e673 = bitcast<f32>((_e661.x ^ ((_e661.x ^ _e661.z) & 4294967295u)));
                                let _e681 = bitcast<f32>((_e667 ^ ((_e667 ^ (_e661.z ^ ((_e661.z ^ _e661.w) & 4294967295u))) & 4294967295u)));
                                let _e686 = global_2.member[(((_e647 + 3u) * _e90) + _e100)];
                                let _e703 = global_2.member[(((_e647 + 4u) * _e90) + _e100)];
                                let _e709 = (_e703.x ^ ((_e703.x ^ _e703.y) & 4294967295u));
                                let _e723 = bitcast<f32>((_e709 ^ ((_e709 ^ (_e703.z ^ ((_e703.z ^ _e703.w) & 4294967295u))) & 4294967295u)));
                                let _e728 = global_2.member[(((_e647 + 5u) * _e90) + _e100)];
                                let _e730 = bitcast<f32>(_e728.x);
                                let _e735 = bitcast<f32>((_e728.x ^ ((_e728.x ^ _e728.y) & 4294967295u)));
                                let _e740 = bitcast<f32>((_e728.x ^ ((_e728.x ^ _e728.z) & 4294967295u)));
                                let _e745 = global_2.member[(((_e647 + 6u) * _e90) + _e100)];
                                let _e751 = global_2.member[(((_e647 + 25u) * _e90) + _e100)];
                                let _e753 = bitcast<f32>(_e751.x);
                                let _e758 = bitcast<f32>((_e751.x ^ ((_e751.x ^ _e751.y) & 4294967295u)));
                                let _e763 = bitcast<f32>((_e751.x ^ ((_e751.x ^ _e751.z) & 4294967295u)));
                                let _e764 = (_e108.member + (_e651.x ^ ((_e651.x ^ _e651.y) & 4294967295u)));
                                let _e765 = (_e764 * 18u);
                                let _e771 = global_3.member[(((_e765 + 5u) * _e90) + _e100)];
                                let _e781 = global_3.member[(((_e765 + 6u) * _e90) + _e100)];
                                let _e785 = (_e646 * 18u);
                                let _e790 = global_3.member[((_e785 * _e90) + _e100)];
                                let _e800 = global_3.member[(((_e785 + 1u) * _e90) + _e100)];
                                let _e806 = global_3.member[(((_e785 + 2u) * _e90) + _e100)];
                                local_3 = array<f32, 6>(_e800.x, _e800.y, _e800.z, _e800.w, _e806.x, _e806.y);
                                let _e814 = -(bitcast<f32>(_e703.x));
                                let _e815 = -(bitcast<f32>(_e709));
                                let _e816 = -(bitcast<f32>((_e703.x ^ ((_e703.x ^ _e703.z) & 4294967295u))));
                                let _e817 = -(_e730);
                                let _e818 = -(_e735);
                                let _e819 = -(_e740);
                                let _e826 = ((_e723 * _e723) - (((_e814 * _e814) + (_e815 * _e815)) + (_e816 * _e816)));
                                let _e835 = ((((_e817 * _e814) + (_e818 * _e815)) + (_e819 * _e816)) * 2f);
                                let _e851 = (_e723 * 2f);
                                let _e855 = (((_e817 * _e826) + (_e814 * _e835)) + (((_e815 * _e819) - (_e818 * _e816)) * _e851));
                                let _e856 = (((_e818 * _e826) + (_e815 * _e835)) + (((_e816 * _e817) - (_e819 * _e814)) * _e851));
                                let _e857 = (((_e819 * _e826) + (_e816 * _e835)) + (((_e814 * _e818) - (_e817 * _e815)) * _e851));
                                let _e893 = ((_e790.w * _e790.w) - (((_e790.x * _e790.x) + (_e790.y * _e790.y)) + (_e790.z * _e790.z)));
                                let _e902 = ((((_e855 * _e790.x) + (_e856 * _e790.y)) + (_e857 * _e790.z)) * 2f);
                                let _e918 = (_e790.w * 2f);
                                phi_3792_ = type_22(0u, 3u);
                                phi_3795_ = type_13(vec4<f32>(((((_e790.w * _e814) + (_e790.x * _e723)) + (_e790.y * _e816)) - (_e790.z * _e815)), ((((_e790.w * _e815) - (_e790.x * _e816)) + (_e790.y * _e723)) + (_e790.z * _e814)), ((((_e790.w * _e816) + (_e790.x * _e815)) - (_e790.y * _e814)) + (_e790.z * _e723)), ((((_e790.w * _e723) - (_e790.x * _e814)) - (_e790.y * _e815)) - (_e790.z * _e816))), vec3<f32>((((_e855 * _e893) + (_e790.x * _e902)) + (((_e790.y * _e857) - (_e856 * _e790.z)) * _e918)), (((_e856 * _e893) + (_e790.y * _e902)) + (((_e790.z * _e855) - (_e857 * _e790.x)) * _e918)), (((_e857 * _e893) + (_e790.z * _e902)) + (((_e790.x * _e856) - (_e855 * _e790.y)) * _e918))), 0u);
                                loop {
                                    let _e928 = phi_3792_;
                                    let _e930 = phi_3795_;
                                    local_6 = _e930;
                                    local_7 = _e930;
                                    if (_e928.member < _e928.member_1) {
                                        phi_3793_ = type_22((_e928.member + 1u), _e928.member_1);
                                        phi_3818_ = type_22(1u, _e928.member);
                                    } else {
                                        phi_3793_ = _e928;
                                        phi_3818_ = type_22(0u, type_22().member_1);
                                    }
                                    let _e943 = phi_3793_;
                                    let _e945 = phi_3818_;
                                    let _e949 = (bitcast<i32>(_e945.member) != 0i);
                                    if _e949 {
                                        if ((_e745.x & (1u << bitcast<u32>((_e945.member_1 & 31u)))) == 0u) {
                                            let _e956 = local_3[_e945.member_1];
                                            switch bitcast<i32>(_e945.member_1) {
                                                case 0: {
                                                    phi_3843_ = vec3<f32>(_e956, 0f, 0f);
                                                    break;
                                                }
                                                case 1: {
                                                    phi_3843_ = vec3<f32>(0f, _e956, 0f);
                                                    break;
                                                }
                                                case 2: {
                                                    phi_3843_ = vec3<f32>(0f, 0f, _e956);
                                                    break;
                                                }
                                                default: {
                                                    phi_3843_ = vec3<f32>(0f, 0f, 0f);
                                                    break;
                                                }
                                            }
                                            let _e962 = phi_3843_;
                                            phi_3940_ = type_13(_e930.member, (_e962 + _e930.member_1), 0u);
                                        } else {
                                            phi_3940_ = _e930;
                                        }
                                        let _e968 = phi_3940_;
                                        phi_3796_ = _e968;
                                    } else {
                                        phi_3796_ = type_13();
                                    }
                                    let _e970 = phi_3796_;
                                    continue;
                                    continuing {
                                        phi_3792_ = _e943;
                                        phi_3795_ = _e970;
                                        break if !(_e949);
                                    }
                                }
                                let _e973 = local_6;
                                let _e985 = ((((_e681 * _e973.member.x) + (_e663 * _e973.member.w)) + (_e668 * _e973.member.z)) - (_e673 * _e973.member.y));
                                let _e992 = ((((_e681 * _e973.member.y) - (_e663 * _e973.member.z)) + (_e668 * _e973.member.w)) + (_e673 * _e973.member.x));
                                let _e999 = ((((_e681 * _e973.member.z) + (_e663 * _e973.member.y)) - (_e668 * _e973.member.x)) + (_e673 * _e973.member.w));
                                let _e1006 = ((((_e681 * _e973.member.w) - (_e663 * _e973.member.x)) - (_e668 * _e973.member.y)) - (_e673 * _e973.member.z));
                                let _e1008 = local_7;
                                let _e1016 = ((_e681 * _e681) - (((_e663 * _e663) + (_e668 * _e668)) + (_e673 * _e673)));
                                let _e1028 = ((((_e1008.member_1.x * _e663) + (_e1008.member_1.y * _e668)) + (_e1008.member_1.z * _e673)) * 2f);
                                let _e1044 = (_e681 * 2f);
                                let _e1051 = (bitcast<f32>(_e686.x) + (((_e1008.member_1.x * _e1016) + (_e663 * _e1028)) + (((_e668 * _e1008.member_1.z) - (_e1008.member_1.y * _e673)) * _e1044)));
                                let _e1052 = (bitcast<f32>((_e686.x ^ ((_e686.x ^ _e686.y) & 4294967295u))) + (((_e1008.member_1.y * _e1016) + (_e668 * _e1028)) + (((_e673 * _e1008.member_1.x) - (_e1008.member_1.z * _e663)) * _e1044)));
                                let _e1053 = (bitcast<f32>((_e686.x ^ ((_e686.x ^ _e686.z) & 4294967295u))) + (((_e1008.member_1.z * _e1016) + (_e673 * _e1028)) + (((_e663 * _e1008.member_1.y) - (_e1008.member_1.x * _e668)) * _e1044)));
                                let _e1060 = ((((_e771.w * _e985) + (_e771.x * _e1006)) + (_e771.y * _e999)) - (_e771.z * _e992));
                                let _e1067 = ((((_e771.w * _e992) - (_e771.x * _e999)) + (_e771.y * _e1006)) + (_e771.z * _e985));
                                let _e1074 = ((((_e771.w * _e999) + (_e771.x * _e992)) - (_e771.y * _e985)) + (_e771.z * _e1006));
                                let _e1081 = ((((_e771.w * _e1006) - (_e771.x * _e985)) - (_e771.y * _e992)) - (_e771.z * _e999));
                                let _e1082 = vec4<f32>(_e1060, _e1067, _e1074, _e1081);
                                let _e1089 = ((_e771.w * _e771.w) - (((_e771.x * _e771.x) + (_e771.y * _e771.y)) + (_e771.z * _e771.z)));
                                let _e1098 = ((((_e1051 * _e771.x) + (_e1052 * _e771.y)) + (_e1053 * _e771.z)) * 2f);
                                let _e1114 = (_e771.w * 2f);
                                let _e1121 = (_e781.x + (((_e1051 * _e1089) + (_e771.x * _e1098)) + (((_e771.y * _e1053) - (_e1052 * _e771.z)) * _e1114)));
                                let _e1122 = (_e781.y + (((_e1052 * _e1089) + (_e771.y * _e1098)) + (((_e771.z * _e1051) - (_e1053 * _e771.x)) * _e1114)));
                                let _e1123 = (_e781.z + (((_e1053 * _e1089) + (_e771.z * _e1098)) + (((_e771.x * _e1052) - (_e1051 * _e771.y)) * _e1114)));
                                let _e1131 = global_2.member[((((_e764 * 26u) + 25u) * _e90) + _e100)];
                                let _e1133 = bitcast<f32>(_e1131.x);
                                let _e1138 = bitcast<f32>((_e1131.x ^ ((_e1131.x ^ _e1131.y) & 4294967295u)));
                                let _e1143 = bitcast<f32>((_e1131.x ^ ((_e1131.x ^ _e1131.z) & 4294967295u)));
                                let _e1150 = ((_e1081 * _e1081) - (((_e1060 * _e1060) + (_e1067 * _e1067)) + (_e1074 * _e1074)));
                                let _e1159 = ((((_e753 * _e1060) + (_e758 * _e1067)) + (_e763 * _e1074)) * 2f);
                                let _e1175 = (_e1081 * 2f);
                                let _e1182 = ((((_e753 * _e1150) + (_e1060 * _e1159)) + (((_e1067 * _e763) - (_e758 * _e1074)) * _e1175)) + _e1121);
                                let _e1183 = ((((_e758 * _e1150) + (_e1067 * _e1159)) + (((_e1074 * _e753) - (_e763 * _e1060)) * _e1175)) + _e1122);
                                let _e1184 = ((((_e763 * _e1150) + (_e1074 * _e1159)) + (((_e1060 * _e758) - (_e753 * _e1067)) * _e1175)) + _e1123);
                                let _e1193 = ((((_e1133 * _e771.x) + (_e1138 * _e771.y)) + (_e1143 * _e771.z)) * 2f);
                                let _e1226 = ((((_e730 * _e1060) + (_e735 * _e1067)) + (_e740 * _e1074)) * 2f);
                                let _e1248 = ((((_e730 * _e1150) + (_e1060 * _e1226)) + (((_e1067 * _e740) - (_e735 * _e1074)) * _e1175)) + _e1121);
                                let _e1249 = ((((_e735 * _e1150) + (_e1067 * _e1226)) + (((_e1074 * _e730) - (_e740 * _e1060)) * _e1175)) + _e1122);
                                let _e1250 = ((((_e740 * _e1150) + (_e1074 * _e1226)) + (((_e1060 * _e735) - (_e730 * _e1067)) * _e1175)) + _e1123);
                                global_3.member[(((_e785 + 3u) * _e90) + _e100)] = vec4<f32>(_e985, _e992, _e999, _e1006);
                                global_3.member[(((_e785 + 4u) * _e90) + _e100)] = vec4<f32>(_e1051, _e1052, _e1053, 0f);
                                global_3.member[(((_e785 + 5u) * _e90) + _e100)] = _e1082;
                                global_3.member[(((_e785 + 6u) * _e90) + _e100)] = vec4<f32>(_e1121, _e1122, _e1123, 0f);
                                global_3.member[(((_e785 + 7u) * _e90) + _e100)] = vec4<f32>((_e1248 - ((((_e1133 * _e1089) + (_e771.x * _e1193)) + (((_e771.y * _e1143) - (_e1138 * _e771.z)) * _e1114)) + _e781.x)), (_e1249 - ((((_e1138 * _e1089) + (_e771.y * _e1193)) + (((_e771.z * _e1133) - (_e1143 * _e771.x)) * _e1114)) + _e781.y)), (_e1250 - ((((_e1143 * _e1089) + (_e771.z * _e1193)) + (((_e771.x * _e1138) - (_e1133 * _e771.y)) * _e1114)) + _e781.z)), 0f);
                                global_3.member[(((_e785 + 8u) * _e90) + _e100)] = vec4<f32>((_e1182 - _e1248), (_e1183 - _e1249), (_e1184 - _e1250), 0f);
                                global_3.member[(((_e785 + 15u) * _e90) + _e100)] = vec4<f32>(_e1182, _e1183, _e1184, 0f);
                                global_8.member[((_e651.x * _e90) + _e100)] = type_13(_e1082, vec3<f32>(_e1121, _e1122, _e1123), 0u);
                            }
                            continue;
                            continuing {
                                phi_2262_ = _e639;
                                break if !(_e645);
                            }
                        }
                    }
                }
            }
            let _e1302 = (_e79 > 1u);
            if _e1302 {
                workgroupBarrier();
            }
            if _e81 {
                break;
            }
            let _e1303 = (_e83 < _e108.member_3);
            if _e1303 {
                if (_e83 <= _e108.member_3) {
                    let _e1307 = (_e108.member_3 - _e83);
                    phi_4535_ = type_51(_e1307, type_22(1u, _e1307));
                } else {
                    phi_4535_ = type_51(0u, type_22(0u, u32()));
                }
                let _e1311 = phi_4535_;
                phi_4539_ = _e1311;
            } else {
                phi_4539_ = type_51(0u, type_22(1u, 0u));
            }
            let _e1313 = phi_4539_;
            if _e81 {
                break;
            }
            let _e1315 = (_e1313.member / _e79);
            if _e81 {
                break;
            }
            if ((_e1313.member % _e79) > 0u) {
                phi_4556_ = (_e1315 + 1u);
            } else {
                phi_4556_ = _e1315;
            }
            let _e1320 = phi_4556_;
            phi_4563_ = type_52(type_22(_e83, _e1320), (_e79 - 1u), true);
            loop {
                let _e1325 = phi_4563_;
                let _e1327 = (_e1325.member_1 + 1u);
                if (select(1i, 0i, (_e1327 == 0u)) != 0i) {
                } else {
                    phi_20679_ = true;
                    break;
                }
                if (_e1325.member.member_1 > 0u) {
                    phi_4564_ = type_52(type_22((_e1325.member.member + _e1327), (_e1325.member.member_1 - 1u)), _e1325.member_1, _e1325.member_2);
                    phi_4595_ = type_22(1u, _e1325.member.member);
                } else {
                    phi_4564_ = _e1325;
                    phi_4595_ = type_22(0u, type_22().member_1);
                }
                let _e1348 = phi_4564_;
                let _e1350 = phi_4595_;
                let _e1354 = (bitcast<i32>(_e1350.member) != 0i);
                if _e1354 {
                    let _e1355 = (_e108.member_1 / 2u);
                    let _e1357 = ((_e108.member_1 % 2u) > 0u);
                    if _e1357 {
                        phi_4618_ = (_e1355 + 1u);
                    } else {
                        phi_4618_ = _e1355;
                    }
                    let _e1360 = phi_4618_;
                    phi_4621_ = type_22(0u, _e1360);
                    phi_4624_ = 0u;
                    loop {
                        let _e1363 = phi_4621_;
                        let _e1365 = phi_4624_;
                        local_8 = _e1365;
                        local_9 = _e1365;
                        if (_e1363.member < _e1363.member_1) {
                            phi_4622_ = type_22((_e1363.member + 1u), _e1363.member_1);
                            phi_4647_ = type_22(1u, _e1363.member);
                        } else {
                            phi_4622_ = _e1363;
                            phi_4647_ = type_22(0u, type_22().member_1);
                        }
                        let _e1378 = phi_4622_;
                        let _e1380 = phi_4647_;
                        let _e1384 = (bitcast<i32>(_e1380.member) != 0i);
                        if _e1384 {
                            let _e1385 = (2u * _e1380.member_1);
                            let _e1386 = (_e1385 + 1u);
                            let _e1387 = (_e1386 < _e108.member_1);
                            let _e1390 = ((_e108.member + _e1385) * 26u);
                            let _e1394 = global_2.member[((_e1390 * _e90) + _e100)];
                            let _e1399 = (_e1394.x ^ ((_e1394.x ^ _e1394.y) & 4294967295u));
                            let _e1407 = (_e1399 ^ ((_e1399 ^ (_e1394.z ^ ((_e1394.z ^ _e1394.w) & 4294967295u))) & 4294967295u));
                            let _e1412 = global_2.member[(((_e1390 + 1u) * _e90) + _e100)];
                            let _e1415 = ((_e108.member + select(_e1385, _e1386, _e1387)) * 26u);
                            let _e1419 = global_2.member[((_e1415 * _e90) + _e100)];
                            let _e1424 = (_e1419.x ^ ((_e1419.x ^ _e1419.y) & 4294967295u));
                            let _e1432 = (_e1424 ^ ((_e1424 ^ (_e1419.z ^ ((_e1419.z ^ _e1419.w) & 4294967295u))) & 4294967295u));
                            let _e1437 = global_2.member[(((_e1415 + 1u) * _e90) + _e100)];
                            if (_e1350.member_1 >= _e1407) {
                                phi_4794_ = select(_e1365, _e1385, (_e1350.member_1 < (_e1407 + _e1412.x)));
                            } else {
                                phi_4794_ = _e1365;
                            }
                            let _e1444 = phi_4794_;
                            if _e1387 {
                                if (_e1350.member_1 >= _e1432) {
                                    phi_4808_ = select(_e1444, _e1386, (_e1350.member_1 < (_e1432 + _e1437.x)));
                                } else {
                                    phi_4808_ = _e1444;
                                }
                                let _e1450 = phi_4808_;
                                phi_4809_ = _e1450;
                            } else {
                                phi_4809_ = _e1444;
                            }
                            let _e1452 = phi_4809_;
                            phi_4625_ = _e1452;
                        } else {
                            phi_4625_ = u32();
                        }
                        let _e1454 = phi_4625_;
                        continue;
                        continuing {
                            phi_4621_ = _e1378;
                            phi_4624_ = _e1454;
                            break if !(_e1384);
                        }
                    }
                    let _e1457 = local_8;
                    let _e1458 = (_e108.member + _e1457);
                    let _e1459 = (_e1458 * 26u);
                    let _e1463 = global_2.member[((_e1459 * _e90) + _e100)];
                    let _e1468 = (_e1463.x ^ ((_e1463.x ^ _e1463.y) & 4294967295u));
                    let _e1481 = global_2.member[(((_e1459 + 2u) * _e90) + _e100)];
                    let _e1483 = bitcast<f32>(_e1481.x);
                    let _e1487 = (_e1481.x ^ ((_e1481.x ^ _e1481.y) & 4294967295u));
                    let _e1488 = bitcast<f32>(_e1487);
                    let _e1493 = bitcast<f32>((_e1481.x ^ ((_e1481.x ^ _e1481.z) & 4294967295u)));
                    let _e1501 = bitcast<f32>((_e1487 ^ ((_e1487 ^ (_e1481.z ^ ((_e1481.z ^ _e1481.w) & 4294967295u))) & 4294967295u)));
                    let _e1506 = global_2.member[(((_e1459 + 6u) * _e90) + _e100)];
                    let _e1509 = local_9;
                    if (_e1509 == 0u) {
                        phi_5871_ = vec4<f32>(0f, 0f, 0f, 1f);
                    } else {
                        let _e1518 = global_3.member[(((((_e108.member + _e1468) * 18u) + 5u) * _e90) + _e100)];
                        phi_5871_ = _e1518;
                    }
                    let _e1520 = phi_5871_;
                    let _e1531 = ((((_e1520.w * _e1483) + (_e1520.x * _e1501)) + (_e1520.y * _e1493)) - (_e1520.z * _e1488));
                    let _e1538 = ((((_e1520.w * _e1488) - (_e1520.x * _e1493)) + (_e1520.y * _e1501)) + (_e1520.z * _e1483));
                    let _e1545 = ((((_e1520.w * _e1493) + (_e1520.x * _e1488)) - (_e1520.y * _e1483)) + (_e1520.z * _e1501));
                    let _e1552 = ((((_e1520.w * _e1501) - (_e1520.x * _e1483)) - (_e1520.y * _e1488)) - (_e1520.z * _e1493));
                    let _e1553 = (_e1350.member_1 - (_e1468 ^ ((_e1468 ^ (_e1463.z ^ ((_e1463.z ^ _e1463.w) & 4294967295u))) & 4294967295u)));
                    phi_5907_ = type_22(0u, 3u);
                    phi_5910_ = vec3<f32>(0f, 0f, 0f);
                    phi_5912_ = 0u;
                    loop {
                        let _e1555 = phi_5907_;
                        let _e1557 = phi_5910_;
                        let _e1559 = phi_5912_;
                        local_10 = _e1559;
                        local_11 = _e1559;
                        local_12 = _e1557;
                        local_13 = _e1557;
                        if (_e1555.member < _e1555.member_1) {
                            phi_5908_ = type_22((_e1555.member + 1u), _e1555.member_1);
                            phi_5935_ = type_22(1u, _e1555.member);
                        } else {
                            phi_5908_ = _e1555;
                            phi_5935_ = type_22(0u, type_22().member_1);
                        }
                        let _e1572 = phi_5908_;
                        let _e1574 = phi_5935_;
                        let _e1578 = (bitcast<i32>(_e1574.member) != 0i);
                        if _e1578 {
                            if ((_e1506.x & (1u << bitcast<u32>((_e1574.member_1 & 31u)))) == 0u) {
                                if (_e1559 == _e1553) {
                                    switch bitcast<i32>(_e1574.member_1) {
                                        case 0: {
                                            phi_5962_ = vec3<f32>(1f, 0f, 0f);
                                            break;
                                        }
                                        case 1: {
                                            phi_5962_ = vec3<f32>(0f, 1f, 0f);
                                            break;
                                        }
                                        case 2: {
                                            phi_5962_ = vec3<f32>(0f, 0f, 1f);
                                            break;
                                        }
                                        default: {
                                            phi_5962_ = vec3<f32>(0f, 0f, 0f);
                                            break;
                                        }
                                    }
                                    let _e1587 = phi_5962_;
                                    let _e1594 = ((_e1552 * _e1552) - (((_e1531 * _e1531) + (_e1538 * _e1538)) + (_e1545 * _e1545)));
                                    let _e1606 = ((((_e1587.x * _e1531) + (_e1587.y * _e1538)) + (_e1587.z * _e1545)) * 2f);
                                    let _e1622 = (_e1552 * 2f);
                                    phi_6014_ = vec3<f32>((((_e1587.x * _e1594) + (_e1531 * _e1606)) + (((_e1538 * _e1587.z) - (_e1587.y * _e1545)) * _e1622)), (((_e1587.y * _e1594) + (_e1538 * _e1606)) + (((_e1545 * _e1587.x) - (_e1587.z * _e1531)) * _e1622)), (((_e1587.z * _e1594) + (_e1545 * _e1606)) + (((_e1531 * _e1587.y) - (_e1587.x * _e1538)) * _e1622)));
                                } else {
                                    phi_6014_ = _e1557;
                                }
                                let _e1631 = phi_6014_;
                                phi_6016_ = _e1631;
                                phi_6017_ = (_e1559 + 1u);
                            } else {
                                phi_6016_ = _e1557;
                                phi_6017_ = _e1559;
                            }
                            let _e1634 = phi_6016_;
                            let _e1636 = phi_6017_;
                            phi_5911_ = _e1634;
                            phi_5913_ = _e1636;
                        } else {
                            phi_5911_ = vec3<f32>();
                            phi_5913_ = u32();
                        }
                        let _e1638 = phi_5911_;
                        let _e1640 = phi_5913_;
                        continue;
                        continuing {
                            phi_5907_ = _e1572;
                            phi_5910_ = _e1638;
                            phi_5912_ = _e1640;
                            break if !(_e1578);
                        }
                    }
                    let _e1644 = ((_e1506.x >> bitcast<u32>(3u)) & 7u);
                    let _e1646 = (3u - countOneBits(_e1644));
                    if (_e1646 == 1u) {
                        let _e1717 = local_11;
                        if (_e1717 == _e1553) {
                            let _e1720 = (~(_e1644) & 7u);
                            switch bitcast<i32>(select(firstTrailingBit(_e1720), 32u, (_e1720 == 0u))) {
                                case 0: {
                                    phi_6043_ = vec3<f32>(1f, 0f, 0f);
                                    break;
                                }
                                case 1: {
                                    phi_6043_ = vec3<f32>(0f, 1f, 0f);
                                    break;
                                }
                                case 2: {
                                    phi_6043_ = vec3<f32>(0f, 0f, 1f);
                                    break;
                                }
                                default: {
                                    phi_6043_ = vec3<f32>(0f, 0f, 0f);
                                    break;
                                }
                            }
                            let _e1726 = phi_6043_;
                            let _e1733 = ((_e1552 * _e1552) - (((_e1531 * _e1531) + (_e1538 * _e1538)) + (_e1545 * _e1545)));
                            let _e1745 = ((((_e1726.x * _e1531) + (_e1726.y * _e1538)) + (_e1726.z * _e1545)) * 2f);
                            let _e1761 = (_e1552 * 2f);
                            phi_6095_ = vec3<f32>((((_e1726.x * _e1733) + (_e1531 * _e1745)) + (((_e1538 * _e1726.z) - (_e1726.y * _e1545)) * _e1761)), (((_e1726.y * _e1733) + (_e1538 * _e1745)) + (((_e1545 * _e1726.x) - (_e1726.z * _e1531)) * _e1761)), (((_e1726.z * _e1733) + (_e1545 * _e1745)) + (((_e1531 * _e1726.y) - (_e1726.x * _e1538)) * _e1761)));
                        } else {
                            phi_6095_ = vec3<f32>(0f, 0f, 0f);
                        }
                        let _e1770 = phi_6095_;
                        phi_6180_ = _e1770;
                    } else {
                        if (_e1646 == 3u) {
                            let _e1649 = (_e1531 + _e1531);
                            let _e1650 = (_e1538 + _e1538);
                            let _e1651 = (_e1545 + _e1545);
                            let _e1652 = (_e1531 * _e1649);
                            let _e1653 = (_e1531 * _e1650);
                            let _e1654 = (_e1531 * _e1651);
                            let _e1655 = (_e1538 * _e1650);
                            let _e1656 = (_e1538 * _e1651);
                            let _e1657 = (_e1545 * _e1651);
                            let _e1658 = (_e1552 * _e1649);
                            let _e1659 = (_e1552 * _e1650);
                            let _e1660 = (_e1552 * _e1651);
                            phi_6129_ = type_22(0u, 3u);
                            phi_6132_ = vec3<f32>(0f, 0f, 0f);
                            loop {
                                let _e1677 = phi_6129_;
                                let _e1679 = phi_6132_;
                                local_37 = _e1679;
                                if (_e1677.member < _e1677.member_1) {
                                    phi_6130_ = type_22((_e1677.member + 1u), _e1677.member_1);
                                    phi_6155_ = type_22(1u, _e1677.member);
                                } else {
                                    phi_6130_ = _e1677;
                                    phi_6155_ = type_22(0u, type_22().member_1);
                                }
                                let _e1692 = phi_6130_;
                                let _e1694 = phi_6155_;
                                let _e1698 = (bitcast<i32>(_e1694.member) != 0i);
                                if _e1698 {
                                    let _e1700 = local_10;
                                    if ((_e1700 + _e1694.member_1) == _e1553) {
                                        if (_e1694.member_1 == 0u) {
                                            phi_6177_ = vec3<f32>((1f - (_e1655 + _e1657)), (_e1653 + _e1660), (_e1654 - _e1659));
                                        } else {
                                            phi_6177_ = select(vec3<f32>((_e1654 + _e1659), (_e1656 - _e1658), (1f - (_e1652 + _e1655))), vec3<f32>((_e1653 - _e1660), (1f - (_e1652 + _e1657)), (_e1656 + _e1658)), vec3((_e1694.member_1 == 1u)));
                                        }
                                        let _e1708 = phi_6177_;
                                        phi_6178_ = _e1708;
                                    } else {
                                        phi_6178_ = _e1679;
                                    }
                                    let _e1710 = phi_6178_;
                                    phi_6133_ = _e1710;
                                } else {
                                    phi_6133_ = vec3<f32>();
                                }
                                let _e1712 = phi_6133_;
                                continue;
                                continuing {
                                    phi_6129_ = _e1692;
                                    phi_6132_ = _e1712;
                                    break if !(_e1698);
                                }
                            }
                            let _e5641 = local_37;
                            phi_6179_ = _e5641;
                        } else {
                            phi_6179_ = vec3<f32>(0f, 0f, 0f);
                        }
                        let _e1715 = phi_6179_;
                        phi_6180_ = _e1715;
                    }
                    let _e1772 = phi_6180_;
                    let _e1773 = (_e1458 * 18u);
                    let _e1779 = global_3.member[(((_e1773 + 15u) * _e90) + _e100)];
                    let _e1788 = global_3.member[(((_e1773 + 8u) * _e90) + _e100)];
                    let _e1792 = (_e1779.x - _e1788.x);
                    let _e1793 = (_e1779.y - _e1788.y);
                    let _e1794 = (_e1779.z - _e1788.z);
                    if _e1357 {
                        phi_6219_ = (_e1355 + 1u);
                    } else {
                        phi_6219_ = _e1355;
                    }
                    let _e1797 = phi_6219_;
                    phi_6222_ = type_22(0u, _e1797);
                    loop {
                        let _e1800 = phi_6222_;
                        if (_e1800.member < _e1800.member_1) {
                            phi_6223_ = type_22((_e1800.member + 1u), _e1800.member_1);
                            phi_6246_ = type_22(1u, _e1800.member);
                        } else {
                            phi_6223_ = _e1800;
                            phi_6246_ = type_22(0u, type_22().member_1);
                        }
                        let _e1813 = phi_6223_;
                        let _e1815 = phi_6246_;
                        let _e1819 = (bitcast<i32>(_e1815.member) != 0i);
                        if _e1819 {
                            let _e1820 = (2u * _e1815.member_1);
                            let _e1821 = (_e1820 + 1u);
                            let _e1822 = (_e1821 < _e108.member_1);
                            let _e1825 = (6u + (_e1350.member_1 / 32u));
                            let _e1826 = (_e108.member + _e1820);
                            let _e1828 = (_e1825 / 4u);
                            let _e1833 = global_2.member[((((_e1826 * 26u) + _e1828) * _e90) + _e100)];
                            let _e1834 = (_e1825 % 4u);
                            let _e1836 = (0u - (_e1834 & 1u));
                            let _e1840 = (0u - ((_e1834 >> bitcast<u32>(1i)) & 1u));
                            let _e1845 = (_e1833.x ^ ((_e1833.x ^ _e1833.y) & _e1836));
                            let _e1854 = (_e108.member + select(_e1820, _e1821, _e1822));
                            let _e1860 = global_2.member[((((_e1854 * 26u) + _e1828) * _e90) + _e100)];
                            let _e1865 = (_e1860.x ^ ((_e1860.x ^ _e1860.y) & _e1836));
                            let _e1880 = global_3.member[((((_e1826 * 18u) + 15u) * _e90) + _e100)];
                            let _e1890 = global_3.member[((((_e1854 * 18u) + 15u) * _e90) + _e100)];
                            let _e1897 = (1u << bitcast<u32>(((_e1350.member_1 % 32u) & 31u)));
                            let _e1899 = (((_e1845 ^ ((_e1845 ^ (_e1833.z ^ ((_e1833.z ^ _e1833.w) & _e1836))) & _e1840)) & _e1897) != 0u);
                            if _e1899 {
                                let _e1900 = (_e1880.x - _e1792);
                                let _e1901 = (_e1880.y - _e1793);
                                let _e1902 = (_e1880.z - _e1794);
                                let _e1917 = local_12;
                                phi_6375_ = (_e1917 + vec3<f32>(((_e1772.y * _e1902) - (_e1901 * _e1772.z)), ((_e1772.z * _e1900) - (_e1902 * _e1772.x)), ((_e1772.x * _e1901) - (_e1900 * _e1772.y))));
                            } else {
                                phi_6375_ = vec3<f32>(0f, 0f, 0f);
                            }
                            let _e1920 = phi_6375_;
                            if _e1899 {
                                phi_6385_ = _e1772.z;
                                phi_6386_ = _e1772.y;
                                phi_6387_ = _e1772.x;
                            } else {
                                phi_6385_ = 0f;
                                phi_6386_ = 0f;
                                phi_6387_ = 0f;
                            }
                            let _e1925 = phi_6385_;
                            let _e1927 = phi_6386_;
                            let _e1929 = phi_6387_;
                            let _e1932 = (_e116 + ((_e1815.member_1 * 12u) * _e108.member_3));
                            let _e1933 = (_e1350.member_1 * 6u);
                            global_9.member[(_e1932 + _e1933)] = _e1920.x;
                            let _e1938 = (_e1933 + 1u);
                            global_9.member[(_e1932 + _e1938)] = _e1920.y;
                            let _e1943 = (_e1933 + 2u);
                            global_9.member[(_e1932 + _e1943)] = _e1920.z;
                            let _e1948 = (_e1933 + 3u);
                            global_9.member[(_e1932 + _e1948)] = _e1929;
                            let _e1952 = (_e1933 + 4u);
                            global_9.member[(_e1932 + _e1952)] = _e1927;
                            let _e1956 = (_e1933 + 5u);
                            global_9.member[(_e1932 + _e1956)] = _e1925;
                            if _e1822 {
                                let _e1961 = (((_e1865 ^ ((_e1865 ^ (_e1860.z ^ ((_e1860.z ^ _e1860.w) & _e1836))) & _e1840)) & _e1897) != 0u);
                                if _e1961 {
                                    let _e1962 = (_e1890.x - _e1792);
                                    let _e1963 = (_e1890.y - _e1793);
                                    let _e1964 = (_e1890.z - _e1794);
                                    let _e1979 = local_13;
                                    phi_6461_ = (_e1979 + vec3<f32>(((_e1772.y * _e1964) - (_e1963 * _e1772.z)), ((_e1772.z * _e1962) - (_e1964 * _e1772.x)), ((_e1772.x * _e1963) - (_e1962 * _e1772.y))));
                                } else {
                                    phi_6461_ = vec3<f32>(0f, 0f, 0f);
                                }
                                let _e1982 = phi_6461_;
                                if _e1961 {
                                    phi_6471_ = _e1772.z;
                                    phi_6472_ = _e1772.y;
                                    phi_6473_ = _e1772.x;
                                } else {
                                    phi_6471_ = 0f;
                                    phi_6472_ = 0f;
                                    phi_6473_ = 0f;
                                }
                                let _e1987 = phi_6471_;
                                let _e1989 = phi_6472_;
                                let _e1991 = phi_6473_;
                                let _e1994 = (_e116 + ((_e1821 * 6u) * _e108.member_3));
                                global_9.member[(_e1994 + _e1933)] = _e1982.x;
                                global_9.member[(_e1994 + _e1938)] = _e1982.y;
                                global_9.member[(_e1994 + _e1943)] = _e1982.z;
                                global_9.member[(_e1994 + _e1948)] = _e1991;
                                global_9.member[(_e1994 + _e1952)] = _e1989;
                                global_9.member[(_e1994 + _e1956)] = _e1987;
                            }
                        }
                        continue;
                        continuing {
                            phi_6222_ = _e1813;
                            break if !(_e1819);
                        }
                    }
                }
                continue;
                continuing {
                    phi_4563_ = _e1348;
                    phi_20679_ = false;
                    break if !(_e1354);
                }
            }
            let _e2019 = phi_20679_;
            if _e2019 {
                break;
            }
            if _e95 {
                if (_e108.member_1 > 0u) {
                    if (_e83 == 0u) {
                        phi_6529_ = type_22(0u, _e108.member_1);
                        loop {
                            let _e2024 = phi_6529_;
                            if (_e2024.member < _e2024.member_1) {
                                phi_6530_ = type_22((_e2024.member + 1u), _e2024.member_1);
                                phi_6553_ = type_22(1u, _e2024.member);
                            } else {
                                phi_6530_ = _e2024;
                                phi_6553_ = type_22(0u, type_22().member_1);
                            }
                            let _e2037 = phi_6530_;
                            let _e2039 = phi_6553_;
                            let _e2043 = (bitcast<i32>(_e2039.member) != 0i);
                            if _e2043 {
                                let _e2044 = (_e108.member + _e2039.member_1);
                                let _e2045 = (_e2044 * 26u);
                                let _e2049 = global_2.member[((_e2045 * _e90) + _e100)];
                                let _e2054 = (_e2049.x ^ ((_e2049.x ^ _e2049.y) & 4294967295u));
                                let _e2062 = (_e2054 ^ ((_e2054 ^ (_e2049.z ^ ((_e2049.z ^ _e2049.w) & 4294967295u))) & 4294967295u));
                                let _e2067 = global_2.member[(((_e2045 + 2u) * _e90) + _e100)];
                                let _e2069 = bitcast<f32>(_e2067.x);
                                let _e2073 = (_e2067.x ^ ((_e2067.x ^ _e2067.y) & 4294967295u));
                                let _e2074 = bitcast<f32>(_e2073);
                                let _e2079 = bitcast<f32>((_e2067.x ^ ((_e2067.x ^ _e2067.z) & 4294967295u)));
                                let _e2087 = bitcast<f32>((_e2073 ^ ((_e2073 ^ (_e2067.z ^ ((_e2067.z ^ _e2067.w) & 4294967295u))) & 4294967295u)));
                                let _e2092 = global_2.member[(((_e2045 + 6u) * _e90) + _e100)];
                                let _e2098 = global_2.member[(((_e2045 + 25u) * _e90) + _e100)];
                                let _e2100 = bitcast<f32>(_e2098.x);
                                let _e2105 = bitcast<f32>((_e2098.x ^ ((_e2098.x ^ _e2098.y) & 4294967295u)));
                                let _e2110 = bitcast<f32>((_e2098.x ^ ((_e2098.x ^ _e2098.z) & 4294967295u)));
                                phi_7664_ = type_22(0u, 3u);
                                phi_7667_ = vec3<f32>(0f, 0f, 0f);
                                phi_7669_ = 0u;
                                loop {
                                    let _e2112 = phi_7664_;
                                    let _e2114 = phi_7667_;
                                    let _e2116 = phi_7669_;
                                    local_14 = _e2116;
                                    local_15 = _e2116;
                                    local_16 = _e2114;
                                    local_17 = _e2114;
                                    local_18 = _e2114;
                                    local_19 = _e2114;
                                    if (_e2112.member < _e2112.member_1) {
                                        phi_7665_ = type_22((_e2112.member + 1u), _e2112.member_1);
                                        phi_7692_ = type_22(1u, _e2112.member);
                                    } else {
                                        phi_7665_ = _e2112;
                                        phi_7692_ = type_22(0u, type_22().member_1);
                                    }
                                    let _e2129 = phi_7665_;
                                    let _e2131 = phi_7692_;
                                    let _e2135 = (bitcast<i32>(_e2131.member) != 0i);
                                    if _e2135 {
                                        if ((_e2092.x & (1u << bitcast<u32>((_e2131.member_1 & 31u)))) == 0u) {
                                            let _e2146 = global_6.member[(((_e108.member_2 + (_e2062 + _e2116)) * _e90) + _e100)];
                                            switch bitcast<i32>(_e2131.member_1) {
                                                case 0: {
                                                    phi_7722_ = vec3<f32>(_e2146, 0f, 0f);
                                                    break;
                                                }
                                                case 1: {
                                                    phi_7722_ = vec3<f32>(0f, _e2146, 0f);
                                                    break;
                                                }
                                                case 2: {
                                                    phi_7722_ = vec3<f32>(0f, 0f, _e2146);
                                                    break;
                                                }
                                                default: {
                                                    phi_7722_ = vec3<f32>(0f, 0f, 0f);
                                                    break;
                                                }
                                            }
                                            let _e2152 = phi_7722_;
                                            phi_7735_ = (_e2114 + _e2152);
                                            phi_7736_ = (_e2116 + 1u);
                                        } else {
                                            phi_7735_ = _e2114;
                                            phi_7736_ = _e2116;
                                        }
                                        let _e2156 = phi_7735_;
                                        let _e2158 = phi_7736_;
                                        phi_7668_ = _e2156;
                                        phi_7670_ = _e2158;
                                    } else {
                                        phi_7668_ = vec3<f32>();
                                        phi_7670_ = u32();
                                    }
                                    let _e2160 = phi_7668_;
                                    let _e2162 = phi_7670_;
                                    continue;
                                    continuing {
                                        phi_7664_ = _e2129;
                                        phi_7667_ = _e2160;
                                        phi_7669_ = _e2162;
                                        break if !(_e2135);
                                    }
                                }
                                let _e2166 = ((_e2092.x >> bitcast<u32>(3u)) & 7u);
                                let _e2168 = (3u - countOneBits(_e2166));
                                if (_e2168 == 1u) {
                                    let _e2195 = (~(_e2166) & 7u);
                                    let _e2200 = local_15;
                                    let _e2206 = global_6.member[(((_e108.member_2 + (_e2062 + _e2200)) * _e90) + _e100)];
                                    switch bitcast<i32>(select(firstTrailingBit(_e2195), 32u, (_e2195 == 0u))) {
                                        case 0: {
                                            phi_7765_ = vec3<f32>(_e2206, 0f, 0f);
                                            break;
                                        }
                                        case 1: {
                                            phi_7765_ = vec3<f32>(0f, _e2206, 0f);
                                            break;
                                        }
                                        case 2: {
                                            phi_7765_ = vec3<f32>(0f, 0f, _e2206);
                                            break;
                                        }
                                        default: {
                                            phi_7765_ = vec3<f32>(0f, 0f, 0f);
                                            break;
                                        }
                                    }
                                    let _e2212 = phi_7765_;
                                    phi_7814_ = _e2212;
                                } else {
                                    if (_e2168 == 3u) {
                                        let _e2172 = local_14;
                                        let _e2173 = (_e2062 + _e2172);
                                        let _e2178 = global_6.member[(((_e108.member_2 + _e2173) * _e90) + _e100)];
                                        let _e2184 = global_6.member[(((_e108.member_2 + (_e2173 + 1u)) * _e90) + _e100)];
                                        let _e2190 = global_6.member[(((_e108.member_2 + (_e2173 + 2u)) * _e90) + _e100)];
                                        phi_7813_ = vec3<f32>(_e2178, _e2184, _e2190);
                                    } else {
                                        phi_7813_ = vec3<f32>(0f, 0f, 0f);
                                    }
                                    let _e2193 = phi_7813_;
                                    phi_7814_ = _e2193;
                                }
                                let _e2214 = phi_7814_;
                                if (_e2039.member_1 == 0u) {
                                    let _e2530 = local_19;
                                    let _e2531 = type_5(_e2530, 0u, _e2214, 0u);
                                    phi_8394_ = _e2531;
                                    phi_8395_ = _e2531;
                                } else {
                                    let _e2216 = (_e108.member + _e2054);
                                    let _e2217 = (_e2216 * 18u);
                                    let _e2223 = global_3.member[(((_e2217 + 5u) * _e90) + _e100)];
                                    let _e2233 = global_3.member[(((_e2217 + 6u) * _e90) + _e100)];
                                    let _e2242 = global_3.member[(((_e2217 + 11u) * _e90) + _e100)];
                                    let _e2251 = global_3.member[(((_e2217 + 12u) * _e90) + _e100)];
                                    let _e2261 = global_2.member[((((_e2216 * 26u) + 25u) * _e90) + _e100)];
                                    let _e2263 = bitcast<f32>(_e2261.x);
                                    let _e2268 = bitcast<f32>((_e2261.x ^ ((_e2261.x ^ _e2261.y) & 4294967295u)));
                                    let _e2273 = bitcast<f32>((_e2261.x ^ ((_e2261.x ^ _e2261.z) & 4294967295u)));
                                    let _e2280 = ((((_e2223.w * _e2069) + (_e2223.x * _e2087)) + (_e2223.y * _e2079)) - (_e2223.z * _e2074));
                                    let _e2287 = ((((_e2223.w * _e2074) - (_e2223.x * _e2079)) + (_e2223.y * _e2087)) + (_e2223.z * _e2069));
                                    let _e2294 = ((((_e2223.w * _e2079) + (_e2223.x * _e2074)) - (_e2223.y * _e2069)) + (_e2223.z * _e2087));
                                    let _e2301 = ((((_e2223.w * _e2087) - (_e2223.x * _e2069)) - (_e2223.y * _e2074)) - (_e2223.z * _e2079));
                                    let _e2308 = ((_e2301 * _e2301) - (((_e2280 * _e2280) + (_e2287 * _e2287)) + (_e2294 * _e2294)));
                                    let _e2310 = local_16;
                                    let _e2314 = local_17;
                                    let _e2318 = local_18;
                                    let _e2326 = ((((_e2310.x * _e2280) + (_e2314.y * _e2287)) + (_e2318.z * _e2294)) * 2f);
                                    let _e2342 = (_e2301 * 2f);
                                    let _e2346 = (((_e2310.x * _e2308) + (_e2280 * _e2326)) + (((_e2287 * _e2318.z) - (_e2314.y * _e2294)) * _e2342));
                                    let _e2347 = (((_e2314.y * _e2308) + (_e2287 * _e2326)) + (((_e2294 * _e2310.x) - (_e2318.z * _e2280)) * _e2342));
                                    let _e2348 = (((_e2318.z * _e2308) + (_e2294 * _e2326)) + (((_e2280 * _e2314.y) - (_e2310.x * _e2287)) * _e2342));
                                    let _e2361 = ((((_e2214.x * _e2280) + (_e2214.y * _e2287)) + (_e2214.z * _e2294)) * 2f);
                                    let _e2380 = (((_e2214.x * _e2308) + (_e2280 * _e2361)) + (((_e2287 * _e2214.z) - (_e2214.y * _e2294)) * _e2342));
                                    let _e2381 = (((_e2214.y * _e2308) + (_e2287 * _e2361)) + (((_e2294 * _e2214.x) - (_e2214.z * _e2280)) * _e2342));
                                    let _e2382 = (((_e2214.z * _e2308) + (_e2294 * _e2361)) + (((_e2280 * _e2214.y) - (_e2214.x * _e2287)) * _e2342));
                                    let _e2383 = vec3<f32>(_e2380, _e2381, _e2382);
                                    let _e2385 = (_e2044 * 18u);
                                    let _e2391 = global_3.member[(((_e2385 + 5u) * _e90) + _e100)];
                                    let _e2401 = global_3.member[(((_e2385 + 6u) * _e90) + _e100)];
                                    let _e2410 = global_3.member[(((_e2385 + 8u) * _e90) + _e100)];
                                    let _e2420 = ((_e2391.w * _e2391.w) - (((_e2391.x * _e2391.x) + (_e2391.y * _e2391.y)) + (_e2391.z * _e2391.z)));
                                    let _e2429 = ((((_e2100 * _e2391.x) + (_e2105 * _e2391.y)) + (_e2110 * _e2391.z)) * 2f);
                                    let _e2445 = (_e2391.w * 2f);
                                    let _e2461 = ((_e2223.w * _e2223.w) - (((_e2223.x * _e2223.x) + (_e2223.y * _e2223.y)) + (_e2223.z * _e2223.z)));
                                    let _e2470 = ((((_e2263 * _e2223.x) + (_e2268 * _e2223.y)) + (_e2273 * _e2223.z)) * 2f);
                                    let _e2486 = (_e2223.w * 2f);
                                    let _e2496 = (((((_e2100 * _e2420) + (_e2391.x * _e2429)) + (((_e2391.y * _e2110) - (_e2105 * _e2391.z)) * _e2445)) + _e2401.x) - ((((_e2263 * _e2461) + (_e2223.x * _e2470)) + (((_e2223.y * _e2273) - (_e2268 * _e2223.z)) * _e2486)) + _e2233.x));
                                    let _e2497 = (((((_e2105 * _e2420) + (_e2391.y * _e2429)) + (((_e2391.z * _e2100) - (_e2110 * _e2391.x)) * _e2445)) + _e2401.y) - ((((_e2268 * _e2461) + (_e2223.y * _e2470)) + (((_e2223.z * _e2263) - (_e2273 * _e2223.x)) * _e2486)) + _e2233.y));
                                    let _e2498 = (((((_e2110 * _e2420) + (_e2391.z * _e2429)) + (((_e2391.x * _e2105) - (_e2100 * _e2391.y)) * _e2445)) + _e2401.z) - ((((_e2273 * _e2461) + (_e2223.z * _e2470)) + (((_e2223.x * _e2268) - (_e2263 * _e2223.y)) * _e2486)) + _e2233.z));
                                    phi_8394_ = type_5(vec3<f32>((((_e2242.x + _e2346) + ((_e2251.y * _e2498) - (_e2497 * _e2251.z))) + ((_e2381 * _e2410.z) - (_e2410.y * _e2382))), (((_e2242.y + _e2347) + ((_e2251.z * _e2496) - (_e2498 * _e2251.x))) + ((_e2382 * _e2410.x) - (_e2410.z * _e2380))), (((_e2242.z + _e2348) + ((_e2251.x * _e2497) - (_e2496 * _e2251.y))) + ((_e2380 * _e2410.y) - (_e2410.x * _e2381)))), 0u, (vec3<f32>(_e2251.x, _e2251.y, _e2251.z) + _e2383), 0u);
                                    phi_8395_ = type_5(vec3<f32>(_e2346, _e2347, _e2348), 0u, _e2383, 0u);
                                }
                                let _e2533 = phi_8394_;
                                let _e2535 = phi_8395_;
                                let _e2537 = (_e2044 * 18u);
                                global_3.member[(((_e2537 + 9u) * _e90) + _e100)] = vec4<f32>(_e2535.member.x, _e2535.member.y, _e2535.member.z, 0f);
                                global_3.member[(((_e2537 + 10u) * _e90) + _e100)] = vec4<f32>(_e2535.member_2.x, _e2535.member_2.y, _e2535.member_2.z, 0f);
                                global_3.member[(((_e2537 + 11u) * _e90) + _e100)] = vec4<f32>(_e2533.member.x, _e2533.member.y, _e2533.member.z, 0f);
                                global_3.member[(((_e2537 + 12u) * _e90) + _e100)] = vec4<f32>(_e2533.member_2.x, _e2533.member_2.y, _e2533.member_2.z, 0f);
                            }
                            continue;
                            continuing {
                                phi_6529_ = _e2037;
                                break if !(_e2043);
                            }
                        }
                    }
                }
            }
            if _e1302 {
                workgroupBarrier();
            }
            let _e2580 = global_7.member.member_21;
            let _e2581 = (_e2580 != 0u);
            let _e2585 = (_e100 * (_e108.member_3 * _e108.member_3));
            let _e2586 = ((_e108.member_5 * _e90) + _e2585);
            let _e2587 = type_48(_e2586, _e108.member_3, _e108.member_3, _e108.member_3, 1u, 0u);
            if _e2581 {
                phi_8468_ = type_48((((_e2580 + _e108.member_5) * _e90) + _e2585), _e108.member_3, _e108.member_3, _e108.member_3, 1u, 0u);
            } else {
                phi_8468_ = _e2587;
            }
            let _e2593 = phi_8468_;
            let _e2594 = select(_e1302, false, _e2581);
            if _e2594 {
            } else {
                if (_e83 < _e2593.member_2) {
                    phi_8485_ = type_22(0u, _e2593.member_1);
                    loop {
                        let _e2600 = phi_8485_;
                        if (_e2600.member < _e2600.member_1) {
                            phi_8486_ = type_22((_e2600.member + 1u), _e2600.member_1);
                            phi_8509_ = type_22(1u, _e2600.member);
                        } else {
                            phi_8486_ = _e2600;
                            phi_8509_ = type_22(0u, type_22().member_1);
                        }
                        let _e2613 = phi_8486_;
                        let _e2615 = phi_8509_;
                        let _e2619 = (bitcast<i32>(_e2615.member) != 0i);
                        if _e2619 {
                            global_5.member[(((_e2593.member + ((_e83 * _e2593.member_3) + _e2615.member_1)) * _e2593.member_4) + _e2593.member_5)] = 0f;
                        }
                        continue;
                        continuing {
                            phi_8485_ = _e2613;
                            break if !(_e2619);
                        }
                    }
                }
                if _e2581 {
                    if _e1303 {
                        phi_8536_ = type_22(0u, _e108.member_3);
                        loop {
                            let _e2634 = phi_8536_;
                            if (_e2634.member < _e2634.member_1) {
                                phi_8537_ = type_22((_e2634.member + 1u), _e2634.member_1);
                                phi_8560_ = type_22(1u, _e2634.member);
                            } else {
                                phi_8537_ = _e2634;
                                phi_8560_ = type_22(0u, type_22().member_1);
                            }
                            let _e2647 = phi_8537_;
                            let _e2649 = phi_8560_;
                            let _e2653 = (bitcast<i32>(_e2649.member) != 0i);
                            if _e2653 {
                                global_5.member[(_e2586 + ((_e83 * _e108.member_3) + _e2649.member_1))] = 0f;
                            }
                            continue;
                            continuing {
                                phi_8536_ = _e2647;
                                break if !(_e2653);
                            }
                        }
                    }
                }
            }
            let _e2660 = (_e135 + 3u);
            if _e1302 {
                workgroupBarrier();
            }
            if _e2594 {
                if (_e83 >= _e108.member_3) {
                } else {
                    let _e2662 = (_e108.member_1 / 2u);
                    let _e2664 = ((_e108.member_1 % 2u) > 0u);
                    if _e2664 {
                        phi_8606_ = (_e2662 + 1u);
                    } else {
                        phi_8606_ = _e2662;
                    }
                    let _e2667 = phi_8606_;
                    phi_8609_ = type_22(0u, _e2667);
                    phi_8612_ = 0u;
                    loop {
                        let _e2670 = phi_8609_;
                        let _e2672 = phi_8612_;
                        local_20 = _e2672;
                        local_21 = _e2672;
                        if (_e2670.member < _e2670.member_1) {
                            phi_8610_ = type_22((_e2670.member + 1u), _e2670.member_1);
                            phi_8635_ = type_22(1u, _e2670.member);
                        } else {
                            phi_8610_ = _e2670;
                            phi_8635_ = type_22(0u, type_22().member_1);
                        }
                        let _e2685 = phi_8610_;
                        let _e2687 = phi_8635_;
                        let _e2691 = (bitcast<i32>(_e2687.member) != 0i);
                        if _e2691 {
                            let _e2692 = (2u * _e2687.member_1);
                            let _e2693 = (_e2692 + 1u);
                            let _e2694 = (_e2693 < _e108.member_1);
                            let _e2697 = ((_e108.member + _e2692) * 26u);
                            let _e2701 = global_2.member[((_e2697 * _e90) + _e100)];
                            let _e2706 = (_e2701.x ^ ((_e2701.x ^ _e2701.y) & 4294967295u));
                            let _e2714 = (_e2706 ^ ((_e2706 ^ (_e2701.z ^ ((_e2701.z ^ _e2701.w) & 4294967295u))) & 4294967295u));
                            let _e2719 = global_2.member[(((_e2697 + 1u) * _e90) + _e100)];
                            let _e2722 = ((_e108.member + select(_e2692, _e2693, _e2694)) * 26u);
                            let _e2726 = global_2.member[((_e2722 * _e90) + _e100)];
                            let _e2731 = (_e2726.x ^ ((_e2726.x ^ _e2726.y) & 4294967295u));
                            let _e2739 = (_e2731 ^ ((_e2731 ^ (_e2726.z ^ ((_e2726.z ^ _e2726.w) & 4294967295u))) & 4294967295u));
                            let _e2744 = global_2.member[(((_e2722 + 1u) * _e90) + _e100)];
                            if (_e83 >= _e2714) {
                                phi_8782_ = select(_e2672, _e2692, (_e83 < (_e2714 + _e2719.x)));
                            } else {
                                phi_8782_ = _e2672;
                            }
                            let _e2751 = phi_8782_;
                            if _e2694 {
                                if (_e83 >= _e2739) {
                                    phi_8796_ = select(_e2751, _e2693, (_e83 < (_e2739 + _e2744.x)));
                                } else {
                                    phi_8796_ = _e2751;
                                }
                                let _e2757 = phi_8796_;
                                phi_8797_ = _e2757;
                            } else {
                                phi_8797_ = _e2751;
                            }
                            let _e2759 = phi_8797_;
                            phi_8613_ = _e2759;
                        } else {
                            phi_8613_ = u32();
                        }
                        let _e2761 = phi_8613_;
                        continue;
                        continuing {
                            phi_8609_ = _e2685;
                            phi_8612_ = _e2761;
                            break if !(_e2691);
                        }
                    }
                    let _e2764 = local_20;
                    let _e2772 = global_3.member[(((((_e108.member + _e2764) * 18u) + 15u) * _e90) + _e100)];
                    if _e2664 {
                        phi_8823_ = (_e2662 + 1u);
                    } else {
                        phi_8823_ = _e2662;
                    }
                    let _e2778 = phi_8823_;
                    phi_8826_ = type_22(0u, _e2778);
                    phi_8829_ = type_21(vec3<f32>(0f, 0f, 0f), vec3<f32>(0f, 0f, 0f), vec3<f32>(0f, 0f, 0f));
                    phi_8831_ = vec3<f32>(0f, 0f, 0f);
                    phi_8833_ = 0f;
                    loop {
                        let _e2781 = phi_8826_;
                        let _e2783 = phi_8829_;
                        let _e2785 = phi_8831_;
                        let _e2787 = phi_8833_;
                        local_22 = _e2787;
                        local_23 = _e2787;
                        local_24 = _e2787;
                        local_25 = _e2785;
                        local_26 = _e2785;
                        local_27 = _e2785;
                        local_28 = _e2783;
                        local_29 = _e2783;
                        local_30 = _e2783;
                        if (_e2781.member < _e2781.member_1) {
                            phi_8827_ = type_22((_e2781.member + 1u), _e2781.member_1);
                            phi_8856_ = type_22(1u, _e2781.member);
                        } else {
                            phi_8827_ = _e2781;
                            phi_8856_ = type_22(0u, type_22().member_1);
                        }
                        let _e2800 = phi_8827_;
                        let _e2802 = phi_8856_;
                        let _e2806 = (bitcast<i32>(_e2802.member) != 0i);
                        if _e2806 {
                            let _e2807 = (2u * _e2802.member_1);
                            let _e2808 = (_e2807 + 1u);
                            let _e2809 = (_e2808 < _e108.member_1);
                            let _e2810 = (_e108.member + _e2807);
                            let _e2811 = (_e2810 * 26u);
                            let _e2816 = global_2.member[(((_e2811 + 1u) * _e90) + _e100)];
                            let _e2825 = (_e2816.x ^ ((_e2816.x ^ _e2816.y) & 4294967295u));
                            let _e2837 = global_2.member[(((_e2811 + 22u) * _e90) + _e100)];
                            let _e2839 = bitcast<f32>(_e2837.x);
                            let _e2843 = (_e2837.x ^ ((_e2837.x ^ _e2837.y) & 4294967295u));
                            let _e2844 = bitcast<f32>(_e2843);
                            let _e2849 = bitcast<f32>((_e2837.x ^ ((_e2837.x ^ _e2837.z) & 4294967295u)));
                            let _e2857 = bitcast<f32>((_e2843 ^ ((_e2843 ^ (_e2837.z ^ ((_e2837.z ^ _e2837.w) & 4294967295u))) & 4294967295u)));
                            let _e2862 = global_2.member[(((_e2811 + 23u) * _e90) + _e100)];
                            let _e2864 = bitcast<f32>(_e2862.x);
                            let _e2869 = bitcast<f32>((_e2862.x ^ ((_e2862.x ^ _e2862.y) & 4294967295u)));
                            let _e2874 = bitcast<f32>((_e2862.x ^ ((_e2862.x ^ _e2862.z) & 4294967295u)));
                            let _e2879 = global_2.member[(((_e2811 + 24u) * _e90) + _e100)];
                            let _e2881 = bitcast<f32>(_e2879.x);
                            local_1 = array<u32, 2>((_e2816.x ^ ((_e2816.x ^ _e2816.z) & 4294967295u)), (_e2825 ^ ((_e2825 ^ (_e2816.z ^ ((_e2816.z ^ _e2816.w) & 4294967295u))) & 4294967295u)));
                            let _e2884 = (_e108.member + select(_e2807, _e2808, _e2809));
                            let _e2885 = (_e2884 * 26u);
                            let _e2890 = global_2.member[(((_e2885 + 1u) * _e90) + _e100)];
                            let _e2899 = (_e2890.x ^ ((_e2890.x ^ _e2890.y) & 4294967295u));
                            let _e2911 = global_2.member[(((_e2885 + 22u) * _e90) + _e100)];
                            let _e2913 = bitcast<f32>(_e2911.x);
                            let _e2917 = (_e2911.x ^ ((_e2911.x ^ _e2911.y) & 4294967295u));
                            let _e2918 = bitcast<f32>(_e2917);
                            let _e2923 = bitcast<f32>((_e2911.x ^ ((_e2911.x ^ _e2911.z) & 4294967295u)));
                            let _e2931 = bitcast<f32>((_e2917 ^ ((_e2917 ^ (_e2911.z ^ ((_e2911.z ^ _e2911.w) & 4294967295u))) & 4294967295u)));
                            let _e2936 = global_2.member[(((_e2885 + 23u) * _e90) + _e100)];
                            let _e2938 = bitcast<f32>(_e2936.x);
                            let _e2943 = bitcast<f32>((_e2936.x ^ ((_e2936.x ^ _e2936.y) & 4294967295u)));
                            let _e2948 = bitcast<f32>((_e2936.x ^ ((_e2936.x ^ _e2936.z) & 4294967295u)));
                            let _e2953 = global_2.member[(((_e2885 + 24u) * _e90) + _e100)];
                            let _e2955 = bitcast<f32>(_e2953.x);
                            local = array<u32, 2>((_e2890.x ^ ((_e2890.x ^ _e2890.z) & 4294967295u)), (_e2899 ^ ((_e2899 ^ (_e2890.z ^ ((_e2890.z ^ _e2890.w) & 4294967295u))) & 4294967295u)));
                            let _e2957 = (_e2810 * 18u);
                            let _e2963 = global_3.member[(((_e2957 + 15u) * _e90) + _e100)];
                            let _e2967 = (_e2884 * 18u);
                            let _e2973 = global_3.member[(((_e2967 + 15u) * _e90) + _e100)];
                            let _e2982 = global_3.member[(((_e2957 + 5u) * _e90) + _e100)];
                            let _e2992 = global_3.member[(((_e2967 + 5u) * _e90) + _e100)];
                            let _e2997 = (_e83 / 32u);
                            let _e2998 = (_e2997 < 2u);
                            if _e2998 {
                            } else {
                                phi_20743_ = true;
                                break;
                            }
                            let _e3000 = local_1[_e2997];
                            let _e3004 = (1u << bitcast<u32>(((_e83 % 32u) & 31u)));
                            if ((_e3000 & _e3004) == 0u) {
                                phi_15759_ = _e2783;
                                phi_15760_ = _e2785;
                                phi_15761_ = _e2787;
                            } else {
                                if (_e2881 == 0f) {
                                    phi_15756_ = _e2783;
                                    phi_15757_ = _e2785;
                                    phi_15758_ = _e2787;
                                } else {
                                    let _e3008 = (1f / _e2881);
                                    let _e3009 = (_e2963.x - _e2772.x);
                                    let _e3010 = (_e2963.y - _e2772.y);
                                    let _e3011 = (_e2963.z - _e2772.z);
                                    let _e3023 = (_e3009 * _e3009);
                                    let _e3024 = (_e3010 * _e3010);
                                    let _e3026 = (_e3011 * _e3011);
                                    let _e3027 = ((_e3023 + _e3024) + _e3026);
                                    if (_e2864 != 0f) {
                                        phi_15603_ = (1f / _e2864);
                                    } else {
                                        phi_15603_ = 0f;
                                    }
                                    let _e3046 = phi_15603_;
                                    if (_e2869 != 0f) {
                                        phi_15609_ = (1f / _e2869);
                                    } else {
                                        phi_15609_ = 0f;
                                    }
                                    let _e3050 = phi_15609_;
                                    if (_e2874 != 0f) {
                                        phi_15615_ = (1f / _e2874);
                                    } else {
                                        phi_15615_ = 0f;
                                    }
                                    let _e3054 = phi_15615_;
                                    let _e3061 = ((((_e2982.w * _e2839) + (_e2982.x * _e2857)) + (_e2982.y * _e2849)) - (_e2982.z * _e2844));
                                    let _e3068 = ((((_e2982.w * _e2844) - (_e2982.x * _e2849)) + (_e2982.y * _e2857)) + (_e2982.z * _e2839));
                                    let _e3075 = ((((_e2982.w * _e2849) + (_e2982.x * _e2844)) - (_e2982.y * _e2839)) + (_e2982.z * _e2857));
                                    let _e3082 = ((((_e2982.w * _e2857) - (_e2982.x * _e2839)) - (_e2982.y * _e2844)) - (_e2982.z * _e2849));
                                    let _e3083 = (_e3061 + _e3061);
                                    let _e3084 = (_e3068 + _e3068);
                                    let _e3085 = (_e3075 + _e3075);
                                    let _e3086 = (_e3061 * _e3083);
                                    let _e3087 = (_e3061 * _e3084);
                                    let _e3088 = (_e3061 * _e3085);
                                    let _e3089 = (_e3068 * _e3084);
                                    let _e3090 = (_e3068 * _e3085);
                                    let _e3091 = (_e3075 * _e3085);
                                    let _e3092 = (_e3082 * _e3083);
                                    let _e3093 = (_e3082 * _e3084);
                                    let _e3094 = (_e3082 * _e3085);
                                    let _e3096 = (1f - (_e3089 + _e3091));
                                    let _e3097 = (_e3087 + _e3094);
                                    let _e3098 = (_e3088 - _e3093);
                                    let _e3099 = (_e3087 - _e3094);
                                    let _e3101 = (1f - (_e3086 + _e3091));
                                    let _e3102 = (_e3090 + _e3092);
                                    let _e3103 = (_e3088 + _e3093);
                                    let _e3104 = (_e3090 - _e3092);
                                    let _e3106 = (1f - (_e3086 + _e3089));
                                    let _e3107 = (_e3096 * _e3046);
                                    let _e3108 = (_e3097 * _e3046);
                                    let _e3109 = (_e3098 * _e3046);
                                    let _e3110 = (_e3099 * _e3050);
                                    let _e3111 = (_e3101 * _e3050);
                                    let _e3112 = (_e3102 * _e3050);
                                    let _e3113 = (_e3103 * _e3054);
                                    let _e3114 = (_e3104 * _e3054);
                                    let _e3115 = (_e3106 * _e3054);
                                    phi_15756_ = type_21((_e2783.member + vec3<f32>(((((_e3107 * _e3096) + (_e3110 * _e3099)) + (_e3113 * _e3103)) + ((_e3027 - _e3023) * _e3008)), ((((_e3108 * _e3096) + (_e3111 * _e3099)) + (_e3114 * _e3103)) + (-((_e3010 * _e3009)) * _e3008)), ((((_e3109 * _e3096) + (_e3112 * _e3099)) + (_e3115 * _e3103)) + (-((_e3011 * _e3009)) * _e3008)))), (_e2783.member_1 + vec3<f32>(((((_e3107 * _e3097) + (_e3110 * _e3101)) + (_e3113 * _e3104)) + (-((_e3009 * _e3010)) * _e3008)), ((((_e3108 * _e3097) + (_e3111 * _e3101)) + (_e3114 * _e3104)) + ((_e3027 - _e3024) * _e3008)), ((((_e3109 * _e3097) + (_e3112 * _e3101)) + (_e3115 * _e3104)) + (-((_e3011 * _e3010)) * _e3008)))), (_e2783.member_2 + vec3<f32>(((((_e3107 * _e3098) + (_e3110 * _e3102)) + (_e3113 * _e3106)) + (-((_e3009 * _e3011)) * _e3008)), ((((_e3108 * _e3098) + (_e3111 * _e3102)) + (_e3114 * _e3106)) + (-((_e3010 * _e3011)) * _e3008)), ((((_e3109 * _e3098) + (_e3112 * _e3102)) + (_e3115 * _e3106)) + ((_e3027 - _e3026) * _e3008)))));
                                    phi_15757_ = vec3<f32>((_e2785.x + (_e3009 * _e3008)), (_e2785.y + (_e3010 * _e3008)), (_e2785.z + (_e3011 * _e3008)));
                                    phi_15758_ = (_e2787 + _e3008);
                                }
                                let _e3190 = phi_15756_;
                                let _e3192 = phi_15757_;
                                let _e3194 = phi_15758_;
                                phi_15759_ = _e3190;
                                phi_15760_ = _e3192;
                                phi_15761_ = _e3194;
                            }
                            let _e3196 = phi_15759_;
                            let _e3198 = phi_15760_;
                            let _e3200 = phi_15761_;
                            if _e2809 {
                                if _e2998 {
                                } else {
                                    phi_20743_ = true;
                                    break;
                                }
                                let _e3202 = local[_e2997];
                                if ((_e3202 & _e3004) == 0u) {
                                    phi_16001_ = _e3196;
                                    phi_16002_ = _e3198;
                                    phi_16003_ = _e3200;
                                } else {
                                    if (_e2955 == 0f) {
                                        phi_15998_ = _e3196;
                                        phi_15999_ = _e3198;
                                        phi_16000_ = _e3200;
                                    } else {
                                        let _e3206 = (1f / _e2955);
                                        let _e3207 = (_e2973.x - _e2772.x);
                                        let _e3208 = (_e2973.y - _e2772.y);
                                        let _e3209 = (_e2973.z - _e2772.z);
                                        let _e3221 = (_e3207 * _e3207);
                                        let _e3222 = (_e3208 * _e3208);
                                        let _e3224 = (_e3209 * _e3209);
                                        let _e3225 = ((_e3221 + _e3222) + _e3224);
                                        if (_e2938 != 0f) {
                                            phi_15845_ = (1f / _e2938);
                                        } else {
                                            phi_15845_ = 0f;
                                        }
                                        let _e3244 = phi_15845_;
                                        if (_e2943 != 0f) {
                                            phi_15851_ = (1f / _e2943);
                                        } else {
                                            phi_15851_ = 0f;
                                        }
                                        let _e3248 = phi_15851_;
                                        if (_e2948 != 0f) {
                                            phi_15857_ = (1f / _e2948);
                                        } else {
                                            phi_15857_ = 0f;
                                        }
                                        let _e3252 = phi_15857_;
                                        let _e3259 = ((((_e2992.w * _e2913) + (_e2992.x * _e2931)) + (_e2992.y * _e2923)) - (_e2992.z * _e2918));
                                        let _e3266 = ((((_e2992.w * _e2918) - (_e2992.x * _e2923)) + (_e2992.y * _e2931)) + (_e2992.z * _e2913));
                                        let _e3273 = ((((_e2992.w * _e2923) + (_e2992.x * _e2918)) - (_e2992.y * _e2913)) + (_e2992.z * _e2931));
                                        let _e3280 = ((((_e2992.w * _e2931) - (_e2992.x * _e2913)) - (_e2992.y * _e2918)) - (_e2992.z * _e2923));
                                        let _e3281 = (_e3259 + _e3259);
                                        let _e3282 = (_e3266 + _e3266);
                                        let _e3283 = (_e3273 + _e3273);
                                        let _e3284 = (_e3259 * _e3281);
                                        let _e3285 = (_e3259 * _e3282);
                                        let _e3286 = (_e3259 * _e3283);
                                        let _e3287 = (_e3266 * _e3282);
                                        let _e3288 = (_e3266 * _e3283);
                                        let _e3289 = (_e3273 * _e3283);
                                        let _e3290 = (_e3280 * _e3281);
                                        let _e3291 = (_e3280 * _e3282);
                                        let _e3292 = (_e3280 * _e3283);
                                        let _e3294 = (1f - (_e3287 + _e3289));
                                        let _e3295 = (_e3285 + _e3292);
                                        let _e3296 = (_e3286 - _e3291);
                                        let _e3297 = (_e3285 - _e3292);
                                        let _e3299 = (1f - (_e3284 + _e3289));
                                        let _e3300 = (_e3288 + _e3290);
                                        let _e3301 = (_e3286 + _e3291);
                                        let _e3302 = (_e3288 - _e3290);
                                        let _e3304 = (1f - (_e3284 + _e3287));
                                        let _e3305 = (_e3294 * _e3244);
                                        let _e3306 = (_e3295 * _e3244);
                                        let _e3307 = (_e3296 * _e3244);
                                        let _e3308 = (_e3297 * _e3248);
                                        let _e3309 = (_e3299 * _e3248);
                                        let _e3310 = (_e3300 * _e3248);
                                        let _e3311 = (_e3301 * _e3252);
                                        let _e3312 = (_e3302 * _e3252);
                                        let _e3313 = (_e3304 * _e3252);
                                        phi_15998_ = type_21((_e3196.member + vec3<f32>(((((_e3305 * _e3294) + (_e3308 * _e3297)) + (_e3311 * _e3301)) + ((_e3225 - _e3221) * _e3206)), ((((_e3306 * _e3294) + (_e3309 * _e3297)) + (_e3312 * _e3301)) + (-((_e3208 * _e3207)) * _e3206)), ((((_e3307 * _e3294) + (_e3310 * _e3297)) + (_e3313 * _e3301)) + (-((_e3209 * _e3207)) * _e3206)))), (_e3196.member_1 + vec3<f32>(((((_e3305 * _e3295) + (_e3308 * _e3299)) + (_e3311 * _e3302)) + (-((_e3207 * _e3208)) * _e3206)), ((((_e3306 * _e3295) + (_e3309 * _e3299)) + (_e3312 * _e3302)) + ((_e3225 - _e3222) * _e3206)), ((((_e3307 * _e3295) + (_e3310 * _e3299)) + (_e3313 * _e3302)) + (-((_e3209 * _e3208)) * _e3206)))), (_e3196.member_2 + vec3<f32>(((((_e3305 * _e3296) + (_e3308 * _e3300)) + (_e3311 * _e3304)) + (-((_e3207 * _e3209)) * _e3206)), ((((_e3306 * _e3296) + (_e3309 * _e3300)) + (_e3312 * _e3304)) + (-((_e3208 * _e3209)) * _e3206)), ((((_e3307 * _e3296) + (_e3310 * _e3300)) + (_e3313 * _e3304)) + ((_e3225 - _e3224) * _e3206)))));
                                        phi_15999_ = vec3<f32>((_e3198.x + (_e3207 * _e3206)), (_e3198.y + (_e3208 * _e3206)), (_e3198.z + (_e3209 * _e3206)));
                                        phi_16000_ = (_e3200 + _e3206);
                                    }
                                    let _e3388 = phi_15998_;
                                    let _e3390 = phi_15999_;
                                    let _e3392 = phi_16000_;
                                    phi_16001_ = _e3388;
                                    phi_16002_ = _e3390;
                                    phi_16003_ = _e3392;
                                }
                                let _e3394 = phi_16001_;
                                let _e3396 = phi_16002_;
                                let _e3398 = phi_16003_;
                                phi_16004_ = _e3394;
                                phi_16005_ = _e3396;
                                phi_16006_ = _e3398;
                            } else {
                                phi_16004_ = _e3196;
                                phi_16005_ = _e3198;
                                phi_16006_ = _e3200;
                            }
                            let _e3400 = phi_16004_;
                            let _e3402 = phi_16005_;
                            let _e3404 = phi_16006_;
                            phi_8830_ = _e3400;
                            phi_8832_ = _e3402;
                            phi_8834_ = _e3404;
                        } else {
                            phi_8830_ = type_21();
                            phi_8832_ = vec3<f32>();
                            phi_8834_ = f32();
                        }
                        let _e3406 = phi_8830_;
                        let _e3408 = phi_8832_;
                        let _e3410 = phi_8834_;
                        continue;
                        continuing {
                            phi_8826_ = _e2800;
                            phi_8829_ = _e3406;
                            phi_8831_ = _e3408;
                            phi_8833_ = _e3410;
                            phi_20743_ = _e2019;
                            break if !(_e2806);
                        }
                    }
                    let _e3413 = phi_20743_;
                    if _e3413 {
                        break;
                    }
                    let _e3415 = local_21;
                    let _e3418 = (_e116 + ((_e3415 * 6u) * _e108.member_3));
                    let _e3419 = (_e83 * 6u);
                    let _e3423 = global_9.member[(_e3418 + _e3419)];
                    let _e3428 = global_9.member[(_e3418 + (_e3419 + 1u))];
                    let _e3433 = global_9.member[(_e3418 + (_e3419 + 2u))];
                    let _e3438 = global_9.member[(_e3418 + (_e3419 + 3u))];
                    let _e3443 = global_9.member[(_e3418 + (_e3419 + 4u))];
                    let _e3448 = global_9.member[(_e3418 + (_e3419 + 5u))];
                    let _e3450 = local_22;
                    let _e3453 = local_23;
                    let _e3456 = local_24;
                    let _e3459 = local_25;
                    let _e3463 = local_26;
                    let _e3468 = local_27;
                    let _e3476 = ((_e3423 * _e3450) + ((_e3443 * _e3459.z) - (_e3463.y * _e3448)));
                    let _e3477 = ((_e3428 * _e3453) + ((_e3448 * _e3468.x) - (_e3459.z * _e3438)));
                    let _e3478 = ((_e3433 * _e3456) + ((_e3438 * _e3463.y) - (_e3468.x * _e3443)));
                    let _e3489 = local_28;
                    let _e3498 = local_29;
                    let _e3510 = local_30;
                    let _e3521 = (((_e3463.y * _e3433) - (_e3428 * _e3459.z)) + (((_e3489.member.x * _e3438) + (_e3498.member_1.x * _e3443)) + (_e3510.member_2.x * _e3448)));
                    let _e3522 = (((_e3459.z * _e3423) - (_e3433 * _e3468.x)) + (((_e3489.member.y * _e3438) + (_e3498.member_1.y * _e3443)) + (_e3510.member_2.y * _e3448)));
                    let _e3523 = (((_e3468.x * _e3428) - (_e3423 * _e3463.y)) + (((_e3489.member.z * _e3438) + (_e3498.member_1.z * _e3443)) + (_e3510.member_2.z * _e3448)));
                    let _e3524 = (_e83 + 1u);
                    let _e3525 = (_e3524 / 2u);
                    if ((_e3524 % 2u) > 0u) {
                        phi_16134_ = (_e3525 + 1u);
                    } else {
                        phi_16134_ = _e3525;
                    }
                    let _e3530 = phi_16134_;
                    phi_16137_ = type_22(0u, _e3530);
                    loop {
                        let _e3533 = phi_16137_;
                        if (_e3533.member < _e3533.member_1) {
                            phi_16138_ = type_22((_e3533.member + 1u), _e3533.member_1);
                            phi_16161_ = type_22(1u, _e3533.member);
                        } else {
                            phi_16138_ = _e3533;
                            phi_16161_ = type_22(0u, type_22().member_1);
                        }
                        let _e3546 = phi_16138_;
                        let _e3548 = phi_16161_;
                        let _e3552 = (bitcast<i32>(_e3548.member) != 0i);
                        if _e3552 {
                            let _e3553 = (2u * _e3548.member_1);
                            let _e3554 = (_e3553 + 1u);
                            let _e3555 = (_e3554 <= _e83);
                            let _e3556 = (_e3548.member_1 * 12u);
                            let _e3560 = global_9.member[(_e3418 + _e3556)];
                            let _e3565 = global_9.member[(_e3418 + (_e3556 + 1u))];
                            let _e3570 = global_9.member[(_e3418 + (_e3556 + 2u))];
                            let _e3575 = global_9.member[(_e3418 + (_e3556 + 3u))];
                            let _e3580 = global_9.member[(_e3418 + (_e3556 + 4u))];
                            let _e3585 = global_9.member[(_e3418 + (_e3556 + 5u))];
                            let _e3587 = (select(_e3553, _e3554, _e3555) * 6u);
                            let _e3591 = global_9.member[(_e3418 + _e3587)];
                            let _e3596 = global_9.member[(_e3418 + (_e3587 + 1u))];
                            let _e3601 = global_9.member[(_e3418 + (_e3587 + 2u))];
                            let _e3606 = global_9.member[(_e3418 + (_e3587 + 3u))];
                            let _e3611 = global_9.member[(_e3418 + (_e3587 + 4u))];
                            let _e3616 = global_9.member[(_e3418 + (_e3587 + 5u))];
                            let _e3627 = ((((_e3560 * _e3476) + (_e3565 * _e3477)) + (_e3570 * _e3478)) + (((_e3575 * _e3521) + (_e3580 * _e3522)) + (_e3585 * _e3523)));
                            global_5.member[(_e2586 + ((_e3553 * _e108.member_3) + _e83))] = _e3627;
                            if (_e3553 != _e83) {
                                global_5.member[(_e2586 + ((_e83 * _e108.member_3) + _e3553))] = _e3627;
                            }
                            if _e3555 {
                                let _e3649 = ((((_e3591 * _e3476) + (_e3596 * _e3477)) + (_e3601 * _e3478)) + (((_e3606 * _e3521) + (_e3611 * _e3522)) + (_e3616 * _e3523)));
                                global_5.member[(_e2586 + ((_e3554 * _e108.member_3) + _e83))] = _e3649;
                                if (_e3554 != _e83) {
                                    global_5.member[(_e2586 + ((_e83 * _e108.member_3) + _e3554))] = _e3649;
                                }
                            }
                        }
                        continue;
                        continuing {
                            phi_16137_ = _e3546;
                            break if !(_e3552);
                        }
                    }
                }
            }
            if _e2594 {
            } else {
                let _e3664 = global_7.member.member_17;
                phi_16324_ = type_22(0u, _e3664);
                loop {
                    let _e3667 = phi_16324_;
                    if (_e3667.member < _e3667.member_1) {
                        phi_16325_ = type_22((_e3667.member + 1u), _e3667.member_1);
                        phi_16348_ = type_22(1u, _e3667.member);
                    } else {
                        phi_16325_ = _e3667;
                        phi_16348_ = type_22(0u, type_22().member_1);
                    }
                    let _e3680 = phi_16325_;
                    let _e3682 = phi_16348_;
                    let _e3686 = (bitcast<i32>(_e3682.member) != 0i);
                    if _e3686 {
                        let _e3687 = (_e3682.member_1 < _e108.member_1);
                        if _e3687 {
                            let _e3694 = global_2.member[(((((_e108.member + _e3682.member_1) * 26u) + 24u) * _e90) + _e100)];
                            let _e3696 = bitcast<f32>(_e3694.x);
                            if _e2581 {
                                if (_e3696 == 0f) {
                                    let _e3699 = ((_e3682.member_1 * 3u) * _e108.member_3);
                                    if _e1303 {
                                        phi_16559_ = type_22(0u, 3u);
                                        loop {
                                            let _e3702 = phi_16559_;
                                            if (_e3702.member < _e3702.member_1) {
                                                phi_16560_ = type_22((_e3702.member + 1u), _e3702.member_1);
                                                phi_16583_ = type_22(1u, _e3702.member);
                                            } else {
                                                phi_16560_ = _e3702;
                                                phi_16583_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e3715 = phi_16560_;
                                            let _e3717 = phi_16583_;
                                            let _e3721 = (bitcast<i32>(_e3717.member) != 0i);
                                            if _e3721 {
                                                global_10.member[((_e122 + _e3699) + ((_e83 * 3u) + _e3717.member_1))] = 0f;
                                            }
                                            continue;
                                            continuing {
                                                phi_16559_ = _e3715;
                                                break if !(_e3721);
                                            }
                                        }
                                    }
                                    if _e1303 {
                                        phi_16606_ = type_22(0u, 3u);
                                        loop {
                                            let _e3730 = phi_16606_;
                                            if (_e3730.member < _e3730.member_1) {
                                                phi_16607_ = type_22((_e3730.member + 1u), _e3730.member_1);
                                                phi_16630_ = type_22(1u, _e3730.member);
                                            } else {
                                                phi_16607_ = _e3730;
                                                phi_16630_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e3743 = phi_16607_;
                                            let _e3745 = phi_16630_;
                                            let _e3749 = (bitcast<i32>(_e3745.member) != 0i);
                                            if _e3749 {
                                                global_10.member[((_e128 + _e3699) + ((_e83 * 3u) + _e3745.member_1))] = 0f;
                                            }
                                            continue;
                                            continuing {
                                                phi_16606_ = _e3743;
                                                break if !(_e3749);
                                            }
                                        }
                                    }
                                }
                            }
                            phi_16644_ = _e3696;
                        } else {
                            phi_16644_ = 0f;
                        }
                        let _e3757 = phi_16644_;
                        if _e1302 {
                            workgroupBarrier();
                        }
                        if _e3687 {
                            phi_16654_ = (_e3757 != 0f);
                        } else {
                            phi_16654_ = false;
                        }
                        let _e3760 = phi_16654_;
                        let _e3762 = ((_e3682.member_1 * 3u) * _e108.member_3);
                        let _e3763 = (_e122 + _e3762);
                        let _e3764 = (_e128 + _e3762);
                        let _e3767 = (_e116 + ((_e3682.member_1 * 6u) * _e108.member_3));
                        let _e3768 = (_e3767 + 3u);
                        if _e3760 {
                            let _e3769 = (_e108.member + _e3682.member_1);
                            let _e3770 = (_e3769 * 26u);
                            let _e3775 = global_2.member[(((_e3770 + 22u) * _e90) + _e100)];
                            let _e3777 = bitcast<f32>(_e3775.x);
                            let _e3781 = (_e3775.x ^ ((_e3775.x ^ _e3775.y) & 4294967295u));
                            let _e3782 = bitcast<f32>(_e3781);
                            let _e3787 = bitcast<f32>((_e3775.x ^ ((_e3775.x ^ _e3775.z) & 4294967295u)));
                            let _e3795 = bitcast<f32>((_e3781 ^ ((_e3781 ^ (_e3775.z ^ ((_e3775.z ^ _e3775.w) & 4294967295u))) & 4294967295u)));
                            let _e3800 = global_2.member[(((_e3770 + 23u) * _e90) + _e100)];
                            let _e3802 = bitcast<f32>(_e3800.x);
                            let _e3807 = bitcast<f32>((_e3800.x ^ ((_e3800.x ^ _e3800.y) & 4294967295u)));
                            let _e3812 = bitcast<f32>((_e3800.x ^ ((_e3800.x ^ _e3800.z) & 4294967295u)));
                            let _e3813 = (1f / _e3757);
                            let _e3814 = (_e3769 * 18u);
                            let _e3820 = global_3.member[(((_e3814 + 5u) * _e90) + _e100)];
                            if (_e3802 != 0f) {
                                phi_17002_ = (1f / _e3802);
                            } else {
                                phi_17002_ = 0f;
                            }
                            let _e3828 = phi_17002_;
                            if (_e3807 != 0f) {
                                phi_17008_ = (1f / _e3807);
                            } else {
                                phi_17008_ = 0f;
                            }
                            let _e3832 = phi_17008_;
                            if (_e3812 != 0f) {
                                phi_17014_ = (1f / _e3812);
                            } else {
                                phi_17014_ = 0f;
                            }
                            let _e3836 = phi_17014_;
                            let _e3843 = ((((_e3820.w * _e3777) + (_e3820.x * _e3795)) + (_e3820.y * _e3787)) - (_e3820.z * _e3782));
                            let _e3850 = ((((_e3820.w * _e3782) - (_e3820.x * _e3787)) + (_e3820.y * _e3795)) + (_e3820.z * _e3777));
                            let _e3857 = ((((_e3820.w * _e3787) + (_e3820.x * _e3782)) - (_e3820.y * _e3777)) + (_e3820.z * _e3795));
                            let _e3864 = ((((_e3820.w * _e3795) - (_e3820.x * _e3777)) - (_e3820.y * _e3782)) - (_e3820.z * _e3787));
                            let _e3865 = (_e3843 + _e3843);
                            let _e3866 = (_e3850 + _e3850);
                            let _e3867 = (_e3857 + _e3857);
                            let _e3868 = (_e3843 * _e3865);
                            let _e3869 = (_e3843 * _e3866);
                            let _e3870 = (_e3843 * _e3867);
                            let _e3871 = (_e3850 * _e3866);
                            let _e3872 = (_e3850 * _e3867);
                            let _e3873 = (_e3857 * _e3867);
                            let _e3874 = (_e3864 * _e3865);
                            let _e3875 = (_e3864 * _e3866);
                            let _e3876 = (_e3864 * _e3867);
                            let _e3878 = (1f - (_e3871 + _e3873));
                            let _e3879 = (_e3869 + _e3876);
                            let _e3880 = (_e3870 - _e3875);
                            let _e3881 = (_e3869 - _e3876);
                            let _e3883 = (1f - (_e3868 + _e3873));
                            let _e3884 = (_e3872 + _e3874);
                            let _e3885 = (_e3870 + _e3875);
                            let _e3886 = (_e3872 - _e3874);
                            let _e3888 = (1f - (_e3868 + _e3871));
                            let _e3889 = (_e3878 * _e3828);
                            let _e3890 = (_e3879 * _e3828);
                            let _e3891 = (_e3880 * _e3828);
                            let _e3892 = (_e3881 * _e3832);
                            let _e3893 = (_e3883 * _e3832);
                            let _e3894 = (_e3884 * _e3832);
                            let _e3895 = (_e3885 * _e3836);
                            let _e3896 = (_e3886 * _e3836);
                            let _e3897 = (_e3888 * _e3836);
                            let _e3910 = (((_e3889 * _e3878) + (_e3892 * _e3881)) + (_e3895 * _e3885));
                            let _e3911 = (((_e3890 * _e3878) + (_e3893 * _e3881)) + (_e3896 * _e3885));
                            let _e3912 = (((_e3891 * _e3878) + (_e3894 * _e3881)) + (_e3897 * _e3885));
                            let _e3926 = (((_e3889 * _e3879) + (_e3892 * _e3883)) + (_e3895 * _e3886));
                            let _e3927 = (((_e3890 * _e3879) + (_e3893 * _e3883)) + (_e3896 * _e3886));
                            let _e3928 = (((_e3891 * _e3879) + (_e3894 * _e3883)) + (_e3897 * _e3886));
                            let _e3942 = (((_e3889 * _e3880) + (_e3892 * _e3884)) + (_e3895 * _e3888));
                            let _e3943 = (((_e3890 * _e3880) + (_e3893 * _e3884)) + (_e3896 * _e3888));
                            let _e3944 = (((_e3891 * _e3880) + (_e3894 * _e3884)) + (_e3897 * _e3888));
                            if _e2581 {
                                phi_17128_ = _e2587;
                            } else {
                                phi_17128_ = _e2593;
                            }
                            let _e3948 = phi_17128_;
                            if (_e83 < _e3948.member_1) {
                                let _e3951 = (_e83 * 6u);
                                let _e3955 = global_9.member[(_e3767 + _e3951)];
                                let _e3960 = global_9.member[(_e3767 + (_e3951 + 1u))];
                                let _e3965 = global_9.member[(_e3767 + (_e3951 + 2u))];
                                let _e3970 = global_9.member[(_e3767 + (_e3951 + 3u))];
                                let _e3975 = global_9.member[(_e3767 + (_e3951 + 4u))];
                                let _e3980 = global_9.member[(_e3767 + (_e3951 + 5u))];
                                phi_17196_ = type_22(0u, _e3948.member_1);
                                loop {
                                    let _e4001 = phi_17196_;
                                    if (_e4001.member < _e4001.member_1) {
                                        phi_17197_ = type_22((_e4001.member + 1u), _e4001.member_1);
                                        phi_17220_ = type_22(1u, _e4001.member);
                                    } else {
                                        phi_17197_ = _e4001;
                                        phi_17220_ = type_22(0u, type_22().member_1);
                                    }
                                    let _e4014 = phi_17197_;
                                    let _e4016 = phi_17220_;
                                    let _e4020 = (bitcast<i32>(_e4016.member) != 0i);
                                    if _e4020 {
                                        let _e4021 = (_e4016.member_1 * 6u);
                                        let _e4025 = global_9.member[(_e3767 + _e4021)];
                                        let _e4030 = global_9.member[(_e3767 + (_e4021 + 1u))];
                                        let _e4035 = global_9.member[(_e3767 + (_e4021 + 2u))];
                                        let _e4040 = global_9.member[(_e3767 + (_e4021 + 3u))];
                                        let _e4045 = global_9.member[(_e3767 + (_e4021 + 4u))];
                                        let _e4050 = global_9.member[(_e3767 + (_e4021 + 5u))];
                                        let _e4073 = global_5.member[(((_e3948.member + ((_e83 * _e3948.member_3) + _e4016.member_1)) * _e3948.member_4) + _e3948.member_5)];
                                        global_5.member[(((_e3948.member + ((_e83 * _e3948.member_3) + _e4016.member_1)) * _e3948.member_4) + _e3948.member_5)] = (_e4073 + ((((((_e4025 * (_e3955 * _e3813)) + (_e4030 * (_e3960 * _e3813))) + (_e4035 * (_e3965 * _e3813))) + (_e4040 * (((_e3910 * _e3970) + (_e3926 * _e3975)) + (_e3942 * _e3980)))) + (_e4045 * (((_e3911 * _e3970) + (_e3927 * _e3975)) + (_e3943 * _e3980)))) + (_e4050 * (((_e3912 * _e3970) + (_e3928 * _e3975)) + (_e3944 * _e3980)))));
                                    }
                                    continue;
                                    continuing {
                                        phi_17196_ = _e4014;
                                        break if !(_e4020);
                                    }
                                }
                            }
                            if _e2581 {
                                if (_e3682.member_1 == 0u) {
                                } else {
                                    let _e4080 = global_2.member[((_e3770 * _e90) + _e100)];
                                    let _e4085 = (_e4080.x ^ ((_e4080.x ^ _e4080.y) & 4294967295u));
                                    let _e4089 = ((_e116 + ((_e4085 * 6u) * _e108.member_3)) + 3u);
                                    let _e4091 = ((_e4085 * 3u) * _e108.member_3);
                                    let _e4093 = (_e128 + _e4091);
                                    let _e4101 = global_3.member[(((((_e108.member + _e4085) * 18u) + 12u) * _e90) + _e100)];
                                    let _e4110 = global_3.member[(((_e3814 + 7u) * _e90) + _e100)];
                                    let _e4119 = global_3.member[(((_e3814 + 9u) * _e90) + _e100)];
                                    let _e4128 = global_3.member[(((_e3814 + 10u) * _e90) + _e100)];
                                    if _e1303 {
                                        phi_17397_ = type_22(0u, 3u);
                                        loop {
                                            let _e4133 = phi_17397_;
                                            if (_e4133.member < _e4133.member_1) {
                                                phi_17398_ = type_22((_e4133.member + 1u), _e4133.member_1);
                                                phi_17421_ = type_22(1u, _e4133.member);
                                            } else {
                                                phi_17398_ = _e4133;
                                                phi_17421_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e4146 = phi_17398_;
                                            let _e4148 = phi_17421_;
                                            let _e4152 = (bitcast<i32>(_e4148.member) != 0i);
                                            if _e4152 {
                                                let _e4154 = ((_e83 * 3u) + _e4148.member_1);
                                                let _e4158 = global_10.member[((_e122 + _e4091) + _e4154)];
                                                global_10.member[(_e3763 + _e4154)] = _e4158;
                                            }
                                            continue;
                                            continuing {
                                                phi_17397_ = _e4146;
                                                break if !(_e4152);
                                            }
                                        }
                                    }
                                    if _e1303 {
                                        phi_17448_ = type_22(0u, 3u);
                                        loop {
                                            let _e4164 = phi_17448_;
                                            if (_e4164.member < _e4164.member_1) {
                                                phi_17449_ = type_22((_e4164.member + 1u), _e4164.member_1);
                                                phi_17472_ = type_22(1u, _e4164.member);
                                            } else {
                                                phi_17449_ = _e4164;
                                                phi_17472_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e4177 = phi_17449_;
                                            let _e4179 = phi_17472_;
                                            let _e4183 = (bitcast<i32>(_e4179.member) != 0i);
                                            if _e4183 {
                                                let _e4185 = ((_e83 * 3u) + _e4179.member_1);
                                                let _e4189 = global_10.member[(_e4093 + _e4185)];
                                                global_10.member[(_e3764 + _e4185)] = _e4189;
                                            }
                                            continue;
                                            continuing {
                                                phi_17448_ = _e4177;
                                                break if !(_e4183);
                                            }
                                        }
                                    }
                                    let _e4194 = -(_e4110.z);
                                    let _e4195 = -(_e4110.x);
                                    let _e4196 = -(_e4110.y);
                                    if _e1303 {
                                        let _e4197 = (_e83 * 3u);
                                        let _e4201 = global_10.member[(_e4093 + _e4197)];
                                        let _e4202 = (_e4197 + 1u);
                                        let _e4206 = global_10.member[(_e4093 + _e4202)];
                                        let _e4207 = (_e4197 + 2u);
                                        let _e4211 = global_10.member[(_e4093 + _e4207)];
                                        let _e4226 = global_10.member[(_e3763 + _e4197)];
                                        global_10.member[(_e3763 + _e4197)] = (_e4226 + ((_e4110.z * _e4206) + (_e4196 * _e4211)));
                                        let _e4230 = global_10.member[(_e3763 + _e4202)];
                                        global_10.member[(_e3763 + _e4202)] = (_e4230 + ((_e4194 * _e4201) + (_e4110.x * _e4211)));
                                        let _e4234 = global_10.member[(_e3763 + _e4207)];
                                        global_10.member[(_e3763 + _e4207)] = (_e4234 + ((_e4110.y * _e4201) + (_e4195 * _e4206)));
                                    }
                                    let _e4241 = global_3.member[(((_e3814 + 12u) * _e90) + _e100)];
                                    let _e4257 = (((_e4241.y * _e4110.z) - (_e4110.y * _e4241.z)) + (_e4119.x * 2f));
                                    let _e4258 = (((_e4241.z * _e4110.x) - (_e4110.z * _e4241.x)) + (_e4119.y * 2f));
                                    let _e4259 = (((_e4241.x * _e4110.y) - (_e4110.x * _e4241.y)) + (_e4119.z * 2f));
                                    if _e1303 {
                                        let _e4263 = (_e83 * 6u);
                                        let _e4267 = global_9.member[(_e4089 + _e4263)];
                                        let _e4272 = global_9.member[(_e4089 + (_e4263 + 1u))];
                                        let _e4277 = global_9.member[(_e4089 + (_e4263 + 2u))];
                                        let _e4287 = (_e83 * 3u);
                                        let _e4295 = global_10.member[(_e3763 + _e4287)];
                                        global_10.member[(_e3763 + _e4287)] = (_e4295 + ((_e4259 * _e4272) + (-(_e4258) * _e4277)));
                                        let _e4299 = global_10.member[(_e3763 + (_e4287 + 1u))];
                                        global_10.member[(_e3763 + (_e4287 + 1u))] = (_e4299 + ((-(_e4259) * _e4267) + (_e4257 * _e4277)));
                                        let _e4303 = global_10.member[(_e3763 + (_e4287 + 2u))];
                                        global_10.member[(_e3763 + (_e4287 + 2u))] = (_e4303 + ((_e4258 * _e4267) + (-(_e4257) * _e4272)));
                                    }
                                    if _e1303 {
                                        let _e4308 = (_e83 * 6u);
                                        let _e4312 = global_9.member[(_e4089 + _e4308)];
                                        let _e4317 = global_9.member[(_e4089 + (_e4308 + 1u))];
                                        let _e4322 = global_9.member[(_e4089 + (_e4308 + 2u))];
                                        let _e4332 = (_e83 * 3u);
                                        let _e4340 = global_10.member[(_e3763 + _e4332)];
                                        global_10.member[(_e3763 + _e4332)] = (_e4340 + ((_e4119.z * _e4317) + (-(_e4119.y) * _e4322)));
                                        let _e4344 = global_10.member[(_e3763 + (_e4332 + 1u))];
                                        global_10.member[(_e3763 + (_e4332 + 1u))] = (_e4344 + ((-(_e4119.z) * _e4312) + (_e4119.x * _e4322)));
                                        let _e4348 = global_10.member[(_e3763 + (_e4332 + 2u))];
                                        global_10.member[(_e3763 + (_e4332 + 2u))] = (_e4348 + ((_e4119.y * _e4312) + (-(_e4119.x) * _e4317)));
                                    }
                                    let _e4350 = -(_e4101.y);
                                    let _e4351 = -(_e4101.z);
                                    let _e4352 = -(_e4101.x);
                                    if _e1303 {
                                        let _e4368 = (_e83 * 6u);
                                        let _e4372 = global_9.member[(_e4089 + _e4368)];
                                        let _e4377 = global_9.member[(_e4089 + (_e4368 + 1u))];
                                        let _e4382 = global_9.member[(_e4089 + (_e4368 + 2u))];
                                        let _e4398 = (_e83 * 3u);
                                        let _e4406 = global_10.member[(_e3763 + _e4398)];
                                        global_10.member[(_e3763 + _e4398)] = (_e4406 + (((((_e4351 * _e4194) + (_e4101.y * _e4110.y)) * _e4372) + ((_e4101.y * _e4195) * _e4377)) + ((_e4351 * _e4110.x) * _e4382)));
                                        let _e4410 = global_10.member[(_e3763 + (_e4398 + 1u))];
                                        global_10.member[(_e3763 + (_e4398 + 1u))] = (_e4410 + ((((_e4352 * _e4110.y) * _e4372) + (((_e4101.z * _e4110.z) + (_e4352 * _e4195)) * _e4377)) + ((_e4101.z * _e4196) * _e4382)));
                                        let _e4414 = global_10.member[(_e3763 + (_e4398 + 2u))];
                                        global_10.member[(_e3763 + (_e4398 + 2u))] = (_e4414 + ((((_e4101.x * _e4194) * _e4372) + ((_e4350 * _e4110.z) * _e4377)) + (((_e4350 * _e4196) + (_e4101.x * _e4110.x)) * _e4382)));
                                    }
                                    if _e1303 {
                                        let _e4419 = (_e83 * 6u);
                                        let _e4423 = global_9.member[(_e4089 + _e4419)];
                                        let _e4428 = global_9.member[(_e4089 + (_e4419 + 1u))];
                                        let _e4433 = global_9.member[(_e4089 + (_e4419 + 2u))];
                                        let _e4443 = (_e83 * 3u);
                                        let _e4451 = global_10.member[(_e3764 + _e4443)];
                                        global_10.member[(_e3764 + _e4443)] = (_e4451 + (-1f * ((-(_e4128.z) * _e4428) + (_e4128.y * _e4433))));
                                        let _e4456 = global_10.member[(_e3764 + (_e4443 + 1u))];
                                        global_10.member[(_e3764 + (_e4443 + 1u))] = (_e4456 + (-1f * ((_e4128.z * _e4423) + (-(_e4128.x) * _e4433))));
                                        let _e4461 = global_10.member[(_e3764 + (_e4443 + 2u))];
                                        global_10.member[(_e3764 + (_e4443 + 2u))] = (_e4461 + (-1f * ((-(_e4128.y) * _e4423) + (_e4128.x * _e4428))));
                                    }
                                }
                            }
                            phi_17965_ = type_21(vec3<f32>(_e3910, _e3911, _e3912), vec3<f32>(_e3926, _e3927, _e3928), vec3<f32>(_e3942, _e3943, _e3944));
                            phi_17966_ = _e3813;
                        } else {
                            phi_17965_ = type_21(vec3<f32>(1f, 0f, 0f), vec3<f32>(0f, 1f, 0f), vec3<f32>(0f, 0f, 1f));
                            phi_17966_ = 0f;
                        }
                        let _e4465 = phi_17965_;
                        let _e4467 = phi_17966_;
                        if _e1302 {
                            workgroupBarrier();
                        }
                        if _e3760 {
                            if _e2581 {
                                if (_e3682.member_1 == 0u) {
                                    if _e1303 {
                                        phi_17987_ = type_22(0u, 3u);
                                        loop {
                                            let _e4872 = phi_17987_;
                                            if (_e4872.member < _e4872.member_1) {
                                                phi_17988_ = type_22((_e4872.member + 1u), _e4872.member_1);
                                                phi_18011_ = type_22(1u, _e4872.member);
                                            } else {
                                                phi_17988_ = _e4872;
                                                phi_18011_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e4885 = phi_17988_;
                                            let _e4887 = phi_18011_;
                                            let _e4891 = (bitcast<i32>(_e4887.member) != 0i);
                                            if _e4891 {
                                                global_10.member[(_e3763 + ((_e83 * 3u) + _e4887.member_1))] = 0f;
                                            }
                                            continue;
                                            continuing {
                                                phi_17987_ = _e4885;
                                                break if !(_e4891);
                                            }
                                        }
                                    }
                                    if _e1303 {
                                        phi_18031_ = type_22(0u, 3u);
                                        loop {
                                            let _e4899 = phi_18031_;
                                            if (_e4899.member < _e4899.member_1) {
                                                phi_18032_ = type_22((_e4899.member + 1u), _e4899.member_1);
                                                phi_18055_ = type_22(1u, _e4899.member);
                                            } else {
                                                phi_18032_ = _e4899;
                                                phi_18055_ = type_22(0u, type_22().member_1);
                                            }
                                            let _e4912 = phi_18032_;
                                            let _e4914 = phi_18055_;
                                            let _e4918 = (bitcast<i32>(_e4914.member) != 0i);
                                            if _e4918 {
                                                global_10.member[(_e3764 + ((_e83 * 3u) + _e4914.member_1))] = 0f;
                                            }
                                            continue;
                                            continuing {
                                                phi_18031_ = _e4912;
                                                break if !(_e4918);
                                            }
                                        }
                                    }
                                } else {
                                    let _e4470 = ((_e108.member + _e3682.member_1) * 26u);
                                    let _e4474 = global_2.member[((_e4470 * _e90) + _e100)];
                                    let _e4479 = (_e4474.x ^ ((_e4474.x ^ _e4474.y) & 4294967295u));
                                    let _e4492 = global_2.member[(((_e4470 + 1u) * _e90) + _e100)];
                                    let _e4502 = global_2.member[(((_e4470 + 2u) * _e90) + _e100)];
                                    let _e4504 = bitcast<f32>(_e4502.x);
                                    let _e4508 = (_e4502.x ^ ((_e4502.x ^ _e4502.y) & 4294967295u));
                                    let _e4509 = bitcast<f32>(_e4508);
                                    let _e4514 = bitcast<f32>((_e4502.x ^ ((_e4502.x ^ _e4502.z) & 4294967295u)));
                                    let _e4522 = bitcast<f32>((_e4508 ^ ((_e4508 ^ (_e4502.z ^ ((_e4502.z ^ _e4502.w) & 4294967295u))) & 4294967295u)));
                                    let _e4527 = global_2.member[(((_e4470 + 6u) * _e90) + _e100)];
                                    if ((_e4492.x ^ ((_e4492.x ^ _e4492.y) & 4294967295u)) == 0u) {
                                        let _e4531 = ((_e108.member + _e4479) * 18u);
                                        let _e4537 = global_3.member[(((_e4531 + 5u) * _e90) + _e100)];
                                        let _e4548 = ((((_e4537.w * _e4504) + (_e4537.x * _e4522)) + (_e4537.y * _e4514)) - (_e4537.z * _e4509));
                                        let _e4555 = ((((_e4537.w * _e4509) - (_e4537.x * _e4514)) + (_e4537.y * _e4522)) + (_e4537.z * _e4504));
                                        let _e4562 = ((((_e4537.w * _e4514) + (_e4537.x * _e4509)) - (_e4537.y * _e4504)) + (_e4537.z * _e4522));
                                        let _e4569 = ((((_e4537.w * _e4522) - (_e4537.x * _e4504)) - (_e4537.y * _e4509)) - (_e4537.z * _e4514));
                                        let _e4570 = ((_e4479 ^ ((_e4479 ^ (_e4474.z ^ ((_e4474.z ^ _e4474.w) & 4294967295u))) & 4294967295u)) * 3u);
                                        let _e4571 = (_e3763 + _e4570);
                                        let _e4572 = (_e3764 + _e4570);
                                        let _e4578 = global_3.member[(((_e4531 + 12u) * _e90) + _e100)];
                                        let _e4582 = -(_e4578.y);
                                        let _e4583 = -(_e4578.z);
                                        let _e4584 = -(_e4578.x);
                                        if (_e83 < _e4492.x) {
                                            phi_19215_ = type_22(0u, 3u);
                                            phi_19218_ = vec3<f32>(0f, 0f, 0f);
                                            phi_19220_ = 0u;
                                            loop {
                                                let _e4587 = phi_19215_;
                                                let _e4589 = phi_19218_;
                                                let _e4591 = phi_19220_;
                                                local_31 = _e4591;
                                                local_32 = _e4591;
                                                local_33 = _e4589;
                                                local_34 = _e4589;
                                                local_35 = _e4589;
                                                if (_e4587.member < _e4587.member_1) {
                                                    phi_19216_ = type_22((_e4587.member + 1u), _e4587.member_1);
                                                    phi_19243_ = type_22(1u, _e4587.member);
                                                } else {
                                                    phi_19216_ = _e4587;
                                                    phi_19243_ = type_22(0u, type_22().member_1);
                                                }
                                                let _e4604 = phi_19216_;
                                                let _e4606 = phi_19243_;
                                                let _e4610 = (bitcast<i32>(_e4606.member) != 0i);
                                                if _e4610 {
                                                    if ((_e4527.x & (1u << bitcast<u32>((_e4606.member_1 & 31u)))) == 0u) {
                                                        if (_e4591 == _e83) {
                                                            switch bitcast<i32>(_e4606.member_1) {
                                                                case 0: {
                                                                    phi_19270_ = vec3<f32>(1f, 0f, 0f);
                                                                    break;
                                                                }
                                                                case 1: {
                                                                    phi_19270_ = vec3<f32>(0f, 1f, 0f);
                                                                    break;
                                                                }
                                                                case 2: {
                                                                    phi_19270_ = vec3<f32>(0f, 0f, 1f);
                                                                    break;
                                                                }
                                                                default: {
                                                                    phi_19270_ = vec3<f32>(0f, 0f, 0f);
                                                                    break;
                                                                }
                                                            }
                                                            let _e4619 = phi_19270_;
                                                            let _e4626 = ((_e4569 * _e4569) - (((_e4548 * _e4548) + (_e4555 * _e4555)) + (_e4562 * _e4562)));
                                                            let _e4638 = ((((_e4619.x * _e4548) + (_e4619.y * _e4555)) + (_e4619.z * _e4562)) * 2f);
                                                            let _e4654 = (_e4569 * 2f);
                                                            phi_19322_ = vec3<f32>((((_e4619.x * _e4626) + (_e4548 * _e4638)) + (((_e4555 * _e4619.z) - (_e4619.y * _e4562)) * _e4654)), (((_e4619.y * _e4626) + (_e4555 * _e4638)) + (((_e4562 * _e4619.x) - (_e4619.z * _e4548)) * _e4654)), (((_e4619.z * _e4626) + (_e4562 * _e4638)) + (((_e4548 * _e4619.y) - (_e4619.x * _e4555)) * _e4654)));
                                                        } else {
                                                            phi_19322_ = _e4589;
                                                        }
                                                        let _e4663 = phi_19322_;
                                                        phi_19324_ = _e4663;
                                                        phi_19325_ = (_e4591 + 1u);
                                                    } else {
                                                        phi_19324_ = _e4589;
                                                        phi_19325_ = _e4591;
                                                    }
                                                    let _e4666 = phi_19324_;
                                                    let _e4668 = phi_19325_;
                                                    phi_19219_ = _e4666;
                                                    phi_19221_ = _e4668;
                                                } else {
                                                    phi_19219_ = vec3<f32>();
                                                    phi_19221_ = u32();
                                                }
                                                let _e4670 = phi_19219_;
                                                let _e4672 = phi_19221_;
                                                continue;
                                                continuing {
                                                    phi_19215_ = _e4604;
                                                    phi_19218_ = _e4670;
                                                    phi_19220_ = _e4672;
                                                    break if !(_e4610);
                                                }
                                            }
                                            let _e4676 = ((_e4527.x >> bitcast<u32>(3u)) & 7u);
                                            let _e4678 = (3u - countOneBits(_e4676));
                                            if (_e4678 == 1u) {
                                                let _e4749 = local_32;
                                                if (_e4749 == _e83) {
                                                    let _e4752 = (~(_e4676) & 7u);
                                                    switch bitcast<i32>(select(firstTrailingBit(_e4752), 32u, (_e4752 == 0u))) {
                                                        case 0: {
                                                            phi_19351_ = vec3<f32>(1f, 0f, 0f);
                                                            break;
                                                        }
                                                        case 1: {
                                                            phi_19351_ = vec3<f32>(0f, 1f, 0f);
                                                            break;
                                                        }
                                                        case 2: {
                                                            phi_19351_ = vec3<f32>(0f, 0f, 1f);
                                                            break;
                                                        }
                                                        default: {
                                                            phi_19351_ = vec3<f32>(0f, 0f, 0f);
                                                            break;
                                                        }
                                                    }
                                                    let _e4758 = phi_19351_;
                                                    let _e4765 = ((_e4569 * _e4569) - (((_e4548 * _e4548) + (_e4555 * _e4555)) + (_e4562 * _e4562)));
                                                    let _e4777 = ((((_e4758.x * _e4548) + (_e4758.y * _e4555)) + (_e4758.z * _e4562)) * 2f);
                                                    let _e4793 = (_e4569 * 2f);
                                                    phi_19403_ = vec3<f32>((((_e4758.x * _e4765) + (_e4548 * _e4777)) + (((_e4555 * _e4758.z) - (_e4758.y * _e4562)) * _e4793)), (((_e4758.y * _e4765) + (_e4555 * _e4777)) + (((_e4562 * _e4758.x) - (_e4758.z * _e4548)) * _e4793)), (((_e4758.z * _e4765) + (_e4562 * _e4777)) + (((_e4548 * _e4758.y) - (_e4758.x * _e4555)) * _e4793)));
                                                } else {
                                                    phi_19403_ = vec3<f32>(0f, 0f, 0f);
                                                }
                                                let _e4802 = phi_19403_;
                                                phi_19488_ = _e4802;
                                            } else {
                                                if (_e4678 == 3u) {
                                                    let _e4681 = (_e4548 + _e4548);
                                                    let _e4682 = (_e4555 + _e4555);
                                                    let _e4683 = (_e4562 + _e4562);
                                                    let _e4684 = (_e4548 * _e4681);
                                                    let _e4685 = (_e4548 * _e4682);
                                                    let _e4686 = (_e4548 * _e4683);
                                                    let _e4687 = (_e4555 * _e4682);
                                                    let _e4688 = (_e4555 * _e4683);
                                                    let _e4689 = (_e4562 * _e4683);
                                                    let _e4690 = (_e4569 * _e4681);
                                                    let _e4691 = (_e4569 * _e4682);
                                                    let _e4692 = (_e4569 * _e4683);
                                                    phi_19437_ = type_22(0u, 3u);
                                                    phi_19440_ = vec3<f32>(0f, 0f, 0f);
                                                    loop {
                                                        let _e4709 = phi_19437_;
                                                        let _e4711 = phi_19440_;
                                                        local_38 = _e4711;
                                                        if (_e4709.member < _e4709.member_1) {
                                                            phi_19438_ = type_22((_e4709.member + 1u), _e4709.member_1);
                                                            phi_19463_ = type_22(1u, _e4709.member);
                                                        } else {
                                                            phi_19438_ = _e4709;
                                                            phi_19463_ = type_22(0u, type_22().member_1);
                                                        }
                                                        let _e4724 = phi_19438_;
                                                        let _e4726 = phi_19463_;
                                                        let _e4730 = (bitcast<i32>(_e4726.member) != 0i);
                                                        if _e4730 {
                                                            let _e4732 = local_31;
                                                            if ((_e4732 + _e4726.member_1) == _e83) {
                                                                if (_e4726.member_1 == 0u) {
                                                                    phi_19485_ = vec3<f32>((1f - (_e4687 + _e4689)), (_e4685 + _e4692), (_e4686 - _e4691));
                                                                } else {
                                                                    phi_19485_ = select(vec3<f32>((_e4686 + _e4691), (_e4688 - _e4690), (1f - (_e4684 + _e4687))), vec3<f32>((_e4685 - _e4692), (1f - (_e4684 + _e4689)), (_e4688 + _e4690)), vec3((_e4726.member_1 == 1u)));
                                                                }
                                                                let _e4740 = phi_19485_;
                                                                phi_19486_ = _e4740;
                                                            } else {
                                                                phi_19486_ = _e4711;
                                                            }
                                                            let _e4742 = phi_19486_;
                                                            phi_19441_ = _e4742;
                                                        } else {
                                                            phi_19441_ = vec3<f32>();
                                                        }
                                                        let _e4744 = phi_19441_;
                                                        continue;
                                                        continuing {
                                                            phi_19437_ = _e4724;
                                                            phi_19440_ = _e4744;
                                                            break if !(_e4730);
                                                        }
                                                    }
                                                    let _e5795 = local_38;
                                                    phi_19487_ = _e5795;
                                                } else {
                                                    phi_19487_ = vec3<f32>(0f, 0f, 0f);
                                                }
                                                let _e4747 = phi_19487_;
                                                phi_19488_ = _e4747;
                                            }
                                            let _e4804 = phi_19488_;
                                            let _e4806 = local_33;
                                            let _e4811 = local_34;
                                            let _e4817 = local_35;
                                            let _e4835 = (_e83 * 3u);
                                            let _e4837 = (_e4835 + 1u);
                                            let _e4839 = (_e4835 + 2u);
                                            let _e4843 = global_10.member[(_e4571 + _e4835)];
                                            global_10.member[(_e4571 + _e4835)] = (_e4843 + (2f * ((_e4583 * _e4811.y) + (_e4578.y * _e4817.z))));
                                            let _e4848 = global_10.member[(_e4571 + _e4837)];
                                            global_10.member[(_e4571 + _e4837)] = (_e4848 + (2f * ((_e4578.z * _e4806.x) + (_e4584 * _e4817.z))));
                                            let _e4853 = global_10.member[(_e4571 + _e4839)];
                                            global_10.member[(_e4571 + _e4839)] = (_e4853 + (2f * ((_e4582 * _e4806.x) + (_e4578.x * _e4811.y))));
                                            let _e4861 = global_10.member[(_e4572 + _e4835)];
                                            global_10.member[(_e4572 + _e4835)] = (_e4861 + ((_e4583 * _e4804.y) + (_e4578.y * _e4804.z)));
                                            let _e4865 = global_10.member[(_e4572 + _e4837)];
                                            global_10.member[(_e4572 + _e4837)] = (_e4865 + ((_e4578.z * _e4804.x) + (_e4584 * _e4804.z)));
                                            let _e4869 = global_10.member[(_e4572 + _e4839)];
                                            global_10.member[(_e4572 + _e4839)] = (_e4869 + ((_e4582 * _e4804.x) + (_e4578.x * _e4804.y)));
                                        }
                                    }
                                }
                            }
                        }
                        if _e1302 {
                            workgroupBarrier();
                        }
                        if _e3760 {
                            if _e2581 {
                                let _e4926 = ((_e108.member + _e3682.member_1) * 18u);
                                let _e4932 = global_3.member[(((_e4926 + 8u) * _e90) + _e100)];
                                let _e4941 = global_3.member[(((_e4926 + 12u) * _e90) + _e100)];
                                let _e4945 = -(_e4932.z);
                                let _e4946 = -(_e4932.x);
                                let _e4947 = -(_e4932.y);
                                if _e1303 {
                                    let _e4948 = (_e83 * 3u);
                                    let _e4952 = global_10.member[(_e3764 + _e4948)];
                                    let _e4953 = (_e4948 + 1u);
                                    let _e4957 = global_10.member[(_e3764 + _e4953)];
                                    let _e4958 = (_e4948 + 2u);
                                    let _e4962 = global_10.member[(_e3764 + _e4958)];
                                    let _e4977 = global_10.member[(_e3763 + _e4948)];
                                    global_10.member[(_e3763 + _e4948)] = (_e4977 + ((_e4932.z * _e4957) + (_e4947 * _e4962)));
                                    let _e4981 = global_10.member[(_e3763 + _e4953)];
                                    global_10.member[(_e3763 + _e4953)] = (_e4981 + ((_e4945 * _e4952) + (_e4932.x * _e4962)));
                                    let _e4985 = global_10.member[(_e3763 + _e4958)];
                                    global_10.member[(_e3763 + _e4958)] = (_e4985 + ((_e4932.y * _e4952) + (_e4946 * _e4957)));
                                }
                                let _e4989 = ((_e4941.y * _e4932.z) - (_e4932.y * _e4941.z));
                                let _e4992 = ((_e4941.z * _e4932.x) - (_e4932.z * _e4941.x));
                                let _e4995 = ((_e4941.x * _e4932.y) - (_e4932.x * _e4941.y));
                                if _e1303 {
                                    let _e4999 = (_e83 * 6u);
                                    let _e5003 = global_9.member[(_e3768 + _e4999)];
                                    let _e5008 = global_9.member[(_e3768 + (_e4999 + 1u))];
                                    let _e5013 = global_9.member[(_e3768 + (_e4999 + 2u))];
                                    let _e5023 = (_e83 * 3u);
                                    let _e5031 = global_10.member[(_e3763 + _e5023)];
                                    global_10.member[(_e3763 + _e5023)] = (_e5031 + ((_e4995 * _e5008) + (-(_e4992) * _e5013)));
                                    let _e5035 = global_10.member[(_e3763 + (_e5023 + 1u))];
                                    global_10.member[(_e3763 + (_e5023 + 1u))] = (_e5035 + ((-(_e4995) * _e5003) + (_e4989 * _e5013)));
                                    let _e5039 = global_10.member[(_e3763 + (_e5023 + 2u))];
                                    global_10.member[(_e3763 + (_e5023 + 2u))] = (_e5039 + ((_e4992 * _e5003) + (-(_e4989) * _e5008)));
                                }
                                let _e5041 = -(_e4941.y);
                                let _e5042 = -(_e4941.z);
                                let _e5043 = -(_e4941.x);
                                if _e1303 {
                                    let _e5059 = (_e83 * 6u);
                                    let _e5063 = global_9.member[(_e3768 + _e5059)];
                                    let _e5068 = global_9.member[(_e3768 + (_e5059 + 1u))];
                                    let _e5073 = global_9.member[(_e3768 + (_e5059 + 2u))];
                                    let _e5089 = (_e83 * 3u);
                                    let _e5097 = global_10.member[(_e3763 + _e5089)];
                                    global_10.member[(_e3763 + _e5089)] = (_e5097 + (((((_e5042 * _e4945) + (_e4941.y * _e4932.y)) * _e5063) + ((_e4941.y * _e4946) * _e5068)) + ((_e5042 * _e4932.x) * _e5073)));
                                    let _e5101 = global_10.member[(_e3763 + (_e5089 + 1u))];
                                    global_10.member[(_e3763 + (_e5089 + 1u))] = (_e5101 + ((((_e5043 * _e4932.y) * _e5063) + (((_e4941.z * _e4932.z) + (_e5043 * _e4946)) * _e5068)) + ((_e4941.z * _e4947) * _e5073)));
                                    let _e5105 = global_10.member[(_e3763 + (_e5089 + 2u))];
                                    global_10.member[(_e3763 + (_e5089 + 2u))] = (_e5105 + ((((_e4941.x * _e4945) * _e5063) + ((_e5041 * _e4932.z) * _e5068)) + (((_e5041 * _e4947) + (_e4941.x * _e4932.x)) * _e5073)));
                                }
                            }
                        }
                        if _e1302 {
                            workgroupBarrier();
                        }
                        if _e3760 {
                            if _e2581 {
                                if _e1303 {
                                    phi_19915_ = type_22(0u, 3u);
                                    loop {
                                        let _e5109 = phi_19915_;
                                        if (_e5109.member < _e5109.member_1) {
                                            phi_19916_ = type_22((_e5109.member + 1u), _e5109.member_1);
                                            phi_19939_ = type_22(1u, _e5109.member);
                                        } else {
                                            phi_19916_ = _e5109;
                                            phi_19939_ = type_22(0u, type_22().member_1);
                                        }
                                        let _e5122 = phi_19916_;
                                        let _e5124 = phi_19939_;
                                        let _e5128 = (bitcast<i32>(_e5124.member) != 0i);
                                        if _e5128 {
                                            let _e5134 = global_10.member[(_e3763 + ((_e83 * 3u) + _e5124.member_1))];
                                            global_10.member[(_e135 + ((_e83 * 6u) + _e5124.member_1))] = ((_e4467 * _e102) * _e5134);
                                        }
                                        continue;
                                        continuing {
                                            phi_19915_ = _e5122;
                                            break if !(_e5128);
                                        }
                                    }
                                }
                                if _e1303 {
                                    let _e5142 = (_e83 * 3u);
                                    let _e5146 = global_10.member[(_e3764 + _e5142)];
                                    let _e5151 = global_10.member[(_e3764 + (_e5142 + 1u))];
                                    let _e5156 = global_10.member[(_e3764 + (_e5142 + 2u))];
                                    let _e5184 = (_e83 * 6u);
                                    global_10.member[(_e2660 + _e5184)] = (_e102 * (((_e4465.member.x * _e5146) + (_e4465.member_1.x * _e5151)) + (_e4465.member_2.x * _e5156)));
                                    global_10.member[(_e2660 + (_e5184 + 1u))] = (_e102 * (((_e4465.member.y * _e5146) + (_e4465.member_1.y * _e5151)) + (_e4465.member_2.y * _e5156)));
                                    global_10.member[(_e2660 + (_e5184 + 2u))] = (_e102 * (((_e4465.member.z * _e5146) + (_e4465.member_1.z * _e5151)) + (_e4465.member_2.z * _e5156)));
                                }
                                let _e5206 = global_3.member[(((((_e108.member + _e3682.member_1) * 18u) + 12u) * _e90) + _e100)];
                                let _e5210 = -(_e5206.y);
                                let _e5211 = -(_e5206.z);
                                let _e5212 = -(_e5206.x);
                                let _e5237 = (((_e4465.member.x * _e5206.x) + (_e4465.member_1.x * _e5206.y)) + (_e4465.member_2.x * _e5206.z));
                                let _e5238 = (((_e4465.member.y * _e5206.x) + (_e4465.member_1.y * _e5206.y)) + (_e4465.member_2.y * _e5206.z));
                                let _e5239 = (((_e4465.member.z * _e5206.x) + (_e4465.member_1.z * _e5206.y)) + (_e4465.member_2.z * _e5206.z));
                                if _e1303 {
                                    let _e5276 = (_e83 * 6u);
                                    let _e5280 = global_9.member[(_e3768 + _e5276)];
                                    let _e5281 = (_e5276 + 1u);
                                    let _e5285 = global_9.member[(_e3768 + _e5281)];
                                    let _e5286 = (_e5276 + 2u);
                                    let _e5290 = global_9.member[(_e3768 + _e5286)];
                                    let _e5311 = global_10.member[(_e2660 + _e5276)];
                                    global_10.member[(_e2660 + _e5276)] = (_e5311 + (_e102 * (((((_e5211 * _e4465.member.y) + (_e5206.y * _e4465.member.z)) * _e5280) + ((((_e5211 * _e4465.member_1.y) + (_e5206.y * _e4465.member_1.z)) - -(_e5239)) * _e5285)) + ((((_e5211 * _e4465.member_2.y) + (_e5206.y * _e4465.member_2.z)) - _e5238) * _e5290))));
                                    let _e5316 = global_10.member[(_e2660 + _e5281)];
                                    global_10.member[(_e2660 + _e5281)] = (_e5316 + (_e102 * ((((((_e5206.z * _e4465.member.x) + (_e5212 * _e4465.member.z)) - _e5239) * _e5280) + (((_e5206.z * _e4465.member_1.x) + (_e5212 * _e4465.member_1.z)) * _e5285)) + ((((_e5206.z * _e4465.member_2.x) + (_e5212 * _e4465.member_2.z)) - -(_e5237)) * _e5290))));
                                    let _e5321 = global_10.member[(_e2660 + _e5286)];
                                    global_10.member[(_e2660 + _e5286)] = (_e5321 + (_e102 * ((((((_e5210 * _e4465.member.x) + (_e5206.x * _e4465.member.y)) - -(_e5238)) * _e5280) + ((((_e5210 * _e4465.member_1.x) + (_e5206.x * _e4465.member_1.y)) - _e5237) * _e5285)) + (((_e5210 * _e4465.member_2.x) + (_e5206.x * _e4465.member_2.y)) * _e5290))));
                                }
                            }
                        }
                        if _e1302 {
                            workgroupBarrier();
                        }
                        if _e3760 {
                            if _e2581 {
                                if (_e83 < _e2593.member_2) {
                                    phi_20247_ = type_22(0u, _e2593.member_1);
                                    loop {
                                        let _e5329 = phi_20247_;
                                        if (_e5329.member < _e5329.member_1) {
                                            phi_20248_ = type_22((_e5329.member + 1u), _e5329.member_1);
                                            phi_20271_ = type_22(1u, _e5329.member);
                                        } else {
                                            phi_20248_ = _e5329;
                                            phi_20271_ = type_22(0u, type_22().member_1);
                                        }
                                        let _e5342 = phi_20248_;
                                        let _e5344 = phi_20271_;
                                        let _e5348 = (bitcast<i32>(_e5344.member) != 0i);
                                        if _e5348 {
                                            phi_20281_ = type_22(0u, 6u);
                                            phi_20284_ = 0f;
                                            loop {
                                                let _e5350 = phi_20281_;
                                                let _e5352 = phi_20284_;
                                                local_36 = _e5352;
                                                if (_e5350.member < _e5350.member_1) {
                                                    phi_20282_ = type_22((_e5350.member + 1u), _e5350.member_1);
                                                    phi_20307_ = type_22(1u, _e5350.member);
                                                } else {
                                                    phi_20282_ = _e5350;
                                                    phi_20307_ = type_22(0u, type_22().member_1);
                                                }
                                                let _e5365 = phi_20282_;
                                                let _e5367 = phi_20307_;
                                                let _e5371 = (bitcast<i32>(_e5367.member) != 0i);
                                                if _e5371 {
                                                    let _e5377 = global_9.member[(_e3767 + ((_e5344.member_1 * 6u) + _e5367.member_1))];
                                                    let _e5383 = global_10.member[(_e135 + ((_e83 * 6u) + _e5367.member_1))];
                                                    phi_20285_ = (_e5352 + (_e5377 * _e5383));
                                                } else {
                                                    phi_20285_ = f32();
                                                }
                                                let _e5387 = phi_20285_;
                                                continue;
                                                continuing {
                                                    phi_20281_ = _e5365;
                                                    phi_20284_ = _e5387;
                                                    break if !(_e5371);
                                                }
                                            }
                                            let _e5400 = global_5.member[(((_e2593.member + ((_e83 * _e2593.member_3) + _e5344.member_1)) * _e2593.member_4) + _e2593.member_5)];
                                            let _e5402 = local_36;
                                            global_5.member[(((_e2593.member + ((_e83 * _e2593.member_3) + _e5344.member_1)) * _e2593.member_4) + _e2593.member_5)] = (_e5400 + _e5402);
                                        }
                                        continue;
                                        continuing {
                                            phi_20247_ = _e5342;
                                            break if !(_e5348);
                                        }
                                    }
                                }
                            }
                        }
                        if _e1302 {
                            workgroupBarrier();
                        }
                    }
                    continue;
                    continuing {
                        phi_16324_ = _e3680;
                        break if !(_e3686);
                    }
                }
            }
            if _e1302 {
                workgroupBarrier();
            }
            if _e1303 {
                let _e5410 = global_6.member[((((_e140 + _e108.member_2) + _e83) * _e90) + _e100)];
                let _e5416 = global_6.member[(((((2u * _e140) + _e108.member_2) + _e83) * _e90) + _e100)];
                let _e5422 = global_6.member[(((((3u * _e140) + _e108.member_2) + _e83) * _e90) + _e100)];
                if _e2581 {
                    phi_20384_ = _e2587;
                } else {
                    phi_20384_ = _e2593;
                }
                let _e5427 = phi_20384_;
                let _e5439 = global_5.member[(((_e5427.member + ((_e83 * _e5427.member_3) + _e83)) * _e5427.member_4) + _e5427.member_5)];
                global_5.member[(((_e5427.member + ((_e83 * _e5427.member_3) + _e83)) * _e5427.member_4) + _e5427.member_5)] = (_e5439 + (((_e5410 * _e102) + _e5416) + ((_e5422 * _e102) * _e102)));
            }
            if _e1302 {
                workgroupBarrier();
            }
            if _e2581 {
                if _e81 {
                    break;
                }
                let _e5442 = (_e2593.member_2 / _e79);
                if _e81 {
                    break;
                }
                if ((_e2593.member_2 % _e79) > 0u) {
                    phi_20421_ = (_e5442 + 1u);
                } else {
                    phi_20421_ = _e5442;
                }
                let _e5447 = phi_20421_;
                phi_20424_ = type_22(0u, _e5447);
                phi_20427_ = _e83;
                loop {
                    let _e5450 = phi_20424_;
                    let _e5452 = phi_20427_;
                    if (_e5450.member < _e5450.member_1) {
                        phi_20425_ = type_22((_e5450.member + 1u), _e5450.member_1);
                        phi_20450_ = type_22(1u, _e5450.member);
                    } else {
                        phi_20425_ = _e5450;
                        phi_20450_ = type_22(0u, type_22().member_1);
                    }
                    let _e5465 = phi_20425_;
                    let _e5467 = phi_20450_;
                    let _e5470 = (bitcast<i32>(_e5467.member) != 0i);
                    if _e5470 {
                        if (_e5452 < _e2593.member_2) {
                            phi_20465_ = type_22(0u, _e2593.member_1);
                            loop {
                                let _e5475 = phi_20465_;
                                if (_e5475.member < _e5475.member_1) {
                                    phi_20466_ = type_22((_e5475.member + 1u), _e5475.member_1);
                                    phi_20489_ = type_22(1u, _e5475.member);
                                } else {
                                    phi_20466_ = _e5475;
                                    phi_20489_ = type_22(0u, type_22().member_1);
                                }
                                let _e5488 = phi_20466_;
                                let _e5490 = phi_20489_;
                                let _e5494 = (bitcast<i32>(_e5490.member) != 0i);
                                if _e5494 {
                                    let _e5506 = global_5.member[(((_e2593.member + ((_e5452 * _e2593.member_3) + _e5490.member_1)) * _e2593.member_4) + _e2593.member_5)];
                                    let _e5512 = global_5.member[(_e2586 + ((_e5452 * _e108.member_3) + _e5490.member_1))];
                                    global_5.member[(((_e2593.member + ((_e5452 * _e2593.member_3) + _e5490.member_1)) * _e2593.member_4) + _e2593.member_5)] = (_e5506 + _e5512);
                                }
                                continue;
                                continuing {
                                    phi_20465_ = _e5488;
                                    break if !(_e5494);
                                }
                            }
                        }
                        phi_20428_ = (_e5452 + _e79);
                    } else {
                        phi_20428_ = u32();
                    }
                    let _e5517 = phi_20428_;
                    continue;
                    continuing {
                        phi_20424_ = _e5465;
                        phi_20427_ = _e5517;
                        break if !(_e5470);
                    }
                }
            }
            if _e1302 {
                workgroupBarrier();
            }
            if _e1303 {
                let _e5523 = global_6.member[(((((5u * _e140) + _e108.member_2) + _e83) * _e90) + _e100)];
                if (_e5523 != 0f) {
                    phi_20548_ = type_22(0u, _e108.member_3);
                    loop {
                        let _e5527 = phi_20548_;
                        if (_e5527.member < _e5527.member_1) {
                            phi_20549_ = type_22((_e5527.member + 1u), _e5527.member_1);
                            phi_20572_ = type_22(1u, _e5527.member);
                        } else {
                            phi_20549_ = _e5527;
                            phi_20572_ = type_22(0u, type_22().member_1);
                        }
                        let _e5540 = phi_20549_;
                        let _e5542 = phi_20572_;
                        let _e5546 = (bitcast<i32>(_e5542.member) != 0i);
                        if _e5546 {
                            let _e5548 = select(0f, 1f, (_e5542.member_1 == _e83));
                            global_5.member[(((_e2593.member + ((_e5542.member_1 * _e2593.member_3) + _e83)) * _e2593.member_4) + _e2593.member_5)] = _e5548;
                            global_5.member[(((_e2593.member + ((_e83 * _e2593.member_3) + _e5542.member_1)) * _e2593.member_4) + _e2593.member_5)] = _e5548;
                            if _e2581 {
                                global_5.member[(_e2586 + ((_e5542.member_1 * _e108.member_3) + _e83))] = _e5548;
                                global_5.member[(_e2586 + ((_e83 * _e108.member_3) + _e5542.member_1))] = _e5548;
                            }
                        }
                        continue;
                        continuing {
                            phi_20548_ = _e5540;
                            break if !(_e5546);
                        }
                    }
                }
            }
            break;
        }
    }
    return;
}

@compute @workgroup_size(64, 1, 1) 
fn dynamics_multibody_compute_dynamics_pre_gpu_mb_compute_dynamics_pre(@builtin(workgroup_id) param: vec3<u32>, @builtin(local_invocation_id) param_1: vec3<u32>) {
    global_4 = param;
    global_1 = param_1;
    function_();
}
