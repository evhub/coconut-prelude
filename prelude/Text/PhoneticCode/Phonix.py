#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaf262d99

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/PhoneticCode/Phonix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.PhoneticCode.Phonix: the Phonix code of a word (the phonetic-code package), which
rewrites how it's spelled before finding its sounds.

    phonix("Knight") == phonix("night") == "N"
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Data.Char import isAlpha  #11 (line in Coconut source)
from prelude.Data.Char import toUpper  #11 (line in Coconut source)
from prelude.Data.List import group  #12 (line in Coconut source)

#: phonixCodes :: Array Char Char -- each letter's digit; ? is for vowels, H, and W
phonixCodes: T.Mapping[str, str] = frozendict(  #15 (line in Coconut source)
    dict.fromkeys(map(chr, range(ord("A"), ord("Z") + 1)), "?")  #16 (line in Coconut source)
    | {  #17 (line in Coconut source)
        c: digit  #18 (line in Coconut source)
        for digit, letters in {  #19 (line in Coconut source)
            "1": "BP",  #20 (line in Coconut source)
            "2": "CGJKQ",  #21 (line in Coconut source)
            "3": "DT",  #22 (line in Coconut source)
            "4": "L",  #23 (line in Coconut source)
            "5": "MN",  #24 (line in Coconut source)
            "6": "R",  #25 (line in Coconut source)
            "7": "FV",  #26 (line in Coconut source)
            "8": "SXZ"  #27 (line in Coconut source)
        }.items()  #28 (line in Coconut source)
        for c in letters})  #29 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #15 (line in Coconut source)

