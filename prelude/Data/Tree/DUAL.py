#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93a56065

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Tree/DUAL.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Tree.DUAL (the dual-tree package): trees with values at their leaves,
and two kinds of annotations from monoids. The ones that go up summarize
everything below, and the ones that go down act on everything below,
including what's gone up from there.

    t = applyD(Endo((x => Sum(x.getSum * 2))), leaf(Sum(1), "a") <> leaf(Sum(2), "b")) <> leaf(Sum(10), "c")
    getU(t) == Just(Sum(16))

A tree is a Monoid, whose <> puts trees next to each other. Trees that were
made by joining others aren't nested, so that it's associative.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)

from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.types import Just  #17 (line in Coconut source)
from prelude.base.types import Maybe  #17 (line in Coconut source)
from prelude.base.types import nothing  #17 (line in Coconut source)
from prelude.Data.Monoid.Action import act  #18 (line in Coconut source)


_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_U_0 = _coconut.typing.TypeVar("_coconut_typevar_U_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_L_0 = _coconut.typing.TypeVar("_coconut_typevar_L_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_DUALTree: 'DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #21 (line in Coconut source)
class _coconut_union_DUALTree(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #21 (line in Coconut source)
    """
    data DUALTree d u a l
    -- with annotations that go down, that go up, and that stay where they are,
    --  and what's at the leaves
    """  #26 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    if TYPE_CHECKING:  #21 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #21 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DUALTree[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #21 (line in Coconut source)
    else:  #21 (line in Coconut source)
        _coconut_union_variants = ('_Empty', '_LeafU', '_Leaf', '_Concat', '_Act', '_Annot')  #21 (line in Coconut source)

    if TYPE_CHECKING:  #34 (line in Coconut source)
        def __mappend__(self: _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]], other: DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]) -> DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]:  # pyright: ignore[reportGeneralTypeIssues]  #34 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]', "return": 'DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]'}, classdict=_coconut.locals())  #34 (line in Coconut source)
        def __mappend__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #34 (line in Coconut source)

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
                    _coconut_match_set_name_other = _coconut_sentinel  #36 (line in Coconut source)
                    other = _coconut_sentinel  #36 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #36 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #36 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #36 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, _Empty):  #36 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Empty and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, _Empty, '_Empty', 0)  #36 (line in Coconut source)
                        _coconut_match_set_name_other = _coconut_match_temp_1  #36 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #36 (line in Coconut source)
                            if not _coconut_match_kwargs:  #36 (line in Coconut source)
                                _coconut_match_check_0 = True  #36 (line in Coconut source)
                if _coconut_match_check_0:  #36 (line in Coconut source)
                    other = _coconut_match_set_name_other  #36 (line in Coconut source)

                    return other  #36 (line in Coconut source)

            if not _coconut_match_check_0:  #37 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #37 (line in Coconut source)
                if TYPE_CHECKING:  #37 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #37 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #37 (line in Coconut source)
                    self = _coconut_sentinel  #37 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #37 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #37 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1]  #37 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, _Empty):  #37 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Empty and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, _Empty, '_Empty', 0)  #37 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #37 (line in Coconut source)
                            if not _coconut_match_kwargs:  #37 (line in Coconut source)
                                _coconut_match_check_0 = True  #37 (line in Coconut source)
                if _coconut_match_check_0:  #37 (line in Coconut source)
                    self = _coconut_match_set_name_self  #37 (line in Coconut source)

                    return self  #37 (line in Coconut source)

            if not _coconut_match_check_0:  #38 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #38 (line in Coconut source)
                if TYPE_CHECKING:  #38 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #38 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #38 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_sentinel  #38 (line in Coconut source)
                    self = _coconut_sentinel  #38 (line in Coconut source)
                    other = _coconut_sentinel  #38 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #38 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #38 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #38 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_5  #38 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_6  #38 (line in Coconut source)
                    if not _coconut_match_kwargs:  #38 (line in Coconut source)
                        _coconut_match_check_0 = True  #38 (line in Coconut source)
                if _coconut_match_check_0:  #38 (line in Coconut source)
                    self = _coconut_match_set_name_self  #38 (line in Coconut source)
                    other = _coconut_match_set_name_other  #38 (line in Coconut source)

                    return _Concat(mappend(self.up, other.up), _side_by_side(self) + _side_by_side(other))  #38 (line in Coconut source)


            if _coconut_match_check_0 is False:  #34 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __mappend__:', _coconut_match_args, _coconut_match_kwargs)  #34 (line in Coconut source)




    @staticmethod  #40 (line in Coconut source)
    def __mempty__() -> DUALTree[T.Any, T.Any, T.Any, T.Any]:  #41 (line in Coconut source)
        return _Empty()  #41 (line in Coconut source)


    if TYPE_CHECKING:  #43 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]], func: T.Any) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #43 (line in Coconut source)
    else:  #43 (line in Coconut source)
        @_coconut_match_params('0 self, func', {"func": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #43 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #43 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #43 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #43 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #43 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #43 (line in Coconut source)
            if TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #43 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #43 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #43 (line in Coconut source)
            if not _coconut_match_check_1:  #45 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #45 (line in Coconut source)
                if TYPE_CHECKING:  #45 (line in Coconut source)
                    _coconut_match_set_name_up = _coconut_sentinel  #45 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #45 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #45 (line in Coconut source)
                    up = _coconut_sentinel  #45 (line in Coconut source)
                    x = _coconut_sentinel  #45 (line in Coconut source)
                    func = _coconut_sentinel  #45 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #45 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #45 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #45 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, _Leaf):  #45 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Leaf and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, _Leaf, '_Leaf', 2)  #45 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #45 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #45 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_9[0]  #45 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_9[1]  #45 (line in Coconut source)
                            if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                _coconut_match_check_1 = True  #45 (line in Coconut source)
                if _coconut_match_check_1:  #45 (line in Coconut source)
                    up = _coconut_match_set_name_up  #45 (line in Coconut source)
                    x = _coconut_match_set_name_x  #45 (line in Coconut source)
                    func = _coconut_match_set_name_func  #45 (line in Coconut source)

                    return _Leaf(up, func(x))  #45 (line in Coconut source)

            if not _coconut_match_check_1:  #46 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #46 (line in Coconut source)
                if TYPE_CHECKING:  #46 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
                    _coconut_match_set_name_up = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_trees = _coconut_sentinel  #46 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #46 (line in Coconut source)
                    up = _coconut_sentinel  #46 (line in Coconut source)
                    trees = _coconut_sentinel  #46 (line in Coconut source)
                    func = _coconut_sentinel  #46 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #46 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #46 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, _Concat):  #46 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Concat and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Concat, '_Concat', 2)  #46 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #46 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_12[0]  #46 (line in Coconut source)
                            _coconut_match_set_name_trees = _coconut_match_temp_12[1]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_1 = True  #46 (line in Coconut source)
                if _coconut_match_check_1:  #46 (line in Coconut source)
                    up = _coconut_match_set_name_up  #46 (line in Coconut source)
                    trees = _coconut_match_set_name_trees  #46 (line in Coconut source)
                    func = _coconut_match_set_name_func  #46 (line in Coconut source)

                    return _Concat(up, tuple((tree.__fmap__(func) for tree in trees)))  #46 (line in Coconut source)

            if not _coconut_match_check_1:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if TYPE_CHECKING:  #47 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                    _coconut_match_set_name_up = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_down = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #47 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #47 (line in Coconut source)
                    up = _coconut_sentinel  #47 (line in Coconut source)
                    down = _coconut_sentinel  #47 (line in Coconut source)
                    tree = _coconut_sentinel  #47 (line in Coconut source)
                    func = _coconut_sentinel  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0]  #47 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #47 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_13, _Act):  #47 (line in Coconut source)
                        _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Act and _coconut.len(_coconut_match_temp_13) == 3 else _coconut_match_data_fields(_coconut_match_temp_13, _Act, '_Act', 3)  #47 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_14  #47 (line in Coconut source)
                        if _coconut_match_temp_15 is not None:  #47 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_15[0]  #47 (line in Coconut source)
                            _coconut_match_set_name_down = _coconut_match_temp_15[1]  #47 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_15[2]  #47 (line in Coconut source)
                            if not _coconut_match_kwargs:  #47 (line in Coconut source)
                                _coconut_match_check_1 = True  #47 (line in Coconut source)
                if _coconut_match_check_1:  #47 (line in Coconut source)
                    up = _coconut_match_set_name_up  #47 (line in Coconut source)
                    down = _coconut_match_set_name_down  #47 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #47 (line in Coconut source)
                    func = _coconut_match_set_name_func  #47 (line in Coconut source)

                    return _Act(up, down, tree.__fmap__(func))  #47 (line in Coconut source)

            if not _coconut_match_check_1:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #48 (line in Coconut source)
                if TYPE_CHECKING:  #48 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #48 (line in Coconut source)
                    _coconut_match_set_name_up = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_tree = _coconut_sentinel  #48 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_sentinel  #48 (line in Coconut source)
                    up = _coconut_sentinel  #48 (line in Coconut source)
                    x = _coconut_sentinel  #48 (line in Coconut source)
                    tree = _coconut_sentinel  #48 (line in Coconut source)
                    func = _coconut_sentinel  #48 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #48 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #48 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, _Annot):  #48 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Annot and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, _Annot, '_Annot', 3)  #48 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_17  #48 (line in Coconut source)
                        if _coconut_match_temp_18 is not None:  #48 (line in Coconut source)
                            _coconut_match_set_name_up = _coconut_match_temp_18[0]  #48 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[1]  #48 (line in Coconut source)
                            _coconut_match_set_name_tree = _coconut_match_temp_18[2]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_1 = True  #48 (line in Coconut source)
                if _coconut_match_check_1:  #48 (line in Coconut source)
                    up = _coconut_match_set_name_up  #48 (line in Coconut source)
                    x = _coconut_match_set_name_x  #48 (line in Coconut source)
                    tree = _coconut_match_set_name_tree  #48 (line in Coconut source)
                    func = _coconut_match_set_name_func  #48 (line in Coconut source)

                    return _Annot(up, x, tree.__fmap__(func))  #48 (line in Coconut source)

            if not _coconut_match_check_1:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #49 (line in Coconut source)
                if TYPE_CHECKING:  #49 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #49 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_sentinel  #49 (line in Coconut source)
                    self = _coconut_sentinel  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #49 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #49 (line in Coconut source)
                    if not _coconut_match_kwargs:  #49 (line in Coconut source)
                        _coconut_match_check_1 = True  #49 (line in Coconut source)
                if _coconut_match_check_1:  #49 (line in Coconut source)
                    self = _coconut_match_set_name_self  #49 (line in Coconut source)

                    return self  #49 (line in Coconut source)



            if _coconut_match_check_1 is False:  #43 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__:', _coconut_match_args, _coconut_match_kwargs)  #43 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #21 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DUALTree'))(_coconut_union_DUALTree)  #21 (line in Coconut source)
class _Empty(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields__LeafU(_coconut.typing.Tuple['_coconut_typevar_U_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #28 (line in Coconut source)
        __match_args__ = ('up',)  #28 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0') -> '_LeafU[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields__LeafU(_coconut.typing.NamedTuple("_LeafU", [("up", '_coconut_typevar_U_0')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class _LeafU(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('up',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        up: _coconut_typevar_U_0  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up',))  #28 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields__Leaf(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_L_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #29 (line in Coconut source)
        __match_args__ = ('up', 'value')  #29 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', value: '_coconut_typevar_L_0') -> '_Leaf[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut_typevar_L_0]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def value(self) -> '_coconut_typevar_L_0':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields__Leaf(_coconut.typing.NamedTuple("_Leaf", [("up", '_coconut_typevar_U_0'), ("value", '_coconut_typevar_L_0')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class _Leaf(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('up', 'value')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        up: _coconut_typevar_U_0  #29 (line in Coconut source)
        value: _coconut_typevar_L_0  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, value,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'value'))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut.typing.Tuple['_coconut_typevar_U_0', 'T.Tuple[T.Any, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #30 (line in Coconut source)
        __match_args__ = ('up', 'trees')  #30 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', trees: 'T.Tuple[T.Any, ...]') -> '_Concat[_coconut.typing.Any, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def trees(self) -> 'T.Tuple[T.Any, ...]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields__Concat(_coconut.typing.NamedTuple("_Concat", [("up", '_coconut_typevar_U_0'), ("trees", 'T.Tuple[T.Any, ...]')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class _Concat(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('up', 'trees')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        up: _coconut_typevar_U_0  #30 (line in Coconut source)
        trees: T.Tuple[T.Any, ...]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, trees,) = _coconut.data_field_getters(2)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'trees'))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields__Act(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_D_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #31 (line in Coconut source)
        __match_args__ = ('up', 'down', 'tree')  #31 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', down: '_coconut_typevar_D_0', tree: 'T.Any') -> '_Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut.typing.Any, _coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def down(self) -> '_coconut_typevar_D_0':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def tree(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields__Act(_coconut.typing.NamedTuple("_Act", [("up", '_coconut_typevar_U_0'), ("down", '_coconut_typevar_D_0'), ("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class _Act(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('up', 'down', 'tree')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        up: _coconut_typevar_U_0  #31 (line in Coconut source)
        down: _coconut_typevar_D_0  #31 (line in Coconut source)
        tree: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, down, tree,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'down', 'tree'))  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields__Annot(_coconut.typing.Tuple['_coconut_typevar_U_0', '_coconut_typevar_A_0', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #32 (line in Coconut source)
        __match_args__ = ('up', 'annotation', 'tree')  #32 (line in Coconut source)
        def __new__(cls, up: '_coconut_typevar_U_0', annotation: '_coconut_typevar_A_0', tree: 'T.Any') -> '_Annot[_coconut.typing.Any, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut.typing.Any]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def up(self) -> '_coconut_typevar_U_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def annotation(self) -> '_coconut_typevar_A_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def tree(self) -> 'T.Any':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields__Annot(_coconut.typing.NamedTuple("_Annot", [("up", '_coconut_typevar_U_0'), ("annotation", '_coconut_typevar_A_0'), ("tree", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class _Annot(_coconut_union_DUALTree[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut_data_fields__Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('up', 'annotation', 'tree')  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        up: _coconut_typevar_U_0  #32 (line in Coconut source)
        annotation: _coconut_typevar_A_0  #32 (line in Coconut source)
        tree: T.Any  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (up, annotation, tree,) = _coconut.data_field_getters(3)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('up', 'annotation', 'tree'))  #32 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    DUALTree = _coconut.typing.Union[_Empty[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _LeafU[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Leaf[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Concat[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Act[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0], _Annot[_coconut_typevar_D_0, _coconut_typevar_U_0, _coconut_typevar_A_0, _coconut_typevar_L_0]]  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    _coconut_union_DUALTree.__union_variants__ = (_Empty, _LeafU, _Leaf, _Concat, _Act, _Annot)  #21 (line in Coconut source)
    _coconut_union_DUALTree.__union__ = _coconut_union_DUALTree  #21 (line in Coconut source)
    DUALTree = _coconut_union_DUALTree  #21 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    def _side_by_side(tree: T.Any) -> T.Tuple[T.Any, ...]:  #52 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    @_coconut_match_params('0 tree', {"tree": 'T.Any', "return": 'T.Tuple[T.Any, ...]'})  #52 (line in Coconut source)
    def _side_by_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #52 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #52 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #52 (line in Coconut source)

        if TYPE_CHECKING:  #52 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #52 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #52 (line in Coconut source)
        if not _coconut_match_check_2:  #54 (line in Coconut source)
            if TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #54 (line in Coconut source)
                trees = _coconut_sentinel  #54 (line in Coconut source)
            if _coconut_match_args_len == 1:  #54 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #54 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _Concat):  #54 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is _Concat and _coconut.len(_coconut_match_temp_19) == 2 else _coconut_match_data_fields(_coconut_match_temp_19, _Concat, '_Concat', 2)  #54 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #54 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_20[1]  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_2 = True  #54 (line in Coconut source)
            if _coconut_match_check_2:  #54 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #54 (line in Coconut source)

                return trees  #54 (line in Coconut source)

        if not _coconut_match_check_2:  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #55 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #55 (line in Coconut source)
                tree = _coconut_sentinel  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  #55 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_21  #55 (line in Coconut source)
                if not _coconut_match_kwargs:  #55 (line in Coconut source)
                    _coconut_match_check_2 = True  #55 (line in Coconut source)
            if _coconut_match_check_2:  #55 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #55 (line in Coconut source)

                return (tree,)  #55 (line in Coconut source)


#: empty :: DUALTree d u a l

        if _coconut_match_check_2 is False:  #52 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _side_by_side:', _coconut_match_args, _coconut_match_kwargs)  #52 (line in Coconut source)




empty: DUALTree[T.Any, T.Any, T.Any, T.Any] = _Empty()  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)


