#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd6e19f20

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/System/FilePath/GlobPattern.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.FilePath.GlobPattern: matching the names of files with patterns (the filemanip
package).

    ("src/main.coco" ~~ "src/*.coco") == True
    ("main.py" ~~ "*.(py|coco)") == True

- * is any part of a name (not a path separator), and ** is anything
- ? is any character, [a-z] one of those, and [!a-z] any other
- (a|b) is either of those
- a backslash before one of these makes it an ordinary character

System.FilePath.Glob has another kind of patterns, and finds files with them faster.
namesMatching, which finds files with these, is in System.FilePath.Glob in Haskell too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import os as _os  #17 (line in Coconut source)
import re  #18 (line in Coconut source)

from prelude.base.io import IO  #20 (line in Coconut source)


#: type GlobPattern = String
if TYPE_CHECKING:  #26 (line in Coconut source)
    GlobPattern = _coconut.TypeAliasType("GlobPattern", 'str')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    GlobPattern = _coconut_type_alias('GlobPattern', 'str', _coconut.globals())  #26 (line in Coconut source)


#: -- what separates the parts of a path, in a character class
_SEPARATORS = re.escape(_os.sep + (_os.altsep or ""))  #29 (line in Coconut source)


def _span_class(end: str, pattern: str) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[str], str]):  #32 (line in Coconut source)
    """
    A pattern up to a character, as its characters (one after a backslash stays with it),
    and what's after that.
    """  #36 (line in Coconut source)
    found = re.match(  #37 (line in Coconut source)
        fr"((?:\\.|[^\\{re.escape(end)}])*){re.escape(end)}(.*)", pattern, re.S)  #38 (line in Coconut source)
    if found is None:  #40 (line in Coconut source)
        raise ValueError(f"unterminated character class or group: {pattern}")  #41 (line in Coconut source)
    return (re.findall(r"\\.|[^\\]", found[1], re.S), found[2])  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_span_class)  #32 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def _literal(char: str) -> str:  #45 (line in Coconut source)
    return _coconut_tail_call_of(re.escape)(char[-1])  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_literal)  #45 (line in Coconut source)


