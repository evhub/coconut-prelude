#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3c56338

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Algebra/Lattice/M2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice.M2: a lattice with four values, two of which aren't comparable
(the sets of bools: see toSetBool).

       M2i
      /   \\
    M2a   M2b
      \\   /
       M2o
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)

from prelude.util import deriving  #14 (line in Coconut source)


class _coconut_union_M2(_coconut.union_base):  #17 (line in Coconut source)
    """
    data M2 = M2o | M2a | M2b | M2i
    """  #20 (line in Coconut source)
    __slots__ = ()  #17 (line in Coconut source)
    if TYPE_CHECKING:  #17 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[M2o], _coconut.typing.Type[M2a], _coconut.typing.Type[M2b], _coconut.typing.Type[M2i]], ...]]'  #17 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_M2]]'  #17 (line in Coconut source)
    else:  #17 (line in Coconut source)
        _coconut_union_variants = ('M2o', 'M2a', 'M2b', 'M2i')  #17 (line in Coconut source)

    if TYPE_CHECKING:  #27 (line in Coconut source)
        def __or__(self: M2, other: M2) -> M2:  # pyright: ignore[reportGeneralTypeIssues]  #27 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #27 (line in Coconut source)
    else:  #27 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'M2', "return": 'M2'}, classdict=_coconut.locals())  #27 (line in Coconut source)
        def __or__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #27 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #27 (line in Coconut source)
            if TYPE_CHECKING:  #27 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #27 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
            if not _coconut_match_check_0:  #29 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
                if TYPE_CHECKING:  #29 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #29 (line in Coconut source)
                    y = _coconut_sentinel  #29 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #29 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #29 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, M2o):  #29 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is M2o and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, M2o, 'M2o', 0)  #29 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_1  #29 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #29 (line in Coconut source)
                            if not _coconut_match_kwargs:  #29 (line in Coconut source)
                                _coconut_match_check_0 = True  #29 (line in Coconut source)
                if _coconut_match_check_0:  #29 (line in Coconut source)
                    y = _coconut_match_set_name_y  #29 (line in Coconut source)

                    return y  #29 (line in Coconut source)

            if not _coconut_match_check_0:  #30 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
                if TYPE_CHECKING:  #30 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #30 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #30 (line in Coconut source)
                    x = _coconut_sentinel  #30 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #30 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #30 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #30 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, M2o):  #30 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is M2o and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, M2o, 'M2o', 0)  #30 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #30 (line in Coconut source)
                            if not _coconut_match_kwargs:  #30 (line in Coconut source)
                                _coconut_match_check_0 = True  #30 (line in Coconut source)
                if _coconut_match_check_0:  #30 (line in Coconut source)
                    x = _coconut_match_set_name_x  #30 (line in Coconut source)

                    return x  #30 (line in Coconut source)

            if not _coconut_match_check_0:  #31 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #31 (line in Coconut source)
                if TYPE_CHECKING:  #31 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #31 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #31 (line in Coconut source)
                    x = _coconut_sentinel  #31 (line in Coconut source)
                    y = _coconut_sentinel  #31 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #31 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_6  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
                if _coconut_match_check_0:  #31 (line in Coconut source)
                    x = _coconut_match_set_name_x  #31 (line in Coconut source)
                    y = _coconut_match_set_name_y  #31 (line in Coconut source)

                    return x if x == y else M2i()  #31 (line in Coconut source)


            if _coconut_match_check_0 is False:  #27 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __or__:', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




    if TYPE_CHECKING:  #33 (line in Coconut source)
        def __and__(self: M2, other: M2) -> M2:  # pyright: ignore[reportGeneralTypeIssues]  #33 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'M2', "return": 'M2'}, classdict=_coconut.locals())  #33 (line in Coconut source)
        def __and__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #33 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #33 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #33 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #33 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #33 (line in Coconut source)
            if TYPE_CHECKING:  #33 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #33 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #33 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #33 (line in Coconut source)
            if not _coconut_match_check_1:  #35 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #35 (line in Coconut source)
                if TYPE_CHECKING:  #35 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #35 (line in Coconut source)
                    y = _coconut_sentinel  #35 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #35 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #35 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #35 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, M2i):  #35 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is M2i and _coconut.len(_coconut_match_temp_7) == 0 else _coconut_match_data_fields(_coconut_match_temp_7, M2i, 'M2i', 0)  #35 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_8  #35 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #35 (line in Coconut source)
                            if not _coconut_match_kwargs:  #35 (line in Coconut source)
                                _coconut_match_check_1 = True  #35 (line in Coconut source)
                if _coconut_match_check_1:  #35 (line in Coconut source)
                    y = _coconut_match_set_name_y  #35 (line in Coconut source)

                    return y  #35 (line in Coconut source)

            if not _coconut_match_check_1:  #36 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #36 (line in Coconut source)
                if TYPE_CHECKING:  #36 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #36 (line in Coconut source)
                    x = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #36 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, M2i):  #36 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is M2i and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, M2i, 'M2i', 0)  #36 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_1 = True  #36 (line in Coconut source)
                if _coconut_match_check_1:  #36 (line in Coconut source)
                    x = _coconut_match_set_name_x  #36 (line in Coconut source)

                    return x  #36 (line in Coconut source)

            if not _coconut_match_check_1:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #37 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #37 (line in Coconut source)
                    x = _coconut_sentinel  #37 (line in Coconut source)
                    y = _coconut_sentinel  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #37 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #37 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #37 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #37 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_13  #37 (line in Coconut source)
                    if not _coconut_match_kwargs:  #37 (line in Coconut source)
                        _coconut_match_check_1 = True  #37 (line in Coconut source)
                if _coconut_match_check_1:  #37 (line in Coconut source)
                    x = _coconut_match_set_name_x  #37 (line in Coconut source)
                    y = _coconut_match_set_name_y  #37 (line in Coconut source)

                    return x if x == y else M2o()  #37 (line in Coconut source)


            if _coconut_match_check_1 is False:  #33 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __and__:', _coconut_match_args, _coconut_match_kwargs)  #33 (line in Coconut source)




    if TYPE_CHECKING:  #39 (line in Coconut source)
        def __implies__(self: M2, other: M2) -> M2:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #39 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(self: M2, other: M2) -> None:  # pyright: ignore[reportGeneralTypeIssues]  #39 (line in Coconut source)
            if _coconut.isinstance(self, M2o) or _coconut.isinstance(self, M2i) or _coconut.isinstance(self, M2a) or _coconut.isinstance(self, M2b):  #39 (line in Coconut source)
                pass  #39 (line in Coconut source)
            else:  #39 (line in Coconut source)
                _coconut.match_must_be_total(self)  #39 (line in Coconut source)

    else:  #39 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'M2', "return": 'M2'}, classdict=_coconut.locals())  #39 (line in Coconut source)
        def __implies__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #39 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #39 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #39 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #39 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #39 (line in Coconut source)
            if TYPE_CHECKING:  #39 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #39 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #39 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #39 (line in Coconut source)
            if not _coconut_match_check_2:  #41 (line in Coconut source)
                if _coconut_match_args_len == 2:  #41 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0]  #41 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_14, M2o):  #41 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is M2o and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, M2o, 'M2o', 0)  #41 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #41 (line in Coconut source)
                            if not _coconut_match_kwargs:  #41 (line in Coconut source)
                                _coconut_match_check_2 = True  #41 (line in Coconut source)
                if _coconut_match_check_2:  #41 (line in Coconut source)

                    return M2i()  #41 (line in Coconut source)

            if not _coconut_match_check_2:  #42 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #42 (line in Coconut source)
                if TYPE_CHECKING:  #42 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #42 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #42 (line in Coconut source)
                    y = _coconut_sentinel  #42 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #42 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #42 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #42 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, M2i):  #42 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is M2i and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, M2i, 'M2i', 0)  #42 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_17  #42 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #42 (line in Coconut source)
                            if not _coconut_match_kwargs:  #42 (line in Coconut source)
                                _coconut_match_check_2 = True  #42 (line in Coconut source)
                if _coconut_match_check_2:  #42 (line in Coconut source)
                    y = _coconut_match_set_name_y  #42 (line in Coconut source)

                    return y  #42 (line in Coconut source)

            if not _coconut_match_check_2:  #43 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #43 (line in Coconut source)
                if TYPE_CHECKING:  #43 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #43 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #43 (line in Coconut source)
                    y = _coconut_sentinel  #43 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #43 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #43 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #43 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, M2a):  #43 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is M2a and _coconut.len(_coconut_match_temp_19) == 0 else _coconut_match_data_fields(_coconut_match_temp_19, M2a, 'M2a', 0)  #43 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_20  #43 (line in Coconut source)
                        if _coconut_match_temp_21 is not None:  #43 (line in Coconut source)
                            if not _coconut_match_kwargs:  #43 (line in Coconut source)
                                _coconut_match_check_2 = True  #43 (line in Coconut source)
                if _coconut_match_check_2:  #43 (line in Coconut source)
                    y = _coconut_match_set_name_y  #43 (line in Coconut source)

                    return M2b() | y  #43 (line in Coconut source)

            if not _coconut_match_check_2:  #44 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #44 (line in Coconut source)
                if TYPE_CHECKING:  #44 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #44 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_sentinel  #44 (line in Coconut source)
                    y = _coconut_sentinel  #44 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #44 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #44 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #44 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_22, M2b):  #44 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is M2b and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, M2b, 'M2b', 0)  #44 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_23  #44 (line in Coconut source)
                        if _coconut_match_temp_24 is not None:  #44 (line in Coconut source)
                            if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                _coconut_match_check_2 = True  #44 (line in Coconut source)
                if _coconut_match_check_2:  #44 (line in Coconut source)
                    y = _coconut_match_set_name_y  #44 (line in Coconut source)

                    return M2a() | y  #44 (line in Coconut source)


            if _coconut_match_check_2 is False:  #39 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __implies__:', _coconut_match_args, _coconut_match_kwargs)  #39 (line in Coconut source)




    @staticmethod  #46 (line in Coconut source)
    def __bottom__() -> M2:  #47 (line in Coconut source)
        return M2o()  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __top__() -> M2:  #50 (line in Coconut source)
        return M2i()  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #17 (line in Coconut source)