_coconut_typevar_U_1 = _coconut.typing.TypeVar("_coconut_typevar_U_1", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_L_1 = _coconut.typing.TypeVar("_coconut_typevar_L_1", infer_variance=True)  #62 (line in Coconut source)

def leaf(up: _coconut_typevar_U_1, x: _coconut_typevar_L_1) -> DUALTree[T.Any, _coconut_typevar_U_1, T.Any, _coconut_typevar_L_1]:  #62 (line in Coconut source)
    """
    leaf :: u -> l -> DUALTree d u a l
    """  #65 (line in Coconut source)
    return _Leaf(up, x)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leaf)  #62 (line in Coconut source)


_coconut_typevar_U_2 = _coconut.typing.TypeVar("_coconut_typevar_U_2", infer_variance=True)  #69 (line in Coconut source)

def leafU(up: _coconut_typevar_U_2) -> DUALTree[T.Any, _coconut_typevar_U_2, T.Any, T.Any]:  #69 (line in Coconut source)
    """
    leafU :: u -> DUALTree d u a l
    -- a leaf with only an annotation
    """  #73 (line in Coconut source)
    return _LeafU(up)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(leafU)  #69 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)
    def annot(x: _coconut_typevar_A_1, tree: DUALTree[T.Any, T.Any, _coconut_typevar_A_1, T.Any]) -> DUALTree[T.Any, T.Any, _coconut_typevar_A_1, T.Any]:  #77 (line in Coconut source)
        """
    annot :: (Semigroup u, Action d u) => a -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation at its root, which doesn't go anywhere
    """  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    @_coconut_match_params('0 x, tree')  #77 (line in Coconut source)
    def annot(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """
    annot :: (Semigroup u, Action d u) => a -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation at its root, which doesn't go anywhere
    """  #77 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #77 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
        if not _coconut_match_check_3:  #83 (line in Coconut source)
            if _coconut_match_args_len == 2:  #83 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, _Empty):  #83 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is _Empty and _coconut.len(_coconut_match_temp_22) == 0 else _coconut_match_data_fields(_coconut_match_temp_22, _Empty, '_Empty', 0)  #83 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_3 = True  #83 (line in Coconut source)
            if _coconut_match_check_3:  #83 (line in Coconut source)

                return empty  #83 (line in Coconut source)

        if not _coconut_match_check_3:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #84 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #84 (line in Coconut source)
                x = _coconut_sentinel  #84 (line in Coconut source)
                tree = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_24  #84 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_25  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_3 = True  #84 (line in Coconut source)
            if _coconut_match_check_3:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #84 (line in Coconut source)

                return _Annot(tree.up, x, tree)  #84 (line in Coconut source)



        if _coconut_match_check_3 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def annot[A]:', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    _coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #87 (line in Coconut source)
    def applyD(down: _coconut_typevar_D_1, tree: DUALTree[_coconut_typevar_D_1, T.Any, T.Any, T.Any]) -> DUALTree[_coconut_typevar_D_1, T.Any, T.Any, T.Any]:  #87 (line in Coconut source)
        """
    applyD :: (Semigroup d, Semigroup u, Action d u) => d -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes down from its root
    """  #87 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    @_coconut_match_params('0 down, tree')  #87 (line in Coconut source)
    def applyD(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    applyD :: (Semigroup d, Semigroup u, Action d u) => d -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes down from its root
    """  #87 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        if TYPE_CHECKING:  #87 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #87 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_4:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2:  #93 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, _Empty):  #93 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is _Empty and _coconut.len(_coconut_match_temp_26) == 0 else _coconut_match_data_fields(_coconut_match_temp_26, _Empty, '_Empty', 0)  #93 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_4 = True  #93 (line in Coconut source)
            if _coconut_match_check_4:  #93 (line in Coconut source)

                return empty  #93 (line in Coconut source)

        if not _coconut_match_check_4:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #94 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #94 (line in Coconut source)
                down = _coconut_sentinel  #94 (line in Coconut source)
                up = _coconut_sentinel  #94 (line in Coconut source)
                inner = _coconut_sentinel  #94 (line in Coconut source)
                tree = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("down" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_args[0]  #94 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, _Act):  #94 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28 if _coconut_type(_coconut_match_temp_28) is _Act and _coconut.len(_coconut_match_temp_28) == 3 else _coconut_match_data_fields(_coconut_match_temp_28, _Act, '_Act', 3)  #94 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #94 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_29[0]  #94 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_29[1]  #94 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_29[2]  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_4 = True  #94 (line in Coconut source)
            if _coconut_match_check_4:  #94 (line in Coconut source)
                down = _coconut_match_set_name_down  #94 (line in Coconut source)
                up = _coconut_match_set_name_up  #94 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #94 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #94 (line in Coconut source)

                return _Act(act(down, up), mappend(down, inner), tree)  #94 (line in Coconut source)

        if not _coconut_match_check_4:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #95 (line in Coconut source)
                down = _coconut_sentinel  #95 (line in Coconut source)
                tree = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("down" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("tree" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("down")  #95 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("tree")  #95 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_match_temp_30  #95 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_31  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_4 = True  #95 (line in Coconut source)
            if _coconut_match_check_4:  #95 (line in Coconut source)
                down = _coconut_match_set_name_down  #95 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #95 (line in Coconut source)

                return _Act(act(down, tree.up), down, tree)  #95 (line in Coconut source)



        if _coconut_match_check_4 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def applyD[D]:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




_coconut_typevar_U_3 = _coconut.typing.TypeVar("_coconut_typevar_U_3", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def applyUpre(up: _coconut_typevar_U_3, tree: DUALTree[T.Any, _coconut_typevar_U_3, T.Any, T.Any]) -> DUALTree[T.Any, _coconut_typevar_U_3, T.Any, T.Any]:  #98 (line in Coconut source)
    """
    applyUpre :: (Semigroup u, Action d u) => u -> DUALTree d u a l -> DUALTree d u a l
    -- with an annotation that goes up, before what's gone up from the tree
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(leafU(up), tree)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyUpre)  #98 (line in Coconut source)


_coconut_typevar_U_4 = _coconut.typing.TypeVar("_coconut_typevar_U_4", infer_variance=True)  #106 (line in Coconut source)

@_coconut_tco  #106 (line in Coconut source)
def applyUpost(up: _coconut_typevar_U_4, tree: DUALTree[T.Any, _coconut_typevar_U_4, T.Any, T.Any]) -> DUALTree[T.Any, _coconut_typevar_U_4, T.Any, T.Any]:  #106 (line in Coconut source)
    """
    applyUpost :: (Semigroup u, Action d u) => u -> DUALTree d u a l -> DUALTree d u a l
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of(mappend)(tree, leafU(up))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(applyUpost)  #106 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    def mapU(func: _coconut.typing.Callable[[T.Any], T.Any], tree: DUALTree[T.Any, T.Any, T.Any, T.Any]) -> DUALTree[T.Any, T.Any, T.Any, T.Any]:  #113 (line in Coconut source)
        """
    mapU :: (u -> u') -> DUALTree d u a l -> DUALTree d u' a l
    -- where func(act(d, u)) should be act(d, func(u))
    """  #113 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #113 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(func: _coconut.typing.Callable[[T.Any], T.Any], tree: DUALTree[T.Any, T.Any, T.Any, T.Any]) -> None:  #113 (line in Coconut source)
        if _coconut.isinstance(tree, _Empty) or _coconut.isinstance(tree, _LeafU) or _coconut.isinstance(tree, _Leaf) or _coconut.isinstance(tree, _Concat) or _coconut.isinstance(tree, _Act) or _coconut.isinstance(tree, _Annot):  #113 (line in Coconut source)
            pass  #113 (line in Coconut source)
        else:  #113 (line in Coconut source)
            _coconut.match_must_be_total(tree)  #113 (line in Coconut source)

else:  #113 (line in Coconut source)
    @_coconut_match_params('2 func, tree', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "tree": 'DUALTree[T.Any, T.Any, T.Any, T.Any]', "return": 'DUALTree[T.Any, T.Any, T.Any, T.Any]'})  #113 (line in Coconut source)
    def mapU(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #113 (line in Coconut source)
        """
    mapU :: (u -> u') -> DUALTree d u a l -> DUALTree d u' a l
    -- where func(act(d, u)) should be act(d, func(u))
    """  #113 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #113 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #113 (line in Coconut source)

        if TYPE_CHECKING:  #113 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #113 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #113 (line in Coconut source)
        if not _coconut_match_check_5:  #119 (line in Coconut source)
            if _coconut_match_args_len == 2:  #119 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, _Empty):  #119 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_32 if _coconut_type(_coconut_match_temp_32) is _Empty and _coconut.len(_coconut_match_temp_32) == 0 else _coconut_match_data_fields(_coconut_match_temp_32, _Empty, '_Empty', 0)  #119 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_5 = True  #119 (line in Coconut source)
            if _coconut_match_check_5:  #119 (line in Coconut source)

                return empty  #119 (line in Coconut source)

        if not _coconut_match_check_5:  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #120 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #120 (line in Coconut source)
                func = _coconut_sentinel  #120 (line in Coconut source)
                up = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, _LeafU):  #120 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_temp_34 if _coconut_type(_coconut_match_temp_34) is _LeafU and _coconut.len(_coconut_match_temp_34) == 1 else _coconut_match_data_fields(_coconut_match_temp_34, _LeafU, '_LeafU', 1)  #120 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_35[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_5 = True  #120 (line in Coconut source)
            if _coconut_match_check_5:  #120 (line in Coconut source)
                func = _coconut_match_set_name_func  #120 (line in Coconut source)
                up = _coconut_match_set_name_up  #120 (line in Coconut source)

                return _LeafU(func(up))  #120 (line in Coconut source)

        if not _coconut_match_check_5:  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #121 (line in Coconut source)
                func = _coconut_sentinel  #121 (line in Coconut source)
                up = _coconut_sentinel  #121 (line in Coconut source)
                x = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #121 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #121 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, _Leaf):  #121 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_temp_36 if _coconut_type(_coconut_match_temp_36) is _Leaf and _coconut.len(_coconut_match_temp_36) == 2 else _coconut_match_data_fields(_coconut_match_temp_36, _Leaf, '_Leaf', 2)  #121 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_37[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[1]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_5 = True  #121 (line in Coconut source)
            if _coconut_match_check_5:  #121 (line in Coconut source)
                func = _coconut_match_set_name_func  #121 (line in Coconut source)
                up = _coconut_match_set_name_up  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)

                return _Leaf(func(up), x)  #121 (line in Coconut source)

        if not _coconut_match_check_5:  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #122 (line in Coconut source)
                func = _coconut_sentinel  #122 (line in Coconut source)
                up = _coconut_sentinel  #122 (line in Coconut source)
                trees = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #122 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[1]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, _Concat):  #122 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_temp_38 if _coconut_type(_coconut_match_temp_38) is _Concat and _coconut.len(_coconut_match_temp_38) == 2 else _coconut_match_data_fields(_coconut_match_temp_38, _Concat, '_Concat', 2)  #122 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_39[0]  #122 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_39[1]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_5 = True  #122 (line in Coconut source)
            if _coconut_match_check_5:  #122 (line in Coconut source)
                func = _coconut_match_set_name_func  #122 (line in Coconut source)
                up = _coconut_match_set_name_up  #122 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #122 (line in Coconut source)

                return _Concat(func(up), tuple((mapU(func, tree) for tree in trees)))  #122 (line in Coconut source)

        if not _coconut_match_check_5:  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_down = _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #123 (line in Coconut source)
                func = _coconut_sentinel  #123 (line in Coconut source)
                up = _coconut_sentinel  #123 (line in Coconut source)
                down = _coconut_sentinel  #123 (line in Coconut source)
                tree = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, _Act):  #123 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_temp_40 if _coconut_type(_coconut_match_temp_40) is _Act and _coconut.len(_coconut_match_temp_40) == 3 else _coconut_match_data_fields(_coconut_match_temp_40, _Act, '_Act', 3)  #123 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_41[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_down = _coconut_match_temp_41[1]  #123 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_41[2]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_5 = True  #123 (line in Coconut source)
            if _coconut_match_check_5:  #123 (line in Coconut source)
                func = _coconut_match_set_name_func  #123 (line in Coconut source)
                up = _coconut_match_set_name_up  #123 (line in Coconut source)
                down = _coconut_match_set_name_down  #123 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #123 (line in Coconut source)

                return _Act(func(up), down, mapU(func, tree))  #123 (line in Coconut source)

        if not _coconut_match_check_5:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_up = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #124 (line in Coconut source)
                func = _coconut_sentinel  #124 (line in Coconut source)
                up = _coconut_sentinel  #124 (line in Coconut source)
                x = _coconut_sentinel  #124 (line in Coconut source)
                tree = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, _Annot):  #124 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_temp_42 if _coconut_type(_coconut_match_temp_42) is _Annot and _coconut.len(_coconut_match_temp_42) == 3 else _coconut_match_data_fields(_coconut_match_temp_42, _Annot, '_Annot', 3)  #124 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_up = _coconut_match_temp_43[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_43[1]  #124 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_43[2]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_5 = True  #124 (line in Coconut source)
            if _coconut_match_check_5:  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                up = _coconut_match_set_name_up  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #124 (line in Coconut source)

                return _Annot(func(up), x, mapU(func, tree))  #124 (line in Coconut source)



        if _coconut_match_check_5 is False:  #113 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapU:', _coconut_match_args, _coconut_match_kwargs)  #113 (line in Coconut source)




if TYPE_CHECKING:  #127 (line in Coconut source)
    _coconut_typevar_U_5 = _coconut.typing.TypeVar("_coconut_typevar_U_5", infer_variance=True)  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def getU(tree: DUALTree[T.Any, _coconut_typevar_U_5, T.Any, T.Any]) -> Maybe[_coconut_typevar_U_5]:  #127 (line in Coconut source)
        """
    getU :: DUALTree d u a l -> Maybe u
    -- everything that's gone up
    """  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 tree')  #131 (line in Coconut source)
    def getU(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    getU :: DUALTree d u a l -> Maybe u
    -- everything that's gone up
    """  #127 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_6:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, _Empty):  #133 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_temp_44 if _coconut_type(_coconut_match_temp_44) is _Empty and _coconut.len(_coconut_match_temp_44) == 0 else _coconut_match_data_fields(_coconut_match_temp_44, _Empty, '_Empty', 0)  #133 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_6 = True  #133 (line in Coconut source)
            if _coconut_match_check_6:  #133 (line in Coconut source)

                return nothing  #133 (line in Coconut source)

        if not _coconut_match_check_6:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #134 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #134 (line in Coconut source)
                tree = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tree" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tree")  #134 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_match_temp_46  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_6 = True  #134 (line in Coconut source)
            if _coconut_match_check_6:  #134 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #134 (line in Coconut source)

                return _coconut_tail_call_of(Just)(tree.up)  #134 (line in Coconut source)



        if _coconut_match_check_6 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getU[U]:', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_L_2 = _coconut.typing.TypeVar("_coconut_typevar_L_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #137 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def foldDUAL(  #137 (line in Coconut source)
    leaf_func: _coconut.typing.Callable[[_coconut_typevar_D_2, _coconut_typevar_L_2], _coconut_typevar_R_0],  #138 (line in Coconut source)
    leaf_u: _coconut_typevar_R_0,  #139 (line in Coconut source)
    con: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_R_0]], _coconut_typevar_R_0],  #140 (line in Coconut source)
    down: _coconut.typing.Callable[[_coconut_typevar_D_2, _coconut_typevar_R_0], _coconut_typevar_R_0],  #141 (line in Coconut source)
    ann: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_R_0], _coconut_typevar_R_0],  #142 (line in Coconut source)
    tree: DUALTree[_coconut_typevar_D_2, T.Any, _coconut_typevar_A_2, _coconut_typevar_L_2],  #143 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_R_0]:  #144 (line in Coconut source)
    """
    foldDUAL
        :: (Semigroup d, Monoid d)
        => (d -> l -> r) -> r -> (NonEmpty r -> r) -> (d -> r -> r) -> (a -> r -> r) -> DUALTree d u a l -> Maybe r
    -- with functions for a leaf (which is given everything that's gone down to
    --  it), an empty leaf, trees next to each other, an annotation that goes
    --  down, and one that doesn't
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_folded)(leaf_func, leaf_u, con, lambda _above, d, r: down(d, r), lambda _above, x, r: ann(x, r), tree)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldDUAL)  #137 (line in Coconut source)


_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_L_3 = _coconut.typing.TypeVar("_coconut_typevar_L_3", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #156 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def _folded(  #156 (line in Coconut source)
    leaf_func: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_L_3], _coconut_typevar_R_1],  #157 (line in Coconut source)
    leaf_u: _coconut_typevar_R_1,  #158 (line in Coconut source)
    con: _coconut.typing.Callable[[_coconut.typing.Sequence[_coconut_typevar_R_1]], _coconut_typevar_R_1],  #159 (line in Coconut source)
    down: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_D_3, _coconut_typevar_R_1], _coconut_typevar_R_1],  #160 (line in Coconut source)
    ann: _coconut.typing.Callable[[_coconut_typevar_D_3, _coconut_typevar_A_3, _coconut_typevar_R_1], _coconut_typevar_R_1],  #161 (line in Coconut source)
    tree: DUALTree[_coconut_typevar_D_3, T.Any, _coconut_typevar_A_3, _coconut_typevar_L_3],  #162 (line in Coconut source)
    ) -> Maybe[_coconut_typevar_R_1]:  #163 (line in Coconut source)
    """foldDUAL, whose functions for annotations also get what's gone down to them."""  #164 (line in Coconut source)
    if (isinstance)(tree, _Empty):  #165 (line in Coconut source)
        return nothing  #166 (line in Coconut source)

