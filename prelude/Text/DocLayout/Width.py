#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x52778743

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Text/DocLayout/Width.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.DocLayout.Width: how many columns text takes up in a terminal, going by
Unicode's East Asian widths, combining characters, and emojis made of several
characters.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #8 (line in Coconut source)


# where each range of characters that are as wide as each other starts, and
# what they are: Narrow, Wide, coMbining, Control, or Ambiguous (which is
# wide only among wide characters)
_table = """
    0:C 20:N 7F:C A0:N A1:A A2:N A4:A A5:N A7:A A9:N AA:A AB:N AD:C AE:A AF:N B0:A B5:N B6:A
    BB:N BC:A C0:N C6:A C7:N D0:A D1:N D7:A D9:N DE:A E2:N E6:A E7:N E8:A EB:N EC:A EE:N F0:A
    F1:N F2:A F4:N F7:A FB:N FC:A FD:N FE:A FF:N 101:A 102:N 111:A 112:N 113:A 114:N 11B:A 11C:N
    126:A 128:N 12B:A 12C:N 131:A 134:N 138:A 139:N 13F:A 143:N 144:A 145:N 148:A 14C:N 14D:A
    14E:N 152:A 154:N 166:A 168:N 16B:A 16C:N 1CE:A 1CF:N 1D0:A 1D1:N 1D2:A 1D3:N 1D4:A 1D5:N
    1D6:A 1D7:N 1D8:A 1D9:N 1DA:A 1DB:N 1DC:A 1DD:N 251:A 252:N 261:A 262:N 2C4:A 2C5:N 2C7:A
    2C8:N 2C9:A 2CC:N 2CD:A 2CE:N 2D0:A 2D1:N 2D8:A 2DC:N 2DD:A 2DE:N 2DF:A 2E0:N 300:M 370:N
    391:A 3AA:N 3B1:A 3C2:N 3C3:A 3CA:N 401:A 402:N 410:A 450:N 451:A 452:N 483:M 48A:N 591:M
    5BE:N 5BF:M 5C0:N 5C1:M 5C3:N 5C4:M 5C6:N 5C7:M 5D0:N 600:C 606:N 610:M 61B:N 61C:C 61D:N
    64B:M 660:N 670:M 671:N 6D6:M 6DD:C 6DE:N 6DF:M 6E5:N 6E7:M 6E9:N 6EA:M 6EE:N 70F:C 710:N
    711:M 712:N 730:M 74D:N 7A6:M 7B1:N 7EB:M 7F4:N 7FD:M 7FE:N 816:M 81A:N 81B:M 824:N 825:M
    828:N 829:M 830:N 859:M 85E:N 890:C 897:M 8A0:N 8CA:M 8E2:C 8E3:M 903:N 93A:M 93B:N 93C:M
    93D:N 941:M 949:N 94D:M 94E:N 951:M 958:N 962:M 964:N 981:M 982:N 9BC:M 9BD:N 9C1:M 9C7:N
    9CD:M 9CE:N 9E2:M 9E6:N 9FE:M A03:N A3C:M A3E:N A41:M A59:N A70:M A72:N A75:M A76:N A81:M
    A83:N ABC:M ABD:N AC1:M AC9:N ACD:M AD0:N AE2:M AE6:N AFA:M B02:N B3C:M B3D:N B3F:M B40:N
    B41:M B47:N B4D:M B57:N B62:M B66:N B82:M B83:N BC0:M BC1:N BCD:M BD0:N C00:M C01:N C04:M
    C05:N C3C:M C3D:N C3E:M C41:N C46:M C58:N C62:M C66:N C81:M C82:N CBC:M CBD:N CBF:M CC0:N
    CC6:M CC7:N CCC:M CD5:N CE2:M CE6:N D00:M D02:N D3B:M D3D:N D41:M D46:N D4D:M D4E:N D62:M
    D66:N D81:M D82:N DCA:M DCF:N DD2:M DD8:N E31:M E32:N E34:M E3F:N E47:M E4F:N EB1:M EB2:N
    EB4:M EBD:N EC8:M ED0:N F18:M F1A:N F35:M F36:N F37:M F38:N F39:M F3A:N F71:M F7F:N F80:M
    F85:N F86:M F88:N F8D:M FBE:N FC6:M FC7:N 102D:M 1031:N 1032:M 1038:N 1039:M 103B:N 103D:M
    103F:N 1058:M 105A:N 105E:M 1061:N 1071:M 1075:N 1082:M 1083:N 1085:M 1087:N 108D:M 108E:N
    109D:M 109E:N 1100:W 1160:N 135D:M 1360:N 1712:M 1715:N 1732:M 1734:N 1752:M 1760:N 1772:M
    1780:N 17B4:M 17B6:N 17B7:M 17BE:N 17C6:M 17C7:N 17C9:M 17D4:N 17DD:M 17E0:N 180B:M 180E:C
    180F:M 1810:N 1885:M 1887:N 18A9:M 18AA:N 1920:M 1923:N 1927:M 1929:N 1932:M 1933:N 1939:M
    1940:N 1A17:M 1A19:N 1A1B:M 1A1E:N 1A56:M 1A57:N 1A58:M 1A61:N 1A62:M 1A63:N 1A65:M 1A6D:N
    1A73:M 1A80:N 1AB0:M 1B04:N 1B34:M 1B35:N 1B36:M 1B3B:N 1B3C:M 1B3D:N 1B42:M 1B43:N 1B6B:M
    1B74:N 1B80:M 1B82:N 1BA2:M 1BA6:N 1BA8:M 1BAA:N 1BAB:M 1BAE:N 1BE6:M 1BE7:N 1BE8:M 1BEA:N
    1BED:M 1BEE:N 1BEF:M 1BF2:N 1C2C:M 1C34:N 1C36:M 1C3B:N 1CD0:M 1CD3:N 1CD4:M 1CE1:N 1CE2:M
    1CE9:N 1CED:M 1CEE:N 1CF4:M 1CF5:N 1CF8:M 1CFA:N 1DC0:M 1E00:N 200B:C 2010:A 2011:N 2013:A
    2017:N 2018:A 201A:N 201C:A 201E:N 2020:A 2023:N 2024:A 2028:N 202A:C 202F:N 2030:A 2031:N
    2032:A 2034:N 2035:A 2036:N 203B:A 203C:N 203E:A 203F:N 2060:C 2070:N 2074:A 2075:N 207F:A
    2080:N 2081:A 2085:N 20AC:A 20AD:N 20D0:M 2100:N 2103:A 2104:N 2105:A 2106:N 2109:A 210A:N
    2113:A 2114:N 2116:A 2117:N 2121:A 2123:N 2126:A 2127:N 212B:A 212C:N 2153:A 2155:N 215B:A
    215F:N 2160:A 216C:N 2170:A 217A:N 2189:A 218A:N 2190:A 219A:N 21B8:A 21BA:N 21D2:A 21D3:N
    21D4:A 21D5:N 21E7:A 21E8:N 2200:A 2201:N 2202:A 2204:N 2207:A 2209:N 220B:A 220C:N 220F:A
    2210:N 2211:A 2212:N 2215:A 2216:N 221A:A 221B:N 221D:A 2221:N 2223:A 2224:N 2225:A 2226:N
    2227:A 222D:N 222E:A 222F:N 2234:A 2238:N 223C:A 223E:N 2248:A 2249:N 224C:A 224D:N 2252:A
    2253:N 2260:A 2262:N 2264:A 2268:N 226A:A 226C:N 226E:A 2270:N 2282:A 2284:N 2286:A 2288:N
    2295:A 2296:N 2299:A 229A:N 22A5:A 22A6:N 22BF:A 22C0:N 2312:A 2313:N 231A:W 231C:N 2329:W
    232B:N 23E9:W 23ED:N 23F0:W 23F1:N 23F3:W 23F4:N 2460:A 24EA:N 24EB:A 254C:N 2550:A 2574:N
    2580:A 2590:N 2592:A 2596:N 25A0:A 25A2:N 25A3:A 25AA:N 25B2:A 25B4:N 25B6:A 25B8:N 25BC:A
    25BE:N 25C0:A 25C2:N 25C6:A 25C9:N 25CB:A 25CC:N 25CE:A 25D2:N 25E2:A 25E6:N 25EF:A 25F0:N
    25FD:W 25FF:N 2605:A 2607:N 2609:A 260A:N 260E:A 2610:N 2614:W 2616:N 261C:A 261D:N 261E:A
    261F:N 2630:W 2638:N 2640:A 2641:N 2642:A 2643:N 2648:W 2654:N 2660:A 2662:N 2663:A 2666:N
    2667:A 266B:N 266C:A 266E:N 266F:A 2670:N 267F:W 2680:N 268A:W 2690:N 2693:W 2694:N 269E:A
    26A0:N 26A1:W 26A2:N 26AA:W 26AC:N 26BD:W 26BF:A 26C0:N 26C4:W 26C6:A 26CE:W 26CF:A 26D4:W
    26D5:A 26E2:N 26E3:A 26E4:N 26E8:A 26EA:W 26EB:A 26F2:W 26F4:A 26F5:W 26F6:A 26FA:W 26FB:A
    26FD:W 26FE:A 2700:N 2705:W 2706:N 270A:W 270C:N 2728:W 2729:N 273D:A 273E:N 274C:W 274D:N
    274E:W 274F:N 2753:W 2756:N 2757:W 2758:N 2776:A 2780:N 2795:W 2798:N 27B0:W 27B1:N 27BF:W
    27C0:N 2B1B:W 2B1D:N 2B50:W 2B51:N 2B55:W 2B56:A 2B5A:N 2CEF:M 2CF2:N 2D7F:M 2D80:N 2DE0:M
    2E00:N 2E80:W 302A:M 302E:W 303F:N 3041:W 3099:M 309B:W 3248:A 3250:W A4D0:N A66F:M A673:N
    A674:M A67E:N A69E:M A6A0:N A6F0:M A6F2:N A802:M A803:N A806:M A807:N A80B:M A80C:N A825:M
    A827:N A82C:M A830:N A8C4:M A8CE:N A8E0:M A8F2:N A8FF:M A900:N A926:M A92E:N A947:M A952:N
    A960:W A980:M A983:N A9B3:M A9B4:N A9B6:M A9BA:N A9BC:M A9BE:N A9E5:M A9E6:N AA29:M AA2F:N
    AA31:M AA33:N AA35:M AA40:N AA43:M AA44:N AA4C:M AA4D:N AA7C:M AA7D:N AAB0:M AAB1:N AAB2:M
    AAB5:N AAB7:M AAB9:N AABE:M AAC0:N AAC1:M AAC2:N AAEC:M AAEE:N AAF6:M AB01:N ABE5:M ABE6:N
    ABE8:M ABE9:N ABED:M ABF0:N AC00:W D7B0:N E000:A F900:W FB00:N FB1E:M FB1F:N FE00:M FE10:W
    FE20:M FE30:W FE70:N FEFF:C FF01:W FF61:N FFE0:W FFE8:N FFF9:C FFFC:N FFFD:A 10000:N 101FD:M
    10280:N 102E0:M 102E1:N 10376:M 10380:N 10A01:M 10A10:N 10A38:M 10A40:N 10AE5:M 10AEB:N
    10D24:M 10D30:N 10D69:M 10D6E:N 10EAB:M 10EAD:N 10EFA:M 10F00:N 10F46:M 10F51:N 10F82:M
    10F86:N 11001:M 11002:N 11038:M 11047:N 11070:M 11071:N 11073:M 11075:N 1107F:M 11082:N
    110B3:M 110B7:N 110B9:M 110BB:N 110BD:C 110BE:N 110C2:M 110CD:C 110D0:N 11100:M 11103:N
    11127:M 1112C:N 1112D:M 11136:N 11173:M 11174:N 11180:M 11182:N 111B6:M 111BF:N 111C9:M
    111CD:N 111CF:M 111D0:N 1122F:M 11232:N 11234:M 11235:N 11236:M 11238:N 1123E:M 1123F:N
    11241:M 11280:N 112DF:M 112E0:N 112E3:M 112F0:N 11300:M 11302:N 1133B:M 1133D:N 11340:M
    11341:N 11366:M 11380:N 113BB:M 113C2:N 113CE:M 113CF:N 113D0:M 113D1:N 113D2:M 113D3:N
    113E1:M 11400:N 11438:M 11440:N 11442:M 11445:N 11446:M 11447:N 1145E:M 1145F:N 114B3:M
    114B9:N 114BA:M 114BB:N 114BF:M 114C1:N 114C2:M 114C4:N 115B2:M 115B8:N 115BC:M 115BE:N
    115BF:M 115C1:N 115DC:M 11600:N 11633:M 1163B:N 1163D:M 1163E:N 1163F:M 11641:N 116AB:M
    116AC:N 116AD:M 116AE:N 116B0:M 116B6:N 116B7:M 116B8:N 1171D:M 1171E:N 1171F:M 11720:N
    11722:M 11726:N 11727:M 11730:N 1182F:M 11838:N 11839:M 1183B:N 1193B:M 1193D:N 1193E:M
    1193F:N 11943:M 11944:N 119D4:M 119DC:N 119E0:M 119E1:N 11A01:M 11A0B:N 11A33:M 11A39:N
    11A3B:M 11A3F:N 11A47:M 11A50:N 11A51:M 11A57:N 11A59:M 11A5C:N 11A8A:M 11A97:N 11A98:M
    11A9A:N 11B60:M 11B61:N 11B62:M 11B65:N 11B66:M 11B67:N 11C30:M 11C3E:N 11C3F:M 11C40:N
    11C92:M 11CA9:N 11CAA:M 11CB1:N 11CB2:M 11CB4:N 11CB5:M 11D00:N 11D31:M 11D46:N 11D47:M
    11D50:N 11D90:M 11D93:N 11D95:M 11D96:N 11D97:M 11D98:N 11EF3:M 11EF5:N 11F00:M 11F02:N
    11F36:M 11F3E:N 11F40:M 11F41:N 11F42:M 11F43:N 11F5A:M 11FB0:N 13430:C 13440:M 13441:N
    13447:M 13460:N 1611E:M 1612A:N 1612D:M 16130:N 16AF0:M 16AF5:N 16B30:M 16B37:N 16F4F:M
    16F50:N 16F8F:M 16F93:N 16FE0:W 16FE4:M 16FF0:W 1BC00:N 1BC9D:M 1BC9F:N 1BCA0:C 1CC00:N
    1CF00:M 1CF50:N 1D167:M 1D16A:N 1D173:C 1D17B:M 1D183:N 1D185:M 1D18C:N 1D1AA:M 1D1AE:N
    1D242:M 1D245:N 1D300:W 1D377:N 1DA00:M 1DA37:N 1DA3B:M 1DA6D:N 1DA75:M 1DA76:N 1DA84:M
    1DA85:N 1DA9B:M 1DF00:N 1E000:M 1E030:N 1E08F:M 1E100:N 1E130:M 1E137:N 1E2AE:M 1E2C0:N
    1E2EC:M 1E2F0:N 1E4EC:M 1E4F0:N 1E5EE:M 1E5F0:N 1E6E3:M 1E6E4:N 1E6E6:M 1E6E7:N 1E6EE:M
    1E6F0:N 1E6F5:M 1E6FE:N 1E8D0:M 1E900:N 1E944:M 1E94B:N 1F004:W 1F005:N 1F0CF:W 1F0D1:N
    1F100:A 1F10B:N 1F110:A 1F12E:N 1F130:A 1F16A:N 1F170:A 1F18E:W 1F18F:A 1F191:W 1F19B:A
    1F1AD:N 1F200:W 1F321:N 1F32D:W 1F336:N 1F337:W 1F37D:N 1F37E:W 1F394:N 1F3A0:W 1F3CB:N
    1F3CF:W 1F3D4:N 1F3E0:W 1F3F1:N 1F3F4:W 1F3F5:N 1F3F8:W 1F43F:N 1F440:W 1F441:N 1F442:W
    1F4FD:N 1F4FF:W 1F53E:N 1F54B:W 1F54F:N 1F550:W 1F568:N 1F57A:W 1F57B:N 1F595:W 1F597:N
    1F5A4:W 1F5A5:N 1F5FB:W 1F650:N 1F680:W 1F6C6:N 1F6CC:W 1F6CD:N 1F6D0:W 1F6D3:N 1F6D5:W
    1F6E0:N 1F6EB:W 1F6F0:N 1F6F4:W 1F700:N 1F7E0:W 1F800:N 1F90C:W 1F93B:N 1F93C:W 1F946:N
    1F947:W 1FA00:N 1FA70:W 1FB00:N 20000:W E0001:C E0100:M F0000:A
"""  #107 (line in Coconut source)

