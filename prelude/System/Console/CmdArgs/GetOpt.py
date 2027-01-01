#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0cb2ab7

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/Console/CmdArgs/GetOpt.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Console.CmdArgs.GetOpt (from the cmdargs package): the options of
System.Console.GetOpt, parsed by CmdArgs.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from prelude.base.types import Either  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Left  #6 (line in Coconut source)
from prelude.base.types import Right  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.List import lines  #7 (line in Coconut source)
from prelude.Data.List import unlines  #7 (line in Coconut source)
from prelude.base.show import show  #8 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Process import process  #9 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Flag  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import Mode  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagArg  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagNone  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagOpt  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import flagReq  #10 (line in Coconut source)
from prelude.System.Console.CmdArgs.Explicit.Type import mode  #10 (line in Coconut source)
from prelude.System.Console.GetOpt import ArgDescr  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import ArgOrder  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import OptArg  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import Permute  #19 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #19 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #29 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    _Found = _coconut.TypeAliasType("_Found", '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_0], _coconut.typing.Sequence[str]])', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    _Found = _coconut_type_alias('_Found', '(_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_0], _coconut.typing.Sequence[str]])', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #29 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #32 (line in Coconut source)

@_coconut_tco  #35 (line in Coconut source)
def usageInfo(header: str, options: _coconut.typing.Sequence[Option[_coconut_typevar_A_1]]) -> str:  #32 (line in Coconut source)
    """
    usageInfo :: String -> [OptDescr a] -> String
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(unlines)([header, *lines(show(convert("", options)))[2:]])  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(usageInfo)  #32 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #39 (line in Coconut source)

def getOpt(  #39 (line in Coconut source)
    order: ArgOrder[_coconut_typevar_A_2],  #40 (line in Coconut source)
    options: _coconut.typing.Sequence[Option[_coconut_typevar_A_2]],  #41 (line in Coconut source)
    args: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_2],  #42 (line in Coconut source)
    _coconut.typing.Sequence[str], _coconut.typing.Sequence[str]]):  #43 (line in Coconut source)
    """
    getOpt :: ArgOrder a -> [OptDescr a] -> [String] -> ([a], [String], [String])
    -- (flags and other arguments can always be in any order: Permute)
    """  #47 (line in Coconut source)
    _coconut_case_match_to_0 = process(convert("", options), args)  #48 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #49 (line in Coconut source)
        _coconut_match_set_name_message = _coconut.unmatched  #49 (line in Coconut source)
        message = _coconut.unmatched  #49 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #49 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #49 (line in Coconut source)
            _coconut_match_set_name_message = _coconut_match_temp_0[0]  #49 (line in Coconut source)
            _coconut_case_match_check_0 = True  #49 (line in Coconut source)
    if _coconut_case_match_check_0:  #49 (line in Coconut source)
        message = _coconut_match_set_name_message  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #49 (line in Coconut source)
        return ([], [], [message,])  #49 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #50 (line in Coconut source)
        if TYPE_CHECKING:  #50 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #50 (line in Coconut source)
            _coconut_match_set_name_flags = _coconut.unmatched  #50 (line in Coconut source)
            _coconut_match_set_name_others = _coconut.unmatched  #50 (line in Coconut source)
            flags = _coconut.unmatched  #50 (line in Coconut source)
            others = _coconut.unmatched  #50 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #50 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #50 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #50 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #50 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #50 (line in Coconut source)
                    _coconut_match_set_name_flags = _coconut_match_temp_2[0]  #50 (line in Coconut source)
                    _coconut_match_set_name_others = _coconut_match_temp_2[1]  #50 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #50 (line in Coconut source)
        if _coconut_case_match_check_0:  #50 (line in Coconut source)
            flags = _coconut_match_set_name_flags  #50 (line in Coconut source)
            others = _coconut_match_set_name_others  #50 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #50 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right((flags, others))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #50 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #50 (line in Coconut source)
            return (flags, others, [])  #50 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #48 (line in Coconut source)
        if TYPE_CHECKING:  #48 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #48 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #48 (line in Coconut source)
                _coconut.match_already_handled()  #48 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #48 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #48 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #48 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #48 (line in Coconut source)
                    _coconut.match_already_handled()  #48 (line in Coconut source)
                else:  #48 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #48 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #48 (line in Coconut source)
            else:  #48 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #48 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #48 (line in Coconut source)

    raise _coconut_MatchError('match process(convert("", options), args):', _coconut_case_match_to_0)  #48 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOpt)  #39 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #53 (line in Coconut source)

def getOpt_(  #53 (line in Coconut source)
    order: ArgOrder[_coconut_typevar_A_3],  #54 (line in Coconut source)
    options: _coconut.typing.Sequence[Option[_coconut_typevar_A_3]],  #55 (line in Coconut source)
    args: _coconut.typing.Sequence[str]) -> (_coconut.typing.Tuple[_coconut.typing.Sequence[_coconut_typevar_A_3],  #56 (line in Coconut source)
    _coconut.typing.Sequence[str], _coconut.typing.Sequence[str], _coconut.typing.Sequence[str]]):  #57 (line in Coconut source)
    """
    getOpt' :: ArgOrder a -> [OptDescr a] -> [String] -> ([a], [String], [String], [String])
    """  #60 (line in Coconut source)
    _coconut_where_flags_0, _coconut_where_others_0, _coconut_where_errors_0 = getOpt(order, options, args)  #62 (line in Coconut source)


    return (_coconut_where_flags_0, _coconut_where_others_0, [], _coconut_where_errors_0)  #61 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getOpt_)  #53 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #65 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def convert(help_: str, options: _coconut.typing.Sequence[Option[_coconut_typevar_A_4]]) -> Mode[_Found[_coconut_typevar_A_4]]:  #65 (line in Coconut source)
    """
    convert :: String -> [OptDescr a] -> Mode ([a], [String])
    -- given the program's description
    """  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _coconut_where_other_0(s: str, found: _Found[_coconut_typevar_A_4]) -> Either[str, _Found[_coconut_typevar_A_4]]:  #73 (line in Coconut source)
        flags, others = found  #74 (line in Coconut source)
        return _coconut_tail_call_of(Right)((flags, [*others, s]))  #75 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_other_0, None, lambda: {"str": lambda: str, "_Found": lambda: _Found, "_coconut_typevar_A_4": lambda: _coconut_typevar_A_4, "Either": lambda: Either})  #73 (line in Coconut source)


    return _coconut_tail_call_of(mode)(  #70 (line in Coconut source)
        "program", ([], []), help_, flagArg(_coconut_where_other_0, "ARG"), [*map(_converted, options),])  #71 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #65 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #78 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def _converted(option: Option[_coconut_typevar_A_5]) -> Flag[_Found[_coconut_typevar_A_5]]:  #78 (line in Coconut source)
    _coconut_where_names_0 = [*option.short, *option.long]  #91 (line in Coconut source)
    _coconut_where_about_0 = option.description  #92 (line in Coconut source)

    def _coconut_where_added_0(found: _Found[_coconut_typevar_A_5], x: _coconut_typevar_A_5) -> _Found[_coconut_typevar_A_5]:  #94 (line in Coconut source)
        flags, others = found  #95 (line in Coconut source)
        return ([*flags, x], others)  #96 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_added_0, None, lambda: {"_Found": lambda: _Found, "_coconut_typevar_A_5": lambda: _coconut_typevar_A_5})  #94 (line in Coconut source)


    _coconut_case_match_to_1 = option.argDescr  #79 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #80 (line in Coconut source)
    if TYPE_CHECKING:  #80 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #80 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #80 (line in Coconut source)
        _coconut_case_x_0 = _coconut.unmatched  #80 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, NoArg if TYPE_CHECKING or _coconut_type(NoArg) is _coconut_type else _coconut_checkable(NoArg)):  #80 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, NoArg, 'NoArg', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #80 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #80 (line in Coconut source)
            _coconut_case_match_check_1 = True  #80 (line in Coconut source)
    if _coconut_case_match_check_1:  #80 (line in Coconut source)
        _coconut_case_x_0 = _coconut_match_set_name_x  #80 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #80 (line in Coconut source)
        return _coconut_tail_call_of(flagNone)(_coconut_where_names_0, lambda found: _coconut_where_added_0(found, _coconut_case_x_0), _coconut_where_about_0)  #80 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING:  #81 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #81 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #81 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #81 (line in Coconut source)
            func = _coconut.unmatched  #81 (line in Coconut source)
            kind = _coconut.unmatched  #81 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, ReqArg if TYPE_CHECKING or _coconut_type(ReqArg) is _coconut_type else _coconut_checkable(ReqArg)):  #81 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, ReqArg, 'ReqArg', 2)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #81 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_4[0]  #81 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_4[1]  #81 (line in Coconut source)
                _coconut_case_match_check_1 = True  #81 (line in Coconut source)
        if _coconut_case_match_check_1:  #81 (line in Coconut source)
            func = _coconut_match_set_name_func  #81 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #81 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #81 (line in Coconut source)
            return _coconut_tail_call_of(flagReq)(_coconut_where_names_0, lambda s, found: Right(_coconut_where_added_0(found, func(s))), kind, _coconut_where_about_0)  #82 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #83 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #83 (line in Coconut source)
            _coconut_match_set_name_kind = _coconut.unmatched  #83 (line in Coconut source)
            func = _coconut.unmatched  #83 (line in Coconut source)
            kind = _coconut.unmatched  #83 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, OptArg if TYPE_CHECKING or _coconut_type(OptArg) is _coconut_type else _coconut_checkable(OptArg)):  #83 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, OptArg, 'OptArg', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
            if _coconut_match_temp_5 is not None:  #83 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_5[0]  #83 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_5[1]  #83 (line in Coconut source)
                _coconut_case_match_check_1 = True  #83 (line in Coconut source)
        if _coconut_case_match_check_1:  #83 (line in Coconut source)
            func = _coconut_match_set_name_func  #83 (line in Coconut source)
            kind = _coconut_match_set_name_kind  #83 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #83 (line in Coconut source)
            return _coconut_tail_call_of(flagOpt)(  #83 (line in Coconut source)
                "",  #84 (line in Coconut source)
                _coconut_where_names_0, lambda s, found: Right(_coconut_where_added_0(found, func(Just(s) if s else nothing))),  #86 (line in Coconut source)
                kind, _coconut_where_about_0)  #87 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING:  #79 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(NoArg, 1)[0] or NoArg) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(ReqArg, 2)[0] or ReqArg) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(OptArg, 2)[0] or OptArg):  #79 (line in Coconut source)
                _coconut.match_already_handled()  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #79 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #79 (line in Coconut source)

    raise _coconut_MatchError('match option.argDescr:', _coconut_case_match_to_1)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #78 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "convert",  #100 (line in Coconut source)
    "getOpt",  #101 (line in Coconut source)
    "getOpt_",  #102 (line in Coconut source)
    "usageInfo",  #103 (line in Coconut source)
    "ArgOrder",  #104 (line in Coconut source)
    "Permute",  #105 (line in Coconut source)
    "Option",  #106 (line in Coconut source)
    "ArgDescr",  #107 (line in Coconut source)
    "NoArg",  #108 (line in Coconut source)
    "ReqArg",  #109 (line in Coconut source)
    "OptArg"]  #110 (line in Coconut source)
