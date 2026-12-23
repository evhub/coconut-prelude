#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb2308d64

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../prelude-source/Data/Default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Default (the data-default package): a type's default value, such as for
options that only some of are given.

    data Options(width: int, title: Maybe[str], tags: str[], verbose: bool = True)

    def_(Options) == Options(0, nothing, [], True)
    def_(Options)._replace(width=80)

A data type's default has the defaults of its fields: the ones they're given,
or else their types'. For another, define __def__, a static or class method
(or an @instance), which is given the type's arguments. A Monoid's default is
its mempty.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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



if TYPE_CHECKING:  #16 (line in Coconut source)
    import typing as T  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    try:  #16 (line in Coconut source)
        T = _coconut.typing  #16 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #16 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #16 (line in Coconut source)
from collections import abc as _abc  #17 (line in Coconut source)
from fractions import Fraction as _Fraction  #18 (line in Coconut source)

from prelude.base.instances import defines  #20 (line in Coconut source)
from prelude.base.instances import method  #20 (line in Coconut source)
from prelude.base.types import EQ  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Ordering  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.typevars import TypeForm  #22 (line in Coconut source)
from prelude.util import field_types  #23 (line in Coconut source)
from prelude.util import type_parts  #23 (line in Coconut source)


# (def is a keyword)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #27 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def def_(tp: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #27 (line in Coconut source)
    """
    def :: Default a => a
    -- of the type tp
    """  #31 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #33 (line in Coconut source)


    return _coconut_tail_call_of(_default)(_coconut_where_origin_0, _coconut_where_args_0, tp)  #32 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(def_)  #27 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    def _default(origin: T.Any, args: T.Tuple[T.Any, ...], tp: T.Any) -> T.Any:  #36 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    @_coconut_tco  #36 (line in Coconut source)
    @_coconut_match_params('3 origin, args, tp', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "tp": 'T.Any', "return": 'T.Any'})  #37 (line in Coconut source)
    def _default(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #36 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #36 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #36 (line in Coconut source)

        if TYPE_CHECKING:  #36 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #36 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #36 (line in Coconut source)
        if not _coconut_match_check_0:  #38 (line in Coconut source)
            if TYPE_CHECKING:  #38 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #38 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #38 (line in Coconut source)
                origin = _coconut_sentinel  #38 (line in Coconut source)
                args = _coconut_sentinel  #38 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #38 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #38 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #38 (line in Coconut source)
                if not _coconut_match_kwargs:  #38 (line in Coconut source)
                    _coconut_match_check_0 = True  #38 (line in Coconut source)
            if _coconut_match_check_0:  #38 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #38 (line in Coconut source)
                args = _coconut_match_set_name_args  #38 (line in Coconut source)
                if (defines)(origin, "__def__"):  #38 (line in Coconut source)
# (as Haskell's monoids do)
                    return _coconut_tail_call_of(method(origin, "__def__"))(*args)  #38 (line in Coconut source)

                else:  #38 (line in Coconut source)
                    _coconut_match_check_0 = False  #38 (line in Coconut source)

        if not _coconut_match_check_0:  #40 (line in Coconut source)
            if TYPE_CHECKING:  #40 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #40 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #40 (line in Coconut source)
                origin = _coconut_sentinel  #40 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #40 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #40 (line in Coconut source)
                if not _coconut_match_kwargs:  #40 (line in Coconut source)
                    _coconut_match_check_0 = True  #40 (line in Coconut source)
            if _coconut_match_check_0:  #40 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #40 (line in Coconut source)
                if (defines)(origin, "__mempty__"):  #40 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__mempty__"))()  #40 (line in Coconut source)
                else:  #40 (line in Coconut source)
                    _coconut_match_check_0 = False  #40 (line in Coconut source)

        if not _coconut_match_check_0:  #41 (line in Coconut source)
            if TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #41 (line in Coconut source)
            if _coconut_match_args_len == 3:  #41 (line in Coconut source)
                if _coconut_match_args[0] is None:  #41 (line in Coconut source)
                    if not _coconut_match_kwargs:  #41 (line in Coconut source)
                        _coconut_match_check_0 = True  #41 (line in Coconut source)
            if _coconut_match_check_0:  #41 (line in Coconut source)

                return None  #41 (line in Coconut source)

        if not _coconut_match_check_0:  #42 (line in Coconut source)
            if TYPE_CHECKING:  #42 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #42 (line in Coconut source)
                args = _coconut_sentinel  #42 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #42 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #42 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #42 (line in Coconut source)
                    if not _coconut_match_kwargs:  #42 (line in Coconut source)
                        _coconut_match_check_0 = True  #42 (line in Coconut source)
            if _coconut_match_check_0:  #42 (line in Coconut source)
                args = _coconut_match_set_name_args  #42 (line in Coconut source)
                if type(None) in args:  #42 (line in Coconut source)

                    return None  #42 (line in Coconut source)
                else:  #42 (line in Coconut source)
                    _coconut_match_check_0 = False  #42 (line in Coconut source)

        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #43 (line in Coconut source)
                args = _coconut_sentinel  #43 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #43 (line in Coconut source)
                if _coconut_match_args[0] == T.Union:  #43 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #43 (line in Coconut source)
                    if not _coconut_match_kwargs:  #43 (line in Coconut source)
                        _coconut_match_check_0 = True  #43 (line in Coconut source)
            if _coconut_match_check_0:  #43 (line in Coconut source)
                args = _coconut_match_set_name_args  #43 (line in Coconut source)

                return _coconut_tail_call_of(def_)(args[0])  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #44 (line in Coconut source)
                origin = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #44 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #44 (line in Coconut source)
                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                    _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #44 (line in Coconut source)
                if origin is Maybe or origin is Just:  #44 (line in Coconut source)

                    return nothing  #44 (line in Coconut source)
                else:  #44 (line in Coconut source)
                    _coconut_match_check_0 = False  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
            if _coconut_match_args_len == 3:  #45 (line in Coconut source)
                if _coconut_match_args[0] == Ordering:  #45 (line in Coconut source)
                    if not _coconut_match_kwargs:  #45 (line in Coconut source)
                        _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)

                return _coconut_tail_call_of(EQ)()  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #46 (line in Coconut source)
                tp = _coconut_sentinel  #46 (line in Coconut source)
            if _coconut_match_args_len == 3:  #46 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #46 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2) and (_coconut_match_temp_0[1] == Ellipsis):  #46 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_0[0]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #46 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #46 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _default:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)

                return ()  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #47 (line in Coconut source)
                args = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #47 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #47 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #47 (line in Coconut source)
                    if not _coconut_match_kwargs:  #47 (line in Coconut source)
                        _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                args = _coconut_match_set_name_args  #47 (line in Coconut source)

                return tuple(map(def_, args))  #47 (line in Coconut source)

        if not _coconut_match_check_0:  #48 (line in Coconut source)
            if TYPE_CHECKING:  #48 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #48 (line in Coconut source)
                args = _coconut_sentinel  #48 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("args" not in _coconut_match_kwargs):  #48 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Callable:  #48 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_args[1]  #48 (line in Coconut source)
                    if not _coconut_match_kwargs:  #48 (line in Coconut source)
                        _coconut_match_check_0 = True  #48 (line in Coconut source)
            if _coconut_match_check_0:  #48 (line in Coconut source)
                args = _coconut_match_set_name_args  #48 (line in Coconut source)

                return const(def_(args[-1]))  #48 (line in Coconut source)

        if not _coconut_match_check_0:  #49 (line in Coconut source)
            if TYPE_CHECKING:  #49 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #49 (line in Coconut source)
                origin = _coconut_sentinel  #49 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #49 (line in Coconut source)
                if not _coconut_match_kwargs:  #49 (line in Coconut source)
                    _coconut_match_check_0 = True  #49 (line in Coconut source)
            if _coconut_match_check_0:  #49 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #49 (line in Coconut source)
                if origin in (_abc.Sequence, _abc.Iterable):  #49 (line in Coconut source)

                    return []  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut_match_check_0 = False  #49 (line in Coconut source)

        if not _coconut_match_check_0:  #50 (line in Coconut source)
            if TYPE_CHECKING:  #50 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #50 (line in Coconut source)
            if _coconut_match_args_len == 3:  #50 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Mapping:  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
            if _coconut_match_check_0:  #50 (line in Coconut source)

                return _coconut_frozendict()  #50 (line in Coconut source)

        if not _coconut_match_check_0:  #51 (line in Coconut source)
            if TYPE_CHECKING:  #51 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #51 (line in Coconut source)
            if _coconut_match_args_len == 3:  #51 (line in Coconut source)
                if _coconut_match_args[0] == _abc.Set:  #51 (line in Coconut source)
                    if not _coconut_match_kwargs:  #51 (line in Coconut source)
                        _coconut_match_check_0 = True  #51 (line in Coconut source)
            if _coconut_match_check_0:  #51 (line in Coconut source)