_ranges: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, str])] = [  #109 (line in Coconut source)
    (int(start, 16), kind) for start, kind in map(((lambda _coconut_obj: _coconut_obj.split(":")) if TYPE_CHECKING else _coconut.operator.methodcaller("split", ":")), _table.split())]  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
_starts: _coconut.typing.Sequence[int] = [start for start, _ in _ranges]  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


def _characters(ranges: str) -> T.FrozenSet[int]:  #115 (line in Coconut source)
    return frozenset(  #115 (line in Coconut source)
        (c  #116 (line in Coconut source)
        for first, last in map(lambda r: (r.split("-")[0], r.split("-")[-1]), ranges.split())  #117 (line in Coconut source)
        for c in range(int(first, 16), int(last, 16) + 1)))  #118 (line in Coconut source)


# the characters that an emoji can start with, and those of them that are only
# emojis if U+FE0F follows, and that one of five skin tones can follow
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_characters)  #115 (line in Coconut source)


_emojis = _characters("""
    23 2A 30-39 A9 AE 203C 2049 2122 2139 2194-2199 21A9-21AA 231A-231B 2328 23CF 23E9-23F3
    23F8-23FA 24C2 25AA-25AB 25B6 25C0 25FB-25FE 2600-2604 260E 2611 2614-2615 2618 261D 2620
    2622-2623 2626 262A 262E-262F 2638-263A 2640 2642 2648-2653 265F-2660 2663 2665-2666 2668
    267B 267E-267F 2692-2697 2699 269B-269C 26A0-26A1 26A7 26AA-26AB 26B0-26B1 26BD-26BE
    26C4-26C5 26C8 26CE-26CF 26D1 26D3-26D4 26E9-26EA 26F0-26F5 26F7-26FA 26FD 2702 2705
    2708-270D 270F 2712 2714 2716 271D 2721 2728 2733-2734 2744 2747 274C 274E 2753-2755 2757
    2763-2764 2795-2797 27A1 27B0 27BF 2934-2935 2B05-2B07 2B1B-2B1C 2B50 2B55 3030 303D 3297
    3299 1F004 1F0CF 1F170-1F171 1F17E-1F17F 1F18E 1F191-1F19A 1F1E6-1F1FF 1F201-1F202 1F21A
    1F22F 1F232-1F23A 1F250-1F251 1F300-1F321 1F324-1F393 1F396-1F397 1F399-1F39B 1F39E-1F3F0
    1F3F3-1F3F5 1F3F7-1F4FD 1F4FF-1F53D 1F549-1F54E 1F550-1F567 1F56F-1F570 1F573-1F57A 1F587
    1F58A-1F58D 1F590 1F595-1F596 1F5A4-1F5A5 1F5A8 1F5B1-1F5B2 1F5BC 1F5C2-1F5C4 1F5D1-1F5D3
    1F5DC-1F5DE 1F5E1 1F5E3 1F5E8 1F5EF 1F5F3 1F5FA-1F64F 1F680-1F6C5 1F6CB-1F6D2 1F6D5-1F6D9
    1F6DC-1F6E5 1F6E9 1F6EB-1F6EC 1F6F0 1F6F3-1F6FC 1F7E0-1F7EB 1F7F0 1F90C-1F93A 1F93C-1F945
    1F947-1F9FF 1FA70-1FA7C 1FA80-1FAC6 1FAC8 1FACC-1FADD 1FADF-1FAEB 1FAEF-1FAFA
""")  #139 (line in Coconut source)
_with_variation = _characters("""
    23 2A 30-39 A9 AE 203C 2049 2122 2139 2194-2199 21A9-21AA 2328 23CF 23ED-23EF 23F1-23F2
    23F8-23FA 24C2 25AA-25AB 25B6 25C0 25FB-25FC 2600-2604 260E 2611 2618 261D 2620 2622-2623
    2626 262A 262E-262F 2638-263A 2640 2642 265F-2660 2663 2665-2666 2668 267B 267E 2692
    2694-2697 2699 269B-269C 26A0 26A7 26B0-26B1 26C8 26CF 26D1 26D3 26E9 26F0-26F1 26F4
    26F7-26F9 2702 2708-2709 270C-270D 270F 2712 2714 2716 271D 2721 2733-2734 2744 2747
    2763-2764 27A1 2934-2935 2B05-2B07 3030 303D 3297 3299 1F170-1F171 1F17E-1F17F 1F202 1F237
    1F321 1F324-1F32C 1F336 1F37D 1F396-1F397 1F399-1F39B 1F39E-1F39F 1F3CB-1F3CE 1F3D4-1F3DF
    1F3F3 1F3F5 1F3F7 1F43F 1F441 1F4FD 1F549-1F54A 1F56F-1F570 1F573-1F579 1F587 1F58A-1F58D
    1F590 1F5A5 1F5A8 1F5B1-1F5B2 1F5BC 1F5C2-1F5C4 1F5D1-1F5D3 1F5DC-1F5DE 1F5E1 1F5E3 1F5E8
    1F5EF 1F5F3 1F5FA 1F6CB 1F6CD-1F6CF 1F6E0-1F6E5 1F6E9 1F6F0 1F6F3
""")  #151 (line in Coconut source)
_with_skin_tone = _characters("""
    261D 26F9 270A-270D 1F385 1F3C2-1F3C4 1F3C7 1F3CA-1F3CC 1F442-1F443 1F446-1F450 1F466-1F469
    1F46B-1F478 1F47C 1F481-1F483 1F485-1F487 1F48F 1F491 1F4AA 1F574-1F575 1F57A 1F590
    1F595-1F596 1F645-1F647 1F64B-1F64F 1F6A3 1F6B4-1F6B6 1F6C0 1F6CC 1F90C 1F90F 1F918-1F91F
    1F926 1F930-1F939 1F93C-1F93E 1F977 1F9B5-1F9B6 1F9B8-1F9B9 1F9BB 1F9CD-1F9CF 1F9D1-1F9DD
    1FAC3-1FAC5 1FAF0-1FAFA
""")  #158 (line in Coconut source)