if TYPE_CHECKING:  #48 (line in Coconut source)
    def _ranges(chars: _coconut.typing.Sequence[str]) -> str:  #48 (line in Coconut source)
        """The inside of a character class, for a regular expression."""  #48 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((chars,)))  #51 (line in Coconut source)
        if _coconut.isinstance(chars, _coconut.abc.Sequence) and not _coconut.isinstance(chars, (_coconut.str, _coconut.bytes)) and _coconut.len(chars) >= 3 and _coconut.bool():  #51 (line in Coconut source)
            _coconut_case_item_0 = chars[1]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            assert _coconut_case_item_0 == "-"  #51 (line in Coconut source)
            low = chars[0]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            high = chars[2]  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
            _coconut_case_rest_0 = _coconut.list(chars)[3:]  #52 (line in Coconut source)
            return ((f"{_literal(low)}-{_literal(high)}" if low[-1] <= high[-1] else "")  #52 (line in Coconut source)
                + _ranges(_coconut_case_rest_0))  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((chars,)))  #55 (line in Coconut source)
        if _coconut.isinstance(chars, _coconut.abc.Sequence) and not _coconut.isinstance(chars, (_coconut.str, _coconut.bytes)) and _coconut.len(chars) >= 1:  #55 (line in Coconut source)
            c = chars[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            _coconut_case_rest_1 = _coconut.list(chars)[1:]  #55 (line in Coconut source)
            return _literal(c) + _ranges(_coconut_case_rest_1)  #55 (line in Coconut source)
        return ""  #56 (line in Coconut source)


else:  #48 (line in Coconut source)
    @_coconut_match_params('1 chars', {"chars": '_coconut.typing.Sequence[str]', "return": 'str'})  #48 (line in Coconut source)
    def _ranges(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #48 (line in Coconut source)
        """The inside of a character class, for a regular expression."""  #48 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #48 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #48 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #48 (line in Coconut source)
        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if not TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #51 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 3:  #52 (line in Coconut source)
                if _coconut_match_args_len == 1:  #51 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #51 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) >= 3) and (_coconut_match_temp_0[1] == "-"):  #51 (line in Coconut source)
                        _coconut_match_set_name_low = _coconut_match_temp_0[0]  #51 (line in Coconut source)
                        _coconut_match_set_name_high = _coconut_match_temp_0[2]  #51 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut.list(_coconut_match_temp_0)[3:]  #51 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    low = _coconut_match_set_name_low  #51 (line in Coconut source)
                    high = _coconut_match_set_name_high  #51 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #51 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #51 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([low, "-", high] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #51 (line in Coconut source)

                    return ((f"{_literal(low)}-{_literal(high)}" if low[-1] <= high[-1] else "")  #52 (line in Coconut source)
                        + _ranges(rest))  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 >= 1:  #55 (line in Coconut source)
                if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #55 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) >= 1):  #55 (line in Coconut source)
                        _coconut_match_set_name_c = _coconut_match_temp_2[0]  #55 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.list(_coconut_match_temp_2)[1:]  #55 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_3  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    c = _coconut_match_set_name_c  #55 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #55 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([c] + rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    return _literal(c) + _ranges(rest)  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return ""  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #48 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ranges', _coconut_match_args, _coconut_match_kwargs)  #48 (line in Coconut source)




def _char_class(chars: _coconut.typing.Sequence[str]) -> str:  #59 (line in Coconut source)
    """A character class. An empty one matches nothing, and one that excludes nothing, anything."""  #60 (line in Coconut source)
    _coconut_where_excluded_0 = list(chars[:1]) == ["!",]  #68 (line in Coconut source)
    _coconut_where_inside_0 = _ranges(list(chars[1:] if _coconut_where_excluded_0 else chars))  #69 (line in Coconut source)


    return (  #61 (line in Coconut source)
        (f"[^{_coconut_where_inside_0}]" if _coconut_where_inside_0 else "(?s:.)")  #62 (line in Coconut source)
        if  #63 (line in Coconut source)
        _coconut_where_excluded_0 else f"[{_coconut_where_inside_0}]"  #64 (line in Coconut source)
        if  #65 (line in Coconut source)
        _coconut_where_inside_0 else "(?!)")  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_char_class)  #59 (line in Coconut source)


def _group(chars: _coconut.typing.Sequence[str]) -> str:  #72 (line in Coconut source)
    """A group of alternatives."""  #73 (line in Coconut source)
    _coconut_where_options_0 = "".join(["|" if c == "|" else _literal(c) for c in chars])  #75 (line in Coconut source)


    return f"(?:{_coconut_where_options_0})"  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #72 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    def _regex(pattern: str) -> str:  #78 (line in Coconut source)
        """A pattern as a regular expression."""  #78 (line in Coconut source)

        if pattern == "":  #81 (line in Coconut source)
            return ""  #81 (line in Coconut source)
        _coconut_case_item_1 = pattern  #82 (line in Coconut source)
        if _coconut.bool():  #82 (line in Coconut source)
            _coconut_case_rest_2 = _coconut_sentinel  #82 (line in Coconut source)
            return "(?s:.*)" + _regex(_coconut_case_rest_2)  #82 (line in Coconut source)
        _coconut_case_item_2 = pattern  #83 (line in Coconut source)
        if _coconut.bool():  #83 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_sentinel  #83 (line in Coconut source)
            return f"[^{_SEPARATORS}]*" + _regex(_coconut_case_rest_3)  #83 (line in Coconut source)
        _coconut_case_item_3 = pattern  #84 (line in Coconut source)
        if _coconut.bool():  #84 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_sentinel  #84 (line in Coconut source)
            return "(?s:.)" + _regex(_coconut_case_rest_4)  #84 (line in Coconut source)
        _coconut_case_item_4 = pattern  #85 (line in Coconut source)
        if _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_rest_5 = _coconut_sentinel  #85 (line in Coconut source)
            _coconut_case_chars_0, _coconut_case_after_0 = _span_class("]", _coconut_case_rest_5)  #86 (line in Coconut source)
            return _char_class(_coconut_case_chars_0) + _regex(_coconut_case_after_0)  #87 (line in Coconut source)
        _coconut_case_item_5 = pattern  #88 (line in Coconut source)
        if _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_rest_6 = _coconut_sentinel  #88 (line in Coconut source)
            _coconut_case_chars_1, _coconut_case_after_1 = _span_class(")", _coconut_case_rest_6)  #89 (line in Coconut source)
            return _group(_coconut_case_chars_1) + _regex(_coconut_case_after_1)  #90 (line in Coconut source)
        if pattern == "\\":  #91 (line in Coconut source)
            raise ValueError("glob: unterminated escape")  #92 (line in Coconut source)
        _coconut_case_item_6 = pattern  #93 (line in Coconut source)
        if _coconut.bool():  #93 (line in Coconut source)
            _coconut_case_rest_7 = _coconut_sentinel  #93 (line in Coconut source)
            return re.escape(_coconut_case_rest_7[0]) + _regex(_coconut_case_rest_7[1:])  #93 (line in Coconut source)
        return re.escape(pattern[0]) + _regex(pattern[1:])  #94 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_match_params('0 pattern', {"pattern": 'str', "return": 'str'})  #78 (line in Coconut source)
    def _regex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """A pattern as a regular expression."""  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                if _coconut_match_args[0] == "":  #81 (line in Coconut source)
                    if not _coconut_match_kwargs:  #81 (line in Coconut source)
                        _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)

                return ""  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 2) and (_coconut_match_args[0].startswith("**")):  #82 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0][2:]  #82 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_4  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #82 (line in Coconut source)

                return "(?s:.*)" + _regex(rest)  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            if _coconut_match_args_len == 1:  #83 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("*")):  #83 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0][1:]  #83 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_5  #83 (line in Coconut source)
                    if not _coconut_match_kwargs:  #83 (line in Coconut source)
                        _coconut_match_check_1 = True  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #83 (line in Coconut source)

                return f"[^{_SEPARATORS}]*" + _regex(rest)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("?")):  #84 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0][1:]  #84 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_6  #84 (line in Coconut source)
                    if not _coconut_match_kwargs:  #84 (line in Coconut source)
                        _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #84 (line in Coconut source)

                return "(?s:.)" + _regex(rest)  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("[")):  #85 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0][1:]  #85 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_7  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #85 (line in Coconut source)

                chars, after = _span_class("]", rest)  #86 (line in Coconut source)
                return _char_class(chars) + _regex(after)  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("(")):  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0][1:]  #88 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_8  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #88 (line in Coconut source)

                chars, after = _span_class(")", rest)  #89 (line in Coconut source)
                return _group(chars) + _regex(after)  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                if _coconut_match_args[0] == "\\":  #91 (line in Coconut source)
                    if not _coconut_match_kwargs:  #91 (line in Coconut source)
                        _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)

                raise ValueError("glob: unterminated escape")  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1:  #93 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_args[0], _coconut.str)) and (_coconut.len(_coconut_match_args[0]) >= 1) and (_coconut_match_args[0].startswith("\\")):  #93 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0][1:]  #93 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_9  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #93 (line in Coconut source)

                return re.escape(rest[0]) + _regex(rest[1:])  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pattern" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pattern")  #94 (line in Coconut source)
                _coconut_match_set_name_pattern = _coconut_match_temp_10  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                pattern = _coconut_match_set_name_pattern  #94 (line in Coconut source)

                return re.escape(pattern[0]) + _regex(pattern[1:])  #94 (line in Coconut source)



        if _coconut_match_check_1 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _regex', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