_coconut.class_named(_coconut_py_str('M2'))(_coconut_union_M2)  #17 (line in Coconut source)
class M2o(_coconut_union_M2, _coconut.collections.namedtuple("M2o", ()), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ()  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)

class M2a(_coconut_union_M2, _coconut.collections.namedtuple("M2a", ()), _coconut.union_variant):  #22 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ()  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

class M2b(_coconut_union_M2, _coconut.collections.namedtuple("M2b", ()), _coconut.union_variant):  #23 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ()  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

class M2i(_coconut_union_M2, _coconut.collections.namedtuple("M2i", ()), _coconut.union_variant):  #24 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ()  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)


if TYPE_CHECKING:  #17 (line in Coconut source)
    M2 = M2o | M2a | M2b | M2i  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    _coconut_union_M2.__union_variants__ = (M2o, M2a, M2b, M2i)  #17 (line in Coconut source)
    _coconut_union_M2.__union__ = _coconut_union_M2  #17 (line in Coconut source)
    M2 = _coconut_union_M2  #17 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(M2)  #53 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    def toSetBool(x: M2) -> frozenset[bool]:  #56 (line in Coconut source)
        """
    toSetBool :: M2 -> Set Bool
    """  #56 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #56 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(x: M2) -> None:  #56 (line in Coconut source)
        if _coconut.isinstance(x, M2o) or _coconut.isinstance(x, M2a) or _coconut.isinstance(x, M2b) or _coconut.isinstance(x, M2i):  #56 (line in Coconut source)
            pass  #56 (line in Coconut source)
        else:  #56 (line in Coconut source)
            _coconut.match_must_be_total(x)  #56 (line in Coconut source)