def isSkinToneModifier(c: str) -> bool:  #161 (line in Coconut source)
    """isSkinToneModifier :: Char -> Bool"""  #162 (line in Coconut source)
    return "\U0001F3FB" <= c <= "\U0001F3FF"  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSkinToneModifier)  #161 (line in Coconut source)


def isEmojiVariation(c: str) -> bool:  #166 (line in Coconut source)
    """
    isEmojiVariation :: Char -> Bool
    -- whether it asks for the character before it to be an emoji, or not to be one
    """  #170 (line in Coconut source)
    return c in "\uFE0E\uFE0F"  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isEmojiVariation)  #166 (line in Coconut source)


def isZWJ(c: str) -> bool:  #174 (line in Coconut source)
    """
    isZWJ :: Char -> Bool
    -- whether it's the zero-width joiner, which makes one emoji of two
    """  #178 (line in Coconut source)
    return c == "\u200D"  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isZWJ)  #174 (line in Coconut source)


class _Measured(_coconut.NamedTuple("_Measured", [("total", 'int'), ("last", 'str'), ("width", 'int')])):  #182 (line in Coconut source)
    """
    The width of some text before its last character, that character, and the
    width of that so far, which the next character might change.
    """  #186 (line in Coconut source)


    __slots__ = ()  #182 (line in Coconut source)
    _coconut_is_data = True  #182 (line in Coconut source)
    __match_args__ = ('total', 'last', 'width')  #182 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #182 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #182 (line in Coconut source)
    def __eq__(self, other):  #182 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #182 (line in Coconut source)
    def __hash__(self):  #182 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #182 (line in Coconut source)
    if not TYPE_CHECKING:  #182 (line in Coconut source)
        total: int  #182 (line in Coconut source)
        last: str  #182 (line in Coconut source)
        width: int  #182 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #182 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #182 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #182 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #182 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #182 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (total, last, width,) = _coconut.data_field_getters(3)  #182 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #182 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('total', 'last', 'width'))  #182 (line in Coconut source)

