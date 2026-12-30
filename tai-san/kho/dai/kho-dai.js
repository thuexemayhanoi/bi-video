// Kho phim dài: gộp mọi tệp trong thư mục này vào các bảng tra của kho cũ (VAI, SV, đồ vật, CANH, HU, DONGTAC, MAY, CHU).
import {VAI} from '../dan-vai.js';
import {SV} from '../con-vat.js';
import {themVat} from '../boi-canh.js';
import VAI1 from './vai-1.js';
import VAI2 from './vai-2.js';
import VAI3 from './vai-3.js';
import CV from './con-vat.js';
import PH from './phuc.js';
export const DAI={VAI:{...VAI1,...VAI2,...VAI3,...PH},SV:CV};
Object.assign(VAI,DAI.VAI);Object.assign(SV,CV);
import VT1 from './vat-1.js';
import VT2 from './vat-2.js';
import VT3 from './vat-3.js';
export const vatDai={...VT1,...VT2,...VT3};themVat(vatDai);
export const anhDai=()=>null;