else:  #56 (line in Coconut source)
    @_coconut_match_params('1 x', {"x": 'M2', "return": 'frozenset[bool]'})  #56 (line in Coconut source)
    def toSetBool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
        """
    toSetBool :: M2 -> Set Bool
    """  #56 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #56 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)

        if TYPE_CHECKING:  #56 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #56 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
        if not _coconut_match_check_3:  #61 (line in Coconut source)
            if _coconut_match_args_len == 1:  #61 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #61 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, M2o):  #61 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is M2o and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, M2o, 'M2o', 0)  #61 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_3 = True  #61 (line in Coconut source)
            if _coconut_match_check_3:  #61 (line in Coconut source)

                return frozenset()  #61 (line in Coconut source)

        if not _coconut_match_check_3:  #62 (line in Coconut source)
            if TYPE_CHECKING:  #62 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #62 (line in Coconut source)
            if _coconut_match_args_len == 1:  #62 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #62 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, M2a):  #62 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is M2a and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, M2a, 'M2a', 0)  #62 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_3 = True  #62 (line in Coconut source)
            if _coconut_match_check_3:  #62 (line in Coconut source)

                return frozenset({False})  #62 (line in Coconut source)

        if not _coconut_match_check_3:  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #63 (line in Coconut source)
            if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #63 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, M2b):  #63 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is M2b and _coconut.len(_coconut_match_temp_29) == 0 else _coconut_match_data_fields(_coconut_match_temp_29, M2b, 'M2b', 0)  #63 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_3 = True  #63 (line in Coconut source)
            if _coconut_match_check_3:  #63 (line in Coconut source)

                return frozenset({True})  #63 (line in Coconut source)

        if not _coconut_match_check_3:  #64 (line in Coconut source)
            if TYPE_CHECKING:  #64 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #64 (line in Coconut source)
            if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0]  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, M2i):  #64 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is M2i and _coconut.len(_coconut_match_temp_31) == 0 else _coconut_match_data_fields(_coconut_match_temp_31, M2i, 'M2i', 0)  #64 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_3 = True  #64 (line in Coconut source)
            if _coconut_match_check_3:  #64 (line in Coconut source)

                return frozenset({False, True})  #64 (line in Coconut source)



        if _coconut_match_check_3 is False:  #56 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toSetBool:', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)