def _next(ambiguous: int, m: _Measured, c: str) -> _Measured:  #189 (line in Coconut source)
    _coconut_where_last_0 = ord(m.last) if m.last else -1  #195 (line in Coconut source)
    _coconut_where_like_emoji_0 = _coconut_where_last_0 in _emojis or m.last == "\uFE0F" or (  #196 (line in Coconut source)
        m.last != "" and isSkinToneModifier(m.last))  #197 (line in Coconut source)
    _coconut_where_kind_0 = _ranges[_bisect_right(_starts, ord(c)) - 1][1]  #199 (line in Coconut source)
    _coconut_where_width_0 = (  #200 (line in Coconut source)
        0 if isZWJ(c) or c == "\uFE0F" else  #201 (line in Coconut source)
        2 if isSkinToneModifier(c) else  #202 (line in Coconut source)
        {"N": 1, "W": 2, "C": 0, "A": ambiguous, "M": 0 if m.last else 1}[_coconut_where_kind_0])  #203 (line in Coconut source)


    return (_Measured(m.total - 2, c, 2) if isZWJ(c) and _coconut_where_like_emoji_0 else  #190 (line in Coconut source)
        _Measured(m.total, c, 2) if c == "\uFE0F" and _coconut_where_last_0 in _with_variation else  #191 (line in Coconut source)
        _Measured(m.total, c, 2) if isSkinToneModifier(c) and _coconut_where_last_0 in _with_skin_tone else  #192 (line in Coconut source)
        _Measured(m.total + m.width, c, _coconut_where_width_0))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #189 (line in Coconut source)