#: phonixRules :: [(String, String)]
#: -- what's replaced, in this order, and with what. ^ and $ are the ends of the word, and
#: --  v is any vowel, c any consonant, and . any letter, which are kept
phonixRules: T.List[(_coconut.typing.Tuple[str, str])] = [  #36 (line in Coconut source)
    ("DG", "G"),  #37 (line in Coconut source)
    ("CO", "KO"),  #38 (line in Coconut source)
    ("CA", "KA"),  #39 (line in Coconut source)
    ("CU", "KU"),  #40 (line in Coconut source)
    ("CY", "SI"),  #41 (line in Coconut source)
    ("CI", "SI"),  #42 (line in Coconut source)
    ("CE", "SE"),  #43 (line in Coconut source)
    ("^CLv", "KL"),  #44 (line in Coconut source)
    ("CK", "K"),  #45 (line in Coconut source)
    ("GC$", "K"),  #46 (line in Coconut source)
    ("JC$", "K"),  #47 (line in Coconut source)
    ("^CRv", "KR"),  #48 (line in Coconut source)
    ("^CHRv", "KR"),  #49 (line in Coconut source)
    ("^WR", "R"),  #50 (line in Coconut source)
    ("NC", "NK"),  #51 (line in Coconut source)
    ("CT", "KT"),  #52 (line in Coconut source)
    ("PH", "F"),  #53 (line in Coconut source)
    ("AA", "AR"),  #54 (line in Coconut source)
    ("SCH", "SH"),  #55 (line in Coconut source)
    ("BTL", "TL"),  #56 (line in Coconut source)
    ("GHT", "T"),  #57 (line in Coconut source)
    ("AUGH", "ARF"),  #58 (line in Coconut source)
    (".LJv", "LD"),  #59 (line in Coconut source)
    ("LOUGH", "LOW"),  #60 (line in Coconut source)
    ("^Q", "KW"),  #61 (line in Coconut source)
    ("^KN", "N"),  #62 (line in Coconut source)
    ("GN$", "N"),  #63 (line in Coconut source)
    ("GHN", "N"),  #64 (line in Coconut source)
    ("GNE$", "N"),  #65 (line in Coconut source)
    ("GHNE", "NE"),  #66 (line in Coconut source)
    ("GNES$", "NS"),  #67 (line in Coconut source)
    ("^GN", "N"),  #68 (line in Coconut source)
    (".GNc", "N"),  #69 (line in Coconut source)
    ("^PS", "S"),  #70 (line in Coconut source)
    ("^PT", "T"),  #71 (line in Coconut source)
    ("^CZ", "C"),  #72 (line in Coconut source)
    ("vWZ.", "Z"),  #73 (line in Coconut source)
    (".CZ.", "CH"),  #74 (line in Coconut source)
    ("LZ", "LSH"),  #75 (line in Coconut source)
    ("RZ", "RSH"),  #76 (line in Coconut source)
    (".Zv", "S"),  #77 (line in Coconut source)
    ("ZZ", "TS"),  #78 (line in Coconut source)
    ("cZ.", "TS"),  #79 (line in Coconut source)
    ("HROUGH", "REW"),  #80 (line in Coconut source)
    ("OUGH", "OF"),  #81 (line in Coconut source)
    ("vQv", "KW"),  #82 (line in Coconut source)
    ("vJv", "Y"),  #83 (line in Coconut source)
    ("^YJv", "Y"),  #84 (line in Coconut source)
    ("^GH", "G"),  #85 (line in Coconut source)
    ("vGH$", "E"),  #86 (line in Coconut source)
    ("^CY", "S"),  #87 (line in Coconut source)
    ("NX", "NKS"),  #88 (line in Coconut source)
    ("^PF", "F"),  #89 (line in Coconut source)
    ("DT$", "T"),  #90 (line in Coconut source)
    ("TL$", "TIL"),  #91 (line in Coconut source)
    ("DL$", "DIL"),  #92 (line in Coconut source)
    ("YTH", "ITH"),  #93 (line in Coconut source)
    ("^TJv", "CH"),  #94 (line in Coconut source)
    ("^TSJv", "CH"),  #95 (line in Coconut source)
    ("^TSv", "T"),  #96 (line in Coconut source)
    ("TCH", "CH"),  #97 (line in Coconut source)
    ("^vWSK", "VSIKE"),  #98 (line in Coconut source)
    ("^PNv", "N"),  #99 (line in Coconut source)
    ("^MNv", "N"),  #100 (line in Coconut source)
    ("vSTL", "SL"),  #101 (line in Coconut source)
    ("TNT$", "ENT"),  #102 (line in Coconut source)
    ("EAUX$", "OH"),  #103 (line in Coconut source)
    ("EXCI", "ECS"),  #104 (line in Coconut source)
    ("X", "ECS"),  #105 (line in Coconut source)
    ("NED$", "ND"),  #106 (line in Coconut source)
    ("JR", "DR"),  #107 (line in Coconut source)
    ("EE$", "EA"),  #108 (line in Coconut source)
    ("ZS", "S"),  #109 (line in Coconut source)
    ("vRc", "AH"),  #110 (line in Coconut source)
    ("vHRc", "AH"),  #111 (line in Coconut source)
    ("vHR$", "AH"),  #112 (line in Coconut source)
    ("RE$", "AR"),  #113 (line in Coconut source)
    ("vR$", "AH"),  #114 (line in Coconut source)
    ("LLE", "LE"),  #115 (line in Coconut source)
    ("cLE$", "ILE"),  #116 (line in Coconut source)
    ("cLES$", "ILES"),  #117 (line in Coconut source)
    ("E$", ""),  #118 (line in Coconut source)
    ("ES$", "S"),  #119 (line in Coconut source)
    ("vSS", "AS"),  #120 (line in Coconut source)
    ("vMB$", "M"),  #121 (line in Coconut source)
    ("MPTS", "MPS"),  #122 (line in Coconut source)
    ("MPS", "MS"),  #123 (line in Coconut source)
    ("MPT", "MT")]  #124 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)

_CLASSES = {  #127 (line in Coconut source)
    "v": "([AEIOU])",  #128 (line in Coconut source)
    "c": "([BCDFGHJKLMNPQRSTVWXYZ])",  #129 (line in Coconut source)
    ".": "([A-Z])"}  #130 (line in Coconut source)