# each result is made from the ones after it, which are all of what's below it
    if TYPE_CHECKING:  #169 (line in Coconut source)
        def join(done: T.Any, place: T.Any) -> T.Any:  #169 (line in Coconut source)

            return _coconut.typing.cast(_coconut.typing.Any, ...)  #169 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_1(done: T.Any, place: T.Any) -> None:  #169 (line in Coconut source)
            if _coconut.isinstance(place, _coconut.tuple) and _coconut.len(place) == 2:  #169 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = place[1]  #169 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _LeafU) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _Leaf) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _Concat):  #169 (line in Coconut source)
                    pass  #169 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _Act):  #169 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #169 (line in Coconut source)
                    if _coconut.isinstance(done, _coconut.tuple) and _coconut.len(done) == 2:  #169 (line in Coconut source)
                        pass  #169 (line in Coconut source)
                    else:  #169 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(done, done if not _coconut.isinstance(done, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #169 (line in Coconut source)
                elif _coconut.isinstance(_coconut_exhaustiveness_field_0, _Annot):  #169 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #169 (line in Coconut source)
                    if _coconut.isinstance(done, _coconut.tuple) and _coconut.len(done) == 2:  #169 (line in Coconut source)
                        pass  #169 (line in Coconut source)
                    else:  #169 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(done, done if not _coconut.isinstance(done, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #169 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(place, place if not _coconut.isinstance(place, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #169 (line in Coconut source)

    else:  #169 (line in Coconut source)
        @_coconut_match_params('2 done, place', {"done": 'T.Any', "place": 'T.Any', "return": 'T.Any'}, closure={"T": lambda: T})  #169 (line in Coconut source)
        def join(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #169 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #169 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
            if not _coconut_match_check_7:  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #171 (line in Coconut source)
                    done = _coconut_sentinel  #171 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #171 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #171 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1]  #171 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list) or _coconut.isinstance(_coconut_match_temp_47, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_47) == 2):  #171 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47[1]  #171 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_48, _LeafU):  #171 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_48 if _coconut_type(_coconut_match_temp_48) is _LeafU and _coconut.len(_coconut_match_temp_48) == 1 else _coconut_match_data_fields(_coconut_match_temp_48, _LeafU, '_LeafU', 1)  #171 (line in Coconut source)
                            if _coconut_match_temp_49 is not None:  #171 (line in Coconut source)
                                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                    _coconut_match_check_7 = True  #171 (line in Coconut source)
                if _coconut_match_check_7:  #171 (line in Coconut source)
                    done = _coconut_match_set_name_done  #171 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_47, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_47, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_47, _coconut.str_like_types)):  #171 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def join:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)

                    return (leaf_u, done)  #171 (line in Coconut source)

            if not _coconut_match_check_7:  #172 (line in Coconut source)
                if not TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 2 else -1  #172 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #172 (line in Coconut source)
                    if TYPE_CHECKING:  #172 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #172 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #172 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_sentinel  #172 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #172 (line in Coconut source)
                        done = _coconut_sentinel  #172 (line in Coconut source)
                        above = _coconut_sentinel  #172 (line in Coconut source)
                        x = _coconut_sentinel  #172 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #172 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_args[1]  #172 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_50) == 2):  #172 (line in Coconut source)
                            _coconut_match_set_name_above = _coconut_match_temp_50[0]  #172 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_50[1]  #172 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_51, _Leaf):  #172 (line in Coconut source)
                                _coconut_match_temp_52 = _coconut_match_temp_51 if _coconut_type(_coconut_match_temp_51) is _Leaf and _coconut.len(_coconut_match_temp_51) == 2 else _coconut_match_data_fields(_coconut_match_temp_51, _Leaf, '_Leaf', 2)  #172 (line in Coconut source)
                                if _coconut_match_temp_52 is not None:  #172 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_52[1]  #172 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                        _coconut_match_check_7 = True  #172 (line in Coconut source)
                    if _coconut_match_check_7:  #172 (line in Coconut source)
                        done = _coconut_match_set_name_done  #172 (line in Coconut source)
                        above = _coconut_match_set_name_above  #172 (line in Coconut source)
                        x = _coconut_match_set_name_x  #172 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #172 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def join:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)

                        return (leaf_func(above, x), done)  #172 (line in Coconut source)

            if not _coconut_match_check_7:  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #173 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_d = _coconut_sentinel  #173 (line in Coconut source)
                    r = _coconut_sentinel  #173 (line in Coconut source)
                    done = _coconut_sentinel  #173 (line in Coconut source)
                    above = _coconut_sentinel  #173 (line in Coconut source)
                    d = _coconut_sentinel  #173 (line in Coconut source)
                if _coconut_match_args_len == 2:  #173 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #173 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_args[1]  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_53) == 2) and ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_54) == 2):  #173 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_53[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_53[1]  #173 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_match_temp_54[0]  #173 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54[1]  #173 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_55, _Act):  #173 (line in Coconut source)
                            _coconut_match_temp_56 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is _Act and _coconut.len(_coconut_match_temp_55) == 3 else _coconut_match_data_fields(_coconut_match_temp_55, _Act, '_Act', 3)  #173 (line in Coconut source)
                            if _coconut_match_temp_56 is not None:  #173 (line in Coconut source)
                                _coconut_match_set_name_d = _coconut_match_temp_56[1]  #173 (line in Coconut source)
                                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                                    _coconut_match_check_7 = True  #173 (line in Coconut source)
                if _coconut_match_check_7:  #173 (line in Coconut source)
                    r = _coconut_match_set_name_r  #173 (line in Coconut source)
                    done = _coconut_match_set_name_done  #173 (line in Coconut source)
                    above = _coconut_match_set_name_above  #173 (line in Coconut source)
                    d = _coconut_match_set_name_d  #173 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #173 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def join:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)

                    return (down(above, d, r), done)  #173 (line in Coconut source)

            if not _coconut_match_check_7:  #174 (line in Coconut source)
                if TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #174 (line in Coconut source)
                    _coconut_match_set_name_r = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_match_set_name_above = _coconut_sentinel  #174 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #174 (line in Coconut source)
                    r = _coconut_sentinel  #174 (line in Coconut source)
                    done = _coconut_sentinel  #174 (line in Coconut source)
                    above = _coconut_sentinel  #174 (line in Coconut source)
                    x = _coconut_sentinel  #174 (line in Coconut source)
                if _coconut_match_args_len == 2:  #174 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_args[0]  #174 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[1]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_57) == 2) and ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #174 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_57[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_57[1]  #174 (line in Coconut source)
                        _coconut_match_set_name_above = _coconut_match_temp_58[0]  #174 (line in Coconut source)
                        _coconut_match_temp_59 = _coconut_match_temp_58[1]  #174 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_59, _Annot):  #174 (line in Coconut source)
                            _coconut_match_temp_60 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is _Annot and _coconut.len(_coconut_match_temp_59) == 3 else _coconut_match_data_fields(_coconut_match_temp_59, _Annot, '_Annot', 3)  #174 (line in Coconut source)
                            if _coconut_match_temp_60 is not None:  #174 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_60[1]  #174 (line in Coconut source)
                                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                    _coconut_match_check_7 = True  #174 (line in Coconut source)
                if _coconut_match_check_7:  #174 (line in Coconut source)
                    r = _coconut_match_set_name_r  #174 (line in Coconut source)
                    done = _coconut_match_set_name_done  #174 (line in Coconut source)
                    above = _coconut_match_set_name_above  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  #174 (line in Coconut source)
                    if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def join:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                    return (ann(above, x, r), done)  #174 (line in Coconut source)

            if not _coconut_match_check_7:  #175 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #175 (line in Coconut source)
                    if TYPE_CHECKING:  #175 (line in Coconut source)
                        _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_sentinel  #175 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_sentinel  #175 (line in Coconut source)
                        done = _coconut_sentinel  #175 (line in Coconut source)
                        trees = _coconut_sentinel  #175 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("done" not in _coconut_match_kwargs):  #175 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_args[0]  #175 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_args[1]  #175 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list) or _coconut.isinstance(_coconut_match_temp_61, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_61) == 2):  #175 (line in Coconut source)
                            _coconut_match_temp_62 = _coconut_match_temp_61[1]  #175 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_62, _Concat):  #175 (line in Coconut source)
                                _coconut_match_temp_63 = _coconut_match_temp_62 if _coconut_type(_coconut_match_temp_62) is _Concat and _coconut.len(_coconut_match_temp_62) == 2 else _coconut_match_data_fields(_coconut_match_temp_62, _Concat, '_Concat', 2)  #175 (line in Coconut source)
                                if _coconut_match_temp_63 is not None:  #175 (line in Coconut source)
                                    _coconut_match_set_name_trees = _coconut_match_temp_63[1]  #175 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #175 (line in Coconut source)
                                        _coconut_match_check_7 = True  #175 (line in Coconut source)
                    if _coconut_match_check_7:  #175 (line in Coconut source)
                        done = _coconut_match_set_name_done  #175 (line in Coconut source)
                        trees = _coconut_match_set_name_trees  #175 (line in Coconut source)
                        if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_61, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_61, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_61, _coconut.str_like_types)):  #175 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def join:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)

                        stacks = (list)(_coconut_iter_getitem(iterate(_coconut.operator.itemgetter((1)), done), _coconut.slice(None, len(trees) + 1)))  #176 (line in Coconut source)
                        return (con([stack[0] for stack in stacks[:-1]]), stacks[-1])  #177 (line in Coconut source)


            if _coconut_match_check_7 is False:  #169 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def join:', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




    return _coconut_tail_call_of(Just)(reduce(join, reversed(_places(tree)), ())[0])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded)  #156 (line in Coconut source)