def _length(ambiguous: int, s: str) -> int:  #207 (line in Coconut source)
    _coconut_where_end_0 = reduce(_coconut_partial(_next, ambiguous), s, _Measured(0, "", 0))  #209 (line in Coconut source)


    return len(s) if s.isascii() and s.isprintable() else _coconut_where_end_0.total + _coconut_where_end_0.width  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #207 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def realLength(s: str) -> int:  #212 (line in Coconut source)
    """
    realLength :: HasChars a => a -> Int
    -- how many columns s takes up, if ambiguous characters are narrow
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(_length)(1, s)  #217 (line in Coconut source)


#: realLengthNarrowContext :: HasChars a => a -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(realLength)  #212 (line in Coconut source)


realLengthNarrowContext = realLength  #221 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def realLengthWideContext(s: str) -> int:  #224 (line in Coconut source)
    """
    realLengthWideContext :: HasChars a => a -> Int
    -- how many columns s takes up among Chinese, Japanese, or Korean text,
    --  where ambiguous characters are wide
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(_length)(2, s)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(realLengthWideContext)  #224 (line in Coconut source)


def charWidth(c: str) -> int:  #233 (line in Coconut source)
    """
    charWidth :: Char -> Int
    -- how many columns a character adds to those before it
    """  #237 (line in Coconut source)
    return _next(1, _Measured(0, " ", 0), c).width  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(charWidth)  #233 (line in Coconut source)


__all__ = [  #241 (line in Coconut source)
    "isSkinToneModifier",  #242 (line in Coconut source)
    "isEmojiVariation",  #243 (line in Coconut source)
    "isZWJ",  #244 (line in Coconut source)
    "realLength",  #245 (line in Coconut source)
    "realLengthNarrowContext",  #246 (line in Coconut source)
    "realLengthWideContext",  #247 (line in Coconut source)
    "charWidth"]  #248 (line in Coconut source)