def _pattern(rule: str, replacement: str) -> (_coconut.typing.Tuple[str, str]):  #134 (line in Coconut source)
    """A rule as a regular expression and what replaces a match of it."""  #135 (line in Coconut source)
    _coconut_where_letters_0 = rule.strip("^$")  #140 (line in Coconut source)
    _coconut_where_front_0 = "\\1" if _coconut_where_letters_0[0] in _CLASSES else ""  #141 (line in Coconut source)
    _coconut_where_back_0 = (f"\\{2 if _coconut_where_front_0 else 1}") if _coconut_where_letters_0[-1] in _CLASSES else ""  #142 (line in Coconut source)


    #: phonixRulesPatSubsts :: [(String, String)] -- the rules as regular expressions
    return (  #136 (line in Coconut source)
        "".join([_CLASSES.get(c, c) for c in rule]),  #137 (line in Coconut source)
        _coconut_where_front_0 + replacement + _coconut_where_back_0)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pattern)  #134 (line in Coconut source)


phonixRulesPatSubsts: T.List[(_coconut.typing.Tuple[str, str])] = (  #146 (line in Coconut source)
    (list)(  #149 (line in Coconut source)
    (starmap)(_pattern, phonixRules)))  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

_COMPILED = [(re.compile(pattern), new) for pattern, new in phonixRulesPatSubsts]  #152 (line in Coconut source)


def applyPhonixRules(word: str) -> str:  #155 (line in Coconut source)
    """
    applyPhonixRules :: String -> String
    -- the word's letters in uppercase, spelled as they sound
    """  #159 (line in Coconut source)
    return reduce(  #160 (line in Coconut source)
        lambda text, rule: rule[0].sub(rule[1], text),  #161 (line in Coconut source)
        _COMPILED,  #162 (line in Coconut source)
        "".join((map)(toUpper, (filter)(isAlpha, word))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyPhonixRules)  #155 (line in Coconut source)


if TYPE_CHECKING:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def phonix(word: str) -> str:  #167 (line in Coconut source)
        """
    phonix :: String -> String
    -- the word's first letter (v for any vowel) and its sounds, except the last one
    """  #167 (line in Coconut source)

        letters = applyPhonixRules(word)  #174 (line in Coconut source)
        sounds = [phonixCodes.get(c, "?") for c in letters]  #175 (line in Coconut source)
        start = "0" if not letters else "v" if letters[0] in "AEIOUY" else letters[0]  #176 (line in Coconut source)
        code = start + "".join([_coconut_obj[0] for _coconut_obj in group(sounds)][1:])  #177 (line in Coconut source)
        return code[:-1].replace("?", "")  #178 (line in Coconut source)


else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 word', {"word": 'str', "return": 'str'})  #167 (line in Coconut source)
    def phonix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    phonix :: String -> String
    -- the word's first letter (v for any vowel) and its sounds, except the last one
    """  #167 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("word" in _coconut_match_kwargs)):  #173 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("word")  #173 (line in Coconut source)
                _coconut_match_set_name_word = _coconut_match_temp_0  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                word = _coconut_match_set_name_word  #173 (line in Coconut source)

                letters = applyPhonixRules(word)  #174 (line in Coconut source)
                sounds = [phonixCodes.get(c, "?") for c in letters]  #175 (line in Coconut source)
                start = "0" if not letters else "v" if letters[0] in "AEIOUY" else letters[0]  #176 (line in Coconut source)
                code = start + "".join([_coconut_obj[0] for _coconut_obj in group(sounds)][1:])  #177 (line in Coconut source)
                return _coconut_tail_call_of(code[:-1].replace)("?", "")  #178 (line in Coconut source)



        if _coconut_match_check_0 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def phonix', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




__all__ = [  #181 (line in Coconut source)
    "phonix",  #182 (line in Coconut source)
    "phonixCodes",  #183 (line in Coconut source)
    "phonixRules",  #184 (line in Coconut source)
    "phonixRulesPatSubsts",  #185 (line in Coconut source)
    "applyPhonixRules"]  #186 (line in Coconut source)
