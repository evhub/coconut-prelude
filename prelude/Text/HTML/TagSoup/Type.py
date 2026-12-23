#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x46b20905

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../../prelude-source/Text/HTML/TagSoup/Type.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.HTML.TagSoup.Type (from the tagsoup package): the tags that a page is a list of.

The text of a tag is a str, or bytes if the page was.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import error  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.util import deriving  #11 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #14 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    Attribute = _coconut.TypeAliasType("Attribute", '(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S_0])', type_params=(_coconut_typevar_S_0,))  # type: _coconut.typing.TypeAlias  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    Attribute = _coconut_type_alias('Attribute', '(_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_S_0])', _coconut.globals(), None, None, (_coconut_typevar_S_0,))  #14 (line in Coconut source)

if TYPE_CHECKING:  #15 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'int')  # type: _coconut.typing.TypeAlias  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'int', _coconut.globals())  #15 (line in Coconut source)

if TYPE_CHECKING:  #16 (line in Coconut source)
    Column = _coconut.TypeAliasType("Column", 'int')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Column = _coconut_type_alias('Column', 'int', _coconut.globals())  #16 (line in Coconut source)



_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Tag: 'Tag[_coconut.typing.Any]'  #19 (line in Coconut source)
class _coconut_union_Tag(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_S_1]):  #19 (line in Coconut source)
    """
    data Tag str = TagOpen str [Attribute str] | TagClose str | TagText str
                 | TagComment str | TagWarning str | TagPosition Row Column
    -- a warning is about something wrong in the page, and a position is
    --  where the next tag is; those only come if a ParseOptions asks
    """  #25 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Tag[_coconut.typing.Any]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Tag[_coconut.typing.Any]]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('TagOpen', 'TagClose', 'TagText', 'TagComment', 'TagWarning', 'TagPosition')  #19 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[TagOpen[_coconut_typevar_S_1], TagClose[_coconut_typevar_S_1], TagText[_coconut_typevar_S_1], TagComment[_coconut_typevar_S_1], TagWarning[_coconut_typevar_S_1], TagPosition[_coconut_typevar_S_1]], func: _coconut.typing.Callable[[_coconut_typevar_S_1], _coconut_typevar_R_0]) -> Tag[_coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: _coconut.typing.Union[TagOpen[_coconut_typevar_S_1], TagClose[_coconut_typevar_S_1], TagText[_coconut_typevar_S_1], TagComment[_coconut_typevar_S_1], TagWarning[_coconut_typevar_S_1], TagPosition[_coconut_typevar_S_1]], func: _coconut.typing.Callable[[_coconut_typevar_S_1], _coconut_typevar_R_0]) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)
            if _coconut.isinstance(self, TagOpen) or _coconut.isinstance(self, TagPosition) or _coconut.isinstance(self, TagClose) or _coconut.isinstance(self, TagText) or _coconut.isinstance(self, TagComment) or _coconut.isinstance(self, TagWarning):  #34 (line in Coconut source)
                pass  #34 (line in Coconut source)
            else:  #34 (line in Coconut source)
                _coconut.match_must_be_total(self)  #34 (line in Coconut source)

    else:  #34 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #34 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #34 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #34 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #34 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #34 (line in Coconut source)
            if TYPE_CHECKING:  #34 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #34 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #34 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #34 (line in Coconut source)
            if not _coconut_match_check_0:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_sentinel  #36 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #36 (line in Coconut source)
                    name = _coconut_sentinel  #36 (line in Coconut source)
                    attributes = _coconut_sentinel  #36 (line in Coconut source)
                    func = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, TagOpen):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is TagOpen and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, TagOpen, 'TagOpen', 2)  #36 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_2[0]  #36 (line in Coconut source)
                            _coconut_match_set_name_attributes = _coconut_match_temp_2[1]  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    name = _coconut_match_set_name_name  #36 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #36 (line in Coconut source)
                    func = _coconut_match_set_name_func  #36 (line in Coconut source)

                    return TagOpen(func(name), [(func(key), func(value)) for key, value in attributes])  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    _coconut_match_set_name_row = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_set_name_column = _coconut_sentinel  #38 (line in Coconut source)
                    row = _coconut_sentinel  #38 (line in Coconut source)
                    column = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2:  #38 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #38 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, TagPosition):  #38 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is TagPosition and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, TagPosition, 'TagPosition', 2)  #38 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #38 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_4[0]  #38 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_4[1]  #38 (line in Coconut source)
                            if not _coconut_match_kwargs:  #38 (line in Coconut source)
                                _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    row = _coconut_match_set_name_row  #38 (line in Coconut source)
                    column = _coconut_match_set_name_column  #38 (line in Coconut source)

                    return TagPosition(row, column)  #38 (line in Coconut source)

            if not _coconut_match_check_0:  #39 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #39 (line in Coconut source)
                if TYPE_CHECKING:  #39 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #39 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #39 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #39 (line in Coconut source)
                    name = _coconut_sentinel  #39 (line in Coconut source)
                    func = _coconut_sentinel  #39 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #39 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #39 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #39 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, TagClose):  #39 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is TagClose and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, TagClose, 'TagClose', 1)  #39 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6  #39 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #39 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_7[0]  #39 (line in Coconut source)
                            if not _coconut_match_kwargs:  #39 (line in Coconut source)
                                _coconut_match_check_0 = True  #39 (line in Coconut source)
                if _coconut_match_check_0:  #39 (line in Coconut source)
                    name = _coconut_match_set_name_name  #39 (line in Coconut source)
                    func = _coconut_match_set_name_func  #39 (line in Coconut source)

                    return TagClose(func(name))  #39 (line in Coconut source)

            if not _coconut_match_check_0:  #40 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #40 (line in Coconut source)
                if TYPE_CHECKING:  #40 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #40 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #40 (line in Coconut source)
                    text = _coconut_sentinel  #40 (line in Coconut source)
                    func = _coconut_sentinel  #40 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #40 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0]  #40 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #40 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, TagText):  #40 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is TagText and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, TagText, 'TagText', 1)  #40 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_9  #40 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #40 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_10[0]  #40 (line in Coconut source)
                            if not _coconut_match_kwargs:  #40 (line in Coconut source)
                                _coconut_match_check_0 = True  #40 (line in Coconut source)
                if _coconut_match_check_0:  #40 (line in Coconut source)
                    text = _coconut_match_set_name_text  #40 (line in Coconut source)
                    func = _coconut_match_set_name_func  #40 (line in Coconut source)

                    return TagText(func(text))  #40 (line in Coconut source)

            if not _coconut_match_check_0:  #41 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #41 (line in Coconut source)
                if TYPE_CHECKING:  #41 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #41 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #41 (line in Coconut source)
                    text = _coconut_sentinel  #41 (line in Coconut source)
                    func = _coconut_sentinel  #41 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #41 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0]  #41 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_11, TagComment):  #41 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is TagComment and _coconut.len(_coconut_match_temp_11) == 1 else _coconut_match_data_fields(_coconut_match_temp_11, TagComment, 'TagComment', 1)  #41 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_12  #41 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #41 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_13[0]  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_0 = True  #41 (line in Coconut source)
                if _coconut_match_check_0:  #41 (line in Coconut source)
                    text = _coconut_match_set_name_text  #41 (line in Coconut source)
                    func = _coconut_match_set_name_func  #41 (line in Coconut source)

                    return TagComment(func(text))  #41 (line in Coconut source)

            if not _coconut_match_check_0:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_sentinel  #42 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #42 (line in Coconut source)
                    text = _coconut_sentinel  #42 (line in Coconut source)
                    func = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, TagWarning):  #42 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is TagWarning and _coconut.len(_coconut_match_temp_14) == 1 else _coconut_match_data_fields(_coconut_match_temp_14, TagWarning, 'TagWarning', 1)  #42 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_15  #42 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #42 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_16[0]  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_0 = True  #42 (line in Coconut source)
                if _coconut_match_check_0:  #42 (line in Coconut source)
                    text = _coconut_match_set_name_text  #42 (line in Coconut source)
                    func = _coconut_match_set_name_func  #42 (line in Coconut source)

                    return TagWarning(func(text))  #42 (line in Coconut source)



            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[R]:', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #19 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Tag'))(_coconut_union_Tag)  #19 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_TagOpen(_coconut.typing.Tuple['_coconut_typevar_S_1', '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #26 (line in Coconut source)
        __match_args__ = ('name', 'attributes')  #26 (line in Coconut source)
        def __new__(cls, name: '_coconut_typevar_S_1', attributes: '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def name(self) -> '_coconut_typevar_S_1':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def attributes(self) -> '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_TagOpen(_coconut.typing.NamedTuple("TagOpen", [("name", '_coconut_typevar_S_1'), ("attributes", '_coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class TagOpen(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagOpen[_coconut_typevar_S_1], _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('name', 'attributes')  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        name: _coconut_typevar_S_1  #26 (line in Coconut source)
        attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes,) = _coconut.data_field_getters(2)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)
    def __new__(cls, name: _coconut_typevar_S_1, attributes: _coconut.typing.Sequence[Attribute[_coconut_typevar_S_1]]=()):  #26 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, attributes))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #26 (line in Coconut source)
        _field_defaults = {"attributes": __new__.__defaults__[0]}  #26 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes'))  #26 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    class _coconut_data_fields_TagClose(_coconut.typing.Tuple['_coconut_typevar_S_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #27 (line in Coconut source)
        __match_args__ = ('name',)  #27 (line in Coconut source)
        def __new__(cls, name: '_coconut_typevar_S_1'):  #27 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #27 (line in Coconut source)
        @_coconut.property  #27 (line in Coconut source)
        def name(self) -> '_coconut_typevar_S_1':  #27 (line in Coconut source)
            raise _coconut.NotImplementedError()  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    class _coconut_data_fields_TagClose(_coconut.typing.NamedTuple("TagClose", [("name", '_coconut_typevar_S_1')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #27 (line in Coconut source)
        __slots__ = ()  #27 (line in Coconut source)
class TagClose(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagClose[_coconut_typevar_S_1], _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('name',)  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        name: _coconut_typevar_S_1  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #27 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_TagText(_coconut.typing.Tuple['_coconut_typevar_S_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #28 (line in Coconut source)
        __match_args__ = ('text',)  #28 (line in Coconut source)
        def __new__(cls, text: '_coconut_typevar_S_1'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def text(self) -> '_coconut_typevar_S_1':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_TagText(_coconut.typing.NamedTuple("TagText", [("text", '_coconut_typevar_S_1')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class TagText(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagText[_coconut_typevar_S_1], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('text',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        text: _coconut_typevar_S_1  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_TagComment(_coconut.typing.Tuple['_coconut_typevar_S_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #29 (line in Coconut source)
        __match_args__ = ('text',)  #29 (line in Coconut source)
        def __new__(cls, text: '_coconut_typevar_S_1'):  #29 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def text(self) -> '_coconut_typevar_S_1':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_TagComment(_coconut.typing.NamedTuple("TagComment", [("text", '_coconut_typevar_S_1')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class TagComment(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagComment[_coconut_typevar_S_1], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('text',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        text: _coconut_typevar_S_1  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_TagWarning(_coconut.typing.Tuple['_coconut_typevar_S_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #30 (line in Coconut source)
        __match_args__ = ('text',)  #30 (line in Coconut source)
        def __new__(cls, text: '_coconut_typevar_S_1'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def text(self) -> '_coconut_typevar_S_1':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_TagWarning(_coconut.typing.NamedTuple("TagWarning", [("text", '_coconut_typevar_S_1')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class TagWarning(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagWarning[_coconut_typevar_S_1], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('text',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        text: _coconut_typevar_S_1  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_TagPosition(_coconut.typing.Tuple['Row', 'Column'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_S_1]):  #31 (line in Coconut source)
        __match_args__ = ('row', 'column')  #31 (line in Coconut source)
        def __new__(cls, row: 'Row', column: 'Column') -> 'TagPosition[_coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def row(self) -> 'Row':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def column(self) -> 'Column':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_TagPosition(_coconut.typing.NamedTuple("TagPosition", [("row", 'Row'), ("column", 'Column')]), _coconut.typing.Generic[_coconut_typevar_S_1]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class TagPosition(_coconut_union_Tag[_coconut_typevar_S_1], _coconut_data_fields_TagPosition[_coconut_typevar_S_1], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('row', 'column')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        row: Row  #31 (line in Coconut source)
        column: Column  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, column,) = _coconut.data_field_getters(2)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'column'))  #31 (line in Coconut source)

if TYPE_CHECKING:  #19 (line in Coconut source)
    Tag = _coconut.typing.Union[TagOpen[_coconut_typevar_S_1], TagClose[_coconut_typevar_S_1], TagText[_coconut_typevar_S_1], TagComment[_coconut_typevar_S_1], TagWarning[_coconut_typevar_S_1], TagPosition[_coconut_typevar_S_1]]  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Tag.__union_variants__ = (TagOpen, TagClose, TagText, TagComment, TagWarning, TagPosition)  #19 (line in Coconut source)
    _coconut_union_Tag.__union__ = _coconut_union_Tag  #19 (line in Coconut source)
    Tag = _coconut_union_Tag  #19 (line in Coconut source)

deriving("Ord", "Read")(Tag)  #45 (line in Coconut source)


class Position(_coconut.typing.NamedTuple("Position", [("row", 'Row'), ("column", 'Column')])):  #48 (line in Coconut source)
    """
    data Position = Position Row Column
    -- a place in a page, whose first is Position(1, 1)
    """  #52 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('row', 'column')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        row: Row  #48 (line in Coconut source)
        column: Column  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (row, column,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('row', 'column'))  #48 (line in Coconut source)

nullPosition = Position(1, 1)  #55 (line in Coconut source)


if TYPE_CHECKING:  #58 (line in Coconut source)
    def positionChar(position: Position, char: str) -> Position:  #58 (line in Coconut source)
        """
    positionChar :: Position -> Char -> Position
    -- where the character after this one is
    """  #58 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #58 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(position: Position, char: str) -> None:  #58 (line in Coconut source)
        if _coconut.isinstance(position, Position):  #58 (line in Coconut source)
            pass  #58 (line in Coconut source)
        else:  #58 (line in Coconut source)
            _coconut.match_must_be_total(position)  #58 (line in Coconut source)

else:  #58 (line in Coconut source)
    @_coconut_match_params('2 position, char', {"position": 'Position', "char": 'str', "return": 'Position'})  #58 (line in Coconut source)
    def positionChar(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
        """
    positionChar :: Position -> Char -> Position
    -- where the character after this one is
    """  #58 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #58 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)

        if TYPE_CHECKING:  #58 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #58 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_sentinel  #64 (line in Coconut source)
                row = _coconut_sentinel  #64 (line in Coconut source)
            if _coconut_match_args_len == 2:  #64 (line in Coconut source)
                if _coconut_match_args[1] == "\n":  #64 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_17, Position):  #64 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is Position and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, Position, 'Position', 2)  #64 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_18[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                row = _coconut_match_set_name_row  #64 (line in Coconut source)

                return Position(row + 1, 1)  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #65 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_sentinel  #65 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_sentinel  #65 (line in Coconut source)
                row = _coconut_sentinel  #65 (line in Coconut source)
                column = _coconut_sentinel  #65 (line in Coconut source)
            if _coconut_match_args_len == 2:  #65 (line in Coconut source)
                if _coconut_match_args[1] == "\t":  #65 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #65 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Position):  #65 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Position and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, Position, 'Position', 2)  #65 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #65 (line in Coconut source)
                            _coconut_match_set_name_row = _coconut_match_temp_20[0]  #65 (line in Coconut source)
                            _coconut_match_set_name_column = _coconut_match_temp_20[1]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                row = _coconut_match_set_name_row  #65 (line in Coconut source)
                column = _coconut_match_set_name_column  #65 (line in Coconut source)

                return Position(row, column + 8 - (column - 1) % 8)  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            if TYPE_CHECKING:  #66 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #66 (line in Coconut source)
                _coconut_match_set_name_row = _coconut_sentinel  #66 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_sentinel  #66 (line in Coconut source)
                row = _coconut_sentinel  #66 (line in Coconut source)
                column = _coconut_sentinel  #66 (line in Coconut source)
            if _coconut_match_args_len == 2:  #66 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #66 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Position):  #66 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Position and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Position, 'Position', 2)  #66 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #66 (line in Coconut source)
                        _coconut_match_set_name_row = _coconut_match_temp_22[0]  #66 (line in Coconut source)
                        _coconut_match_set_name_column = _coconut_match_temp_22[1]  #66 (line in Coconut source)
                        if not _coconut_match_kwargs:  #66 (line in Coconut source)
                            _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                row = _coconut_match_set_name_row  #66 (line in Coconut source)
                column = _coconut_match_set_name_column  #66 (line in Coconut source)

                return Position(row, column + 1)  #66 (line in Coconut source)



        if _coconut_match_check_1 is False:  #58 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def positionChar:', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)




def positionString(position: Position, text: str) -> Position:  #69 (line in Coconut source)
    """
    positionString :: Position -> String -> Position
    """  #72 (line in Coconut source)
    return reduce(positionChar, text, position)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(positionString)  #69 (line in Coconut source)


def tagPosition(position: Position) -> Tag[T.Any]:  #76 (line in Coconut source)
    """
    tagPosition :: Position -> Tag str
    """  #79 (line in Coconut source)
    return TagPosition(position.row, position.column)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tagPosition)  #76 (line in Coconut source)


def isTagOpen(tag: Tag[T.Any]) -> bool:  #83 (line in Coconut source)
    """
    isTagOpen :: Tag str -> Bool
    """  #86 (line in Coconut source)
    return (isinstance)(tag, TagOpen)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagOpen)  #83 (line in Coconut source)


def isTagClose(tag: Tag[T.Any]) -> bool:  #90 (line in Coconut source)
    """
    isTagClose :: Tag str -> Bool
    """  #93 (line in Coconut source)
    return (isinstance)(tag, TagClose)  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagClose)  #90 (line in Coconut source)


def isTagText(tag: Tag[T.Any]) -> bool:  #97 (line in Coconut source)
    """
    isTagText :: Tag str -> Bool
    """  #100 (line in Coconut source)
    return (isinstance)(tag, TagText)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagText)  #97 (line in Coconut source)


def isTagComment(tag: Tag[T.Any]) -> bool:  #104 (line in Coconut source)
    """
    isTagComment :: Tag str -> Bool
    """  #107 (line in Coconut source)
    return (isinstance)(tag, TagComment)  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagComment)  #104 (line in Coconut source)


def isTagWarning(tag: Tag[T.Any]) -> bool:  #111 (line in Coconut source)
    """
    isTagWarning :: Tag str -> Bool
    """  #114 (line in Coconut source)
    return (isinstance)(tag, TagWarning)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagWarning)  #111 (line in Coconut source)


def isTagPosition(tag: Tag[T.Any]) -> bool:  #118 (line in Coconut source)
    """
    isTagPosition :: Tag str -> Bool
    """  #121 (line in Coconut source)
    return (isinstance)(tag, TagPosition)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagPosition)  #118 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #125 (line in Coconut source)

def isTagOpenName(name: _coconut_typevar_S_2, tag: Tag[_coconut_typevar_S_2]) -> bool:  #125 (line in Coconut source)
    """
    isTagOpenName :: Eq str => str -> Tag str -> Bool
    """  #128 (line in Coconut source)
    return (isinstance)(tag, TagOpen) and tag.name == name  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagOpenName)  #125 (line in Coconut source)


_coconut_typevar_S_3 = _coconut.typing.TypeVar("_coconut_typevar_S_3", infer_variance=True)  #132 (line in Coconut source)

def isTagCloseName(name: _coconut_typevar_S_3, tag: Tag[_coconut_typevar_S_3]) -> bool:  #132 (line in Coconut source)
    """
    isTagCloseName :: Eq str => str -> Tag str -> Bool
    """  #135 (line in Coconut source)
    return (isinstance)(tag, TagClose) and tag.name == name  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isTagCloseName)  #132 (line in Coconut source)


if TYPE_CHECKING:  #139 (line in Coconut source)
    _coconut_typevar_S_4 = _coconut.typing.TypeVar("_coconut_typevar_S_4", infer_variance=True)  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def maybeTagText(tag: Tag[_coconut_typevar_S_4]) -> Maybe[_coconut_typevar_S_4]:  #139 (line in Coconut source)
        """
    maybeTagText :: Tag str -> Maybe str
    """  #139 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    @_coconut_match_params('1 tag')  #142 (line in Coconut source)
    def maybeTagText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #139 (line in Coconut source)
        """
    maybeTagText :: Tag str -> Maybe str
    """  #139 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #139 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #139 (line in Coconut source)

        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #139 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #139 (line in Coconut source)
        if not _coconut_match_check_2:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #144 (line in Coconut source)
                text = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, TagText):  #144 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is TagText and _coconut.len(_coconut_match_temp_23) == 1 else _coconut_match_data_fields(_coconut_match_temp_23, TagText, 'TagText', 1)  #144 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_24[0]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_2 = True  #144 (line in Coconut source)
            if _coconut_match_check_2:  #144 (line in Coconut source)
                text = _coconut_match_set_name_text  #144 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #144 (line in Coconut source)

        if not _coconut_match_check_2:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                if not _coconut_match_kwargs:  #145 (line in Coconut source)
                    _coconut_match_check_2 = True  #145 (line in Coconut source)
            if _coconut_match_check_2:  #145 (line in Coconut source)

                return nothing  #145 (line in Coconut source)



        if _coconut_match_check_2 is False:  #139 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeTagText[S]:', _coconut_match_args, _coconut_match_kwargs)  #139 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    _coconut_typevar_S_5 = _coconut.typing.TypeVar("_coconut_typevar_S_5", infer_variance=True)  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def maybeTagWarning(tag: Tag[_coconut_typevar_S_5]) -> Maybe[_coconut_typevar_S_5]:  #148 (line in Coconut source)
        """
    maybeTagWarning :: Tag str -> Maybe str
    """  #148 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('1 tag')  #151 (line in Coconut source)
    def maybeTagWarning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    maybeTagWarning :: Tag str -> Maybe str
    """  #148 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #148 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_3:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #153 (line in Coconut source)
                text = _coconut_sentinel  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, TagWarning):  #153 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is TagWarning and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, TagWarning, 'TagWarning', 1)  #153 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #153 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_26[0]  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_3 = True  #153 (line in Coconut source)
            if _coconut_match_check_3:  #153 (line in Coconut source)
                text = _coconut_match_set_name_text  #153 (line in Coconut source)

                return _coconut_tail_call_of(Just)(text)  #153 (line in Coconut source)

        if not _coconut_match_check_3:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                if not _coconut_match_kwargs:  #154 (line in Coconut source)
                    _coconut_match_check_3 = True  #154 (line in Coconut source)
            if _coconut_match_check_3:  #154 (line in Coconut source)

                return nothing  #154 (line in Coconut source)



        if _coconut_match_check_3 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maybeTagWarning[S]:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




if TYPE_CHECKING:  #157 (line in Coconut source)
    _coconut_typevar_S_6 = _coconut.typing.TypeVar("_coconut_typevar_S_6", infer_variance=True)  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def fromTagText(tag: Tag[_coconut_typevar_S_6]) -> _coconut_typevar_S_6:  #157 (line in Coconut source)
        """
    fromTagText :: Show str => Tag str -> str
    -- the text of a TagText, and an error for any other tag
    """  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 tag')  #161 (line in Coconut source)
    def fromTagText(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """
    fromTagText :: Show str => Tag str -> str
    -- the text of a TagText, and an error for any other tag
    """  #157 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        if not _coconut_match_check_4:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #163 (line in Coconut source)
                text = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 1:  #163 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #163 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, TagText):  #163 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is TagText and _coconut.len(_coconut_match_temp_27) == 1 else _coconut_match_data_fields(_coconut_match_temp_27, TagText, 'TagText', 1)  #163 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #163 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_28[0]  #163 (line in Coconut source)
                        if not _coconut_match_kwargs:  #163 (line in Coconut source)
                            _coconut_match_check_4 = True  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                text = _coconut_match_set_name_text  #163 (line in Coconut source)

                return text  #163 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #164 (line in Coconut source)
                tag = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tag" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tag")  #164 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_29  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_4 = True  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #164 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"({show(tag)}) is not a TagText")  #164 (line in Coconut source)



        if _coconut_match_check_4 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromTagText[S]:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    _coconut_typevar_S_7 = _coconut.typing.TypeVar("_coconut_typevar_S_7", infer_variance=True)  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def fromAttrib(name: _coconut_typevar_S_7, tag: Tag[_coconut_typevar_S_7]) -> _coconut_typevar_S_7:  #167 (line in Coconut source)
        """
    fromAttrib :: (Show str, Eq str, StringLike str) => str -> Tag str -> str
    -- the value of an attribute of a TagOpen, and "" if it doesn't have it
    """  #167 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 name, tag')  #171 (line in Coconut source)
    def fromAttrib(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    fromAttrib :: (Show str, Eq str, StringLike str) => str -> Tag str -> str
    -- the value of an attribute of a TagOpen, and "" if it doesn't have it
    """  #167 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #167 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        if not _coconut_match_check_5:  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #173 (line in Coconut source)
                name = _coconut_sentinel  #173 (line in Coconut source)
                attributes = _coconut_sentinel  #173 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #173 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #173 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, TagOpen):  #173 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is TagOpen and _coconut.len(_coconut_match_temp_30) == 2 else _coconut_match_data_fields(_coconut_match_temp_30, TagOpen, 'TagOpen', 2)  #173 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_31[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_5 = True  #173 (line in Coconut source)
            if _coconut_match_check_5:  #173 (line in Coconut source)
                name = _coconut_match_set_name_name  #173 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #173 (line in Coconut source)

                @_coconut_match_params('1 _coconut_match_arg_0')  #176 (line in Coconut source)
                def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #176 (line in Coconut source)
                    _coconut_match_check_6 = False  #176 (line in Coconut source)
                    if TYPE_CHECKING:  #176 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_sentinel  #176 (line in Coconut source)
                        key = _coconut_sentinel  #176 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #176 (line in Coconut source)

                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #176 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_args[0]  #176 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #176 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_32[0]  #176 (line in Coconut source)
                            if not _coconut_match_kwargs:  #176 (line in Coconut source)
                                _coconut_match_check_6 = True  #176 (line in Coconut source)
                    if _coconut_match_check_6:  #176 (line in Coconut source)
                        key = _coconut_match_set_name_key  #176 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #176 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(name, TagOpen(_, attributes)) = (def ((key, _)) => key == name) |> filter$(?, attributes) |> list |> found => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
                    if _coconut_match_check_6 is False:  #176 (line in Coconut source)
                        raise _coconut_FunctionMatchError('case(name, TagOpen(_, attributes)) = (def ((key, _)) => key == name) |> filter$(?, attributes) |> list |> found => (', _coconut_match_args, _coconut_match_kwargs)  #176 (line in Coconut source)
                    return key == name  #176 (line in Coconut source)

                return (lambda found: (  #173 (line in Coconut source)
                    found[0][1] if found else name[:0]))(  #174 (line in Coconut source)
                    (list)((filter)((_coconut_lambda_0), attributes)))  #173 (line in Coconut source)

        if not _coconut_match_check_5:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_sentinel  #176 (line in Coconut source)
                tag = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("tag" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tag")  #176 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_33  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_5 = True  #176 (line in Coconut source)
            if _coconut_match_check_5:  #176 (line in Coconut source)
                tag = _coconut_match_set_name_tag  #176 (line in Coconut source)

                return _coconut_tail_call_of(error)(f"({show(tag)}) is not a TagOpen")  #176 (line in Coconut source)



        if _coconut_match_check_5 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromAttrib[S]:', _coconut_match_args, _coconut_match_kwargs)  #167 (line in Coconut source)




_coconut_typevar_S_8 = _coconut.typing.TypeVar("_coconut_typevar_S_8", 'str', 'bytes', infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def innerText(tags: _coconut.typing.Iterable[Tag[_coconut_typevar_S_8]]) -> _coconut_typevar_S_8:  #179 (line in Coconut source)
    """
    innerText :: StringLike str => [Tag str] -> str
    -- all of the text in some tags (and "" if there isn't any, for bytes too)
    """  #183 (line in Coconut source)
    texts = [tag.text for tag in tags if (isinstance)(tag, TagText)]  #184 (line in Coconut source)
    if texts:  #185 (line in Coconut source)
        return _coconut_tail_call_of(T.cast(T.Any, texts[0][:0]).join)(texts)  #185 (line in Coconut source)
    return _coconut_tail_call_of(T.cast)(T.Any, "")  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(innerText)  #179 (line in Coconut source)


__all__ = [  #188 (line in Coconut source)
    "Tag",  #189 (line in Coconut source)
    "Position",  #190 (line in Coconut source)
    "nullPosition",  #191 (line in Coconut source)
    "positionChar",  #192 (line in Coconut source)
    "positionString",  #193 (line in Coconut source)
    "tagPosition",  #194 (line in Coconut source)
    "isTagOpen",  #195 (line in Coconut source)
    "isTagClose",  #196 (line in Coconut source)
    "isTagText",  #197 (line in Coconut source)
    "isTagComment",  #198 (line in Coconut source)
    "isTagWarning",  #199 (line in Coconut source)
    "isTagPosition",  #200 (line in Coconut source)
    "isTagOpenName",  #201 (line in Coconut source)
    "isTagCloseName",  #202 (line in Coconut source)
    "maybeTagText",  #203 (line in Coconut source)
    "maybeTagWarning",  #204 (line in Coconut source)
    "fromTagText",  #205 (line in Coconut source)
    "fromAttrib",  #206 (line in Coconut source)
    "innerText",  #207 (line in Coconut source)
    "Attribute",  #208 (line in Coconut source)
    "Row",  #209 (line in Coconut source)
    "Column",  #210 (line in Coconut source)
    "TagOpen",  #211 (line in Coconut source)
    "TagClose",  #212 (line in Coconut source)
    "TagText",  #213 (line in Coconut source)
    "TagComment",  #214 (line in Coconut source)
    "TagWarning",  #215 (line in Coconut source)
    "TagPosition"]  #216 (line in Coconut source)