if TYPE_CHECKING:  #67 (line in Coconut source)
    def fromSetBool(xs: T.AbstractSet[bool]) -> M2:  #67 (line in Coconut source)
        """
    fromSetBool :: Set Bool -> M2
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_match_params('0 xs', {"xs": 'T.AbstractSet[bool]', "return": 'M2'})  #67 (line in Coconut source)
    def fromSetBool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    fromSetBool :: Set Bool -> M2
    """  #67 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_4:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #72 (line in Coconut source)
                xs = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #72 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_33  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_4 = True  #72 (line in Coconut source)
            if _coconut_match_check_4:  #72 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #72 (line in Coconut source)
                if len(xs) == 2:  #72 (line in Coconut source)

                    return M2i()  #72 (line in Coconut source)
                else:  #72 (line in Coconut source)
                    _coconut_match_check_4 = False  #72 (line in Coconut source)

        if not _coconut_match_check_4:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #73 (line in Coconut source)
                xs = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #73 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_34  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_4 = True  #73 (line in Coconut source)
            if _coconut_match_check_4:  #73 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #73 (line in Coconut source)
                if True in xs:  #73 (line in Coconut source)

                    return M2b()  #73 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut_match_check_4 = False  #73 (line in Coconut source)

        if not _coconut_match_check_4:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_sentinel  #74 (line in Coconut source)
                xs = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #74 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_35  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_4 = True  #74 (line in Coconut source)
            if _coconut_match_check_4:  #74 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #74 (line in Coconut source)

                return M2a() if False in xs else M2o()  #74 (line in Coconut source)



        if _coconut_match_check_4 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromSetBool:', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




__all__ = [  #77 (line in Coconut source)
    "M2",  #78 (line in Coconut source)
    "toSetBool",  #79 (line in Coconut source)
    "fromSetBool",  #80 (line in Coconut source)
    "M2o",  #81 (line in Coconut source)
    "M2a",  #82 (line in Coconut source)
    "M2b",  #83 (line in Coconut source)
    "M2i"]  #84 (line in Coconut source)