def _places(tree: DUALTree[T.Any, T.Any, T.Any, T.Any]) -> T.List[T.Any]:  #182 (line in Coconut source)
    """Every tree in this one, each before those inside it, with what's gone down to it."""  #183 (line in Coconut source)
    return (list)(unfold(_next_place, ((mempty, tree), ())))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_places)  #182 (line in Coconut source)


if TYPE_CHECKING:  #187 (line in Coconut source)
    def _next_place(stack: T.Any) -> T.Any:  #187 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #187 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(stack: T.Any) -> None:  #187 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0 or _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #187 (line in Coconut source)
            pass  #187 (line in Coconut source)
        else:  #187 (line in Coconut source)
            _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #187 (line in Coconut source)

else:  #187 (line in Coconut source)
    @_coconut_match_params('1 stack', {"stack": 'T.Any', "return": 'T.Any'})  #187 (line in Coconut source)
    def _next_place(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #187 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #187 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #187 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #187 (line in Coconut source)
        if not _coconut_match_check_8:  #189 (line in Coconut source)
            if _coconut_match_args_len == 1:  #189 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0]  #189 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list) or _coconut.isinstance(_coconut_match_temp_64, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_64) == 0):  #189 (line in Coconut source)
                    if not _coconut_match_kwargs:  #189 (line in Coconut source)
                        _coconut_match_check_8 = True  #189 (line in Coconut source)
            if _coconut_match_check_8:  #189 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_64, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_64, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_64, _coconut.str_like_types)):  #189 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_place:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #189 (line in Coconut source)

                return None  #189 (line in Coconut source)

        if not _coconut_match_check_8:  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_place = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #190 (line in Coconut source)
                place = _coconut_sentinel  #190 (line in Coconut source)
                rest = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0]  #190 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list) or _coconut.isinstance(_coconut_match_temp_65, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_65) == 2):  #190 (line in Coconut source)
                    _coconut_match_set_name_place = _coconut_match_temp_65[0]  #190 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_match_temp_65[1]  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_8 = True  #190 (line in Coconut source)
            if _coconut_match_check_8:  #190 (line in Coconut source)
                place = _coconut_match_set_name_place  #190 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #190 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_65, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_65, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_65, _coconut.str_like_types)):  #190 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_place:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

                above, tree = place  #191 (line in Coconut source)
                return (place, reduce(lambda stack, below: (below, stack), reversed(_below(above, tree)), rest))  #192 (line in Coconut source)



        if _coconut_match_check_8 is False:  #187 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_place:', _coconut_match_args, _coconut_match_kwargs)  #187 (line in Coconut source)