@memoize(256)  #97 (line in Coconut source)
@_coconut_tco  #98 (line in Coconut source)
@_coconut_lazy_annotated  #98 (line in Coconut source)
def _compiled(pattern: str) -> re.Pattern[str]:  #98 (line in Coconut source)
    return _coconut_tail_call_of(re.compile)(_regex(pattern))  #98 (line in Coconut source)



def _coconut_op_U7e_U7e(path: str, pattern: GlobPattern) -> bool:  #101 (line in Coconut source)
    """
    (~~) :: FilePath -> GlobPattern -> Bool
    -- whether a path matches a pattern
    """  #105 (line in Coconut source)
    return _compiled(pattern).fullmatch(path) is not None  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U7e_U7e)  #101 (line in Coconut source)


def _coconut_op_U2f_U7e(path: str, pattern: GlobPattern) -> bool:  #109 (line in Coconut source)
    """
    (/~) :: FilePath -> GlobPattern -> Bool
    -- whether it doesn't
    """  #113 (line in Coconut source)
    return not ((_coconut_op_U7e_U7e)(path, pattern))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_op_U2f_U7e)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def namesMatching(pattern: str) -> IO[_coconut.typing.Sequence[str]]:  #117 (line in Coconut source)
    """
    namesMatching :: String -> IO [FilePath]
    -- the files and directories whose paths match a pattern, one part of the path at a
    --  time. Hidden ones are only found by a part that starts with a dot
    """  #122 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _names_matching(pattern))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(namesMatching)  #117 (line in Coconut source)


def _is_pattern(text: str) -> bool:  #126 (line in Coconut source)
    return any((c in text for c in "[*?"))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_pattern)  #126 (line in Coconut source)


def _names_matching(pattern: str) -> _coconut.typing.Sequence[str]:  #129 (line in Coconut source)
    if not _is_pattern(pattern):  #130 (line in Coconut source)
        return [pattern,] if _os.path.exists(pattern) else []  #131 (line in Coconut source)
    parent, name = _os.path.split(pattern)  #132 (line in Coconut source)
    parents = _names_matching(parent) if _is_pattern(parent) else [parent,]  #133 (line in Coconut source)
    return [  #134 (line in Coconut source)
        _os.path.join(found, child)  #135 (line in Coconut source)
        for found in parents  #136 (line in Coconut source)
        for child in (  #137 (line in Coconut source)
            _matches_in(found, name) if _is_pattern(name) else _plain_in(found, name))]  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names_matching)  #129 (line in Coconut source)


def _matches_in(directory: str, pattern: str) -> _coconut.typing.Sequence[str]:  #143 (line in Coconut source)
    _coconut_where_names_0 = (  #149 (line in Coconut source)
        safe_call(_os.listdir, directory or ".").expect_error(OSError).result_or([]))  #150 (line in Coconut source)


    return [  #144 (line in Coconut source)
        name  #145 (line in Coconut source)
        for name in sorted(_coconut_where_names_0)  #146 (line in Coconut source)
        if name.startswith(".") == pattern.startswith(".") and ((_coconut_op_U7e_U7e)(name, pattern))]  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matches_in)  #143 (line in Coconut source)


def _plain_in(directory: str, name: str) -> _coconut.typing.Sequence[str]:  #154 (line in Coconut source)
    return [name,] if _os.path.exists(_os.path.join(directory, name)) else []  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain_in)  #154 (line in Coconut source)


__all__ = ["GlobPattern", "_coconut_op_U7e_U7e", "_coconut_op_U2f_U7e", "namesMatching"]  #158 (line in Coconut source)