# (int, str, list, dict, Word8, Fixed, ... are all zero or empty when made from nothing)
                return frozenset()  #51 (line in Coconut source)


        if not _coconut_match_check_0:  #53 (line in Coconut source)
            if TYPE_CHECKING:  #53 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #53 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #53 (line in Coconut source)
                origin = _coconut_sentinel  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #53 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #53 (line in Coconut source)
                if not _coconut_match_kwargs:  #53 (line in Coconut source)
                    _coconut_match_check_0 = True  #53 (line in Coconut source)
            if _coconut_match_check_0:  #53 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #53 (line in Coconut source)
                if (isinstance)(origin, type) and (issubclass)(origin, (  #53 (line in Coconut source)
                    int, float, complex, str, bytes, list, dict, set, frozenset, _Fraction, type(None))):  #54 (line in Coconut source)

                    return _coconut_tail_call_of(origin)()  #53 (line in Coconut source)
                else:  #53 (line in Coconut source)
                    _coconut_match_check_0 = False  #53 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #56 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #56 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #56 (line in Coconut source)
                origin = _coconut_sentinel  #56 (line in Coconut source)
                args = _coconut_sentinel  #56 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs) and ("args" not in _coconut_match_kwargs):  #56 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #56 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_args[1]  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #56 (line in Coconut source)
                args = _coconut_match_set_name_args  #56 (line in Coconut source)
                if (hasattr)(origin, "_fields"):  #56 (line in Coconut source)

                    return _coconut_tail_call_of(origin)(*(  #56 (line in Coconut source)
                        origin._field_defaults[name] if name in origin._field_defaults else def_(field_type)  #57 (line in Coconut source)
                        for name, field_type in field_types(origin, args).items()))  #58 (line in Coconut source)
                else:  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)

        if not _coconut_match_check_0:  #60 (line in Coconut source)
            if TYPE_CHECKING:  #60 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #60 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #60 (line in Coconut source)
                origin = _coconut_sentinel  #60 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("origin" not in _coconut_match_kwargs):  #60 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #60 (line in Coconut source)
                if not _coconut_match_kwargs:  #60 (line in Coconut source)
                    _coconut_match_check_0 = True  #60 (line in Coconut source)
            if _coconut_match_check_0:  #60 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #60 (line in Coconut source)

                raise TypeError(f"no Default instance for {getattr(origin, '__name__', origin)}")  #61 (line in Coconut source)



        if _coconut_match_check_0 is False:  #36 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _default:', _coconut_match_args, _coconut_match_kwargs)  #36 (line in Coconut source)




__all__ = [  #64 (line in Coconut source)
    "def_",]  #65 (line in Coconut source)