if TYPE_CHECKING:  #195 (line in Coconut source)
    def _below(above: T.Any, tree: T.Any) -> T.List[T.Any]:  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_match_params('2 above, tree', {"above": 'T.Any', "tree": 'T.Any', "return": 'T.List[T.Any]'})  #195 (line in Coconut source)
    def _below(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #195 (line in Coconut source)

        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        if not _coconut_match_check_9:  #197 (line in Coconut source)
            if TYPE_CHECKING:  #197 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #197 (line in Coconut source)
                _coconut_match_set_name_trees = _coconut_sentinel  #197 (line in Coconut source)
                above = _coconut_sentinel  #197 (line in Coconut source)
                trees = _coconut_sentinel  #197 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #197 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #197 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #197 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _Concat):  #197 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_temp_66 if _coconut_type(_coconut_match_temp_66) is _Concat and _coconut.len(_coconut_match_temp_66) == 2 else _coconut_match_data_fields(_coconut_match_temp_66, _Concat, '_Concat', 2)  #197 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #197 (line in Coconut source)
                        _coconut_match_set_name_trees = _coconut_match_temp_67[1]  #197 (line in Coconut source)
                        if not _coconut_match_kwargs:  #197 (line in Coconut source)
                            _coconut_match_check_9 = True  #197 (line in Coconut source)
            if _coconut_match_check_9:  #197 (line in Coconut source)
                above = _coconut_match_set_name_above  #197 (line in Coconut source)
                trees = _coconut_match_set_name_trees  #197 (line in Coconut source)

                return [(above, tree) for tree in trees]  #197 (line in Coconut source)

        if not _coconut_match_check_9:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #198 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #198 (line in Coconut source)
                above = _coconut_sentinel  #198 (line in Coconut source)
                d = _coconut_sentinel  #198 (line in Coconut source)
                tree = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #198 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #198 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #198 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, _Act):  #198 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_temp_68 if _coconut_type(_coconut_match_temp_68) is _Act and _coconut.len(_coconut_match_temp_68) == 3 else _coconut_match_data_fields(_coconut_match_temp_68, _Act, '_Act', 3)  #198 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #198 (line in Coconut source)
                        _coconut_match_set_name_d = _coconut_match_temp_69[1]  #198 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_69[2]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_9 = True  #198 (line in Coconut source)
            if _coconut_match_check_9:  #198 (line in Coconut source)
                above = _coconut_match_set_name_above  #198 (line in Coconut source)
                d = _coconut_match_set_name_d  #198 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #198 (line in Coconut source)

                return [(mappend(above, d), tree),]  #198 (line in Coconut source)

        if not _coconut_match_check_9:  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_sentinel  #199 (line in Coconut source)
                _coconut_match_set_name_tree = _coconut_sentinel  #199 (line in Coconut source)
                above = _coconut_sentinel  #199 (line in Coconut source)
                tree = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("above" not in _coconut_match_kwargs):  #199 (line in Coconut source)
                _coconut_match_set_name_above = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #199 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, _Annot):  #199 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_temp_70 if _coconut_type(_coconut_match_temp_70) is _Annot and _coconut.len(_coconut_match_temp_70) == 3 else _coconut_match_data_fields(_coconut_match_temp_70, _Annot, '_Annot', 3)  #199 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #199 (line in Coconut source)
                        _coconut_match_set_name_tree = _coconut_match_temp_71[2]  #199 (line in Coconut source)
                        if not _coconut_match_kwargs:  #199 (line in Coconut source)
                            _coconut_match_check_9 = True  #199 (line in Coconut source)
            if _coconut_match_check_9:  #199 (line in Coconut source)
                above = _coconut_match_set_name_above  #199 (line in Coconut source)
                tree = _coconut_match_set_name_tree  #199 (line in Coconut source)

                return [(above, tree),]  #199 (line in Coconut source)

        if not _coconut_match_check_9:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
            if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_9 = True  #200 (line in Coconut source)
            if _coconut_match_check_9:  #200 (line in Coconut source)

                return []  #200 (line in Coconut source)



        if _coconut_match_check_9 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _below:', _coconut_match_args, _coconut_match_kwargs)  #195 (line in Coconut source)




_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_L_4 = _coconut.typing.TypeVar("_coconut_typevar_L_4", infer_variance=True)  #203 (line in Coconut source)

def flatten(tree: DUALTree[_coconut_typevar_D_4, T.Any, T.Any, _coconut_typevar_L_4]) -> T.List[(_coconut.typing.Tuple[_coconut_typevar_L_4, _coconut_typevar_D_4])]:  #203 (line in Coconut source)
    """
    flatten :: (Semigroup d, Monoid d) => DUALTree d u a l -> [(l, d)]
    -- each value at a leaf, with everything that's gone down to it
    """  #207 (line in Coconut source)
    return [  #208 (line in Coconut source)
        (node.value, above)  #209 (line in Coconut source)
        for above, node in ([] if (isinstance)(tree, _Empty) else _places(tree))  #210 (line in Coconut source)
        if (isinstance)(node, _Leaf)]  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(flatten)  #203 (line in Coconut source)


__all__ = [  #215 (line in Coconut source)
    "DUALTree",  #216 (line in Coconut source)
    "empty",  #217 (line in Coconut source)
    "leaf",  #218 (line in Coconut source)
    "leafU",  #219 (line in Coconut source)
    "annot",  #220 (line in Coconut source)
    "applyD",  #221 (line in Coconut source)
    "applyUpre",  #222 (line in Coconut source)
    "applyUpost",  #223 (line in Coconut source)
    "mapU",  #224 (line in Coconut source)
    "getU",  #225 (line in Coconut source)
    "foldDUAL",  #226 (line in Coconut source)
    "flatten"]  #227 (line in Coconut source)
