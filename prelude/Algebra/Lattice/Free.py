#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2536e66a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Algebra/Lattice/Free.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Lattice.Free: the free lattice, whose values are formulas of joins
and meets, which are equal if they're the same in every distributive lattice.

    a, b, c = map(liftFree, "abc")
    a & (b | c) == (a & b) | (a & c)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.Algebra.Heyting.Free import _lower  #11 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import And  #12 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Expr  #12 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Implies  #12 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Or  #12 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Var  #12 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import proofSearch  #12 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #16 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #30 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #16 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.Tuple['Expr[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __match_args__ = ('toExpr',)  #16 (line in Coconut source)
        def __new__(cls, toExpr: 'Expr[_coconut_typevar_A_0]'):  #16 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #16 (line in Coconut source)
        @_coconut.property  #16 (line in Coconut source)
        def toExpr(self) -> 'Expr[_coconut_typevar_A_0]':  #16 (line in Coconut source)
            raise _coconut.NotImplementedError()  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.NamedTuple("Free", [("toExpr", 'Expr[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
        __slots__ = ()  #16 (line in Coconut source)
class Free(_coconut_data_fields_Free[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #16 (line in Coconut source)
    """
    data Free a = Var a | Free a :/\\: Free a | Free a :\\/: Free a
    -- a formula, whose Expr is how it's written
    """  #20 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('toExpr',)  #16 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        toExpr: Expr[_coconut_typevar_A_0]  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toExpr,) = _coconut.data_field_getters(1)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #16 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #16 (line in Coconut source)
        __iter_getitem__ = None  #16 (line in Coconut source)
    __hash__ = None  # type: ignore  #21 (line in Coconut source)

    @staticmethod  #23 (line in Coconut source)
    def __pure__(x: T.Any) -> Free[T.Any]:  #24 (line in Coconut source)
        return Free(Var(x))  #24 (line in Coconut source)


    def __fmap__(  #26 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Free[_coconut_typevar_B_0]:  #27 (line in Coconut source)
        return Free(  #26 (line in Coconut source)
            self.toExpr.__bind__(_coconut_base_compose(func, (Var, 0, False))))  #27 (line in Coconut source)


    @_coconut_tco  #30 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Free[_coconut_typevar_B_1]]) -> Free[_coconut_typevar_B_1]:  #30 (line in Coconut source)
        return _coconut_tail_call_of(substFree)(self, func)  #30 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __and__(self, other: Free[_coconut_typevar_B_2]) -> Free[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #32 (line in Coconut source)
        return _coconut_tail_call_of(_both)(And, self, other)  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __or__(self, other: Free[_coconut_typevar_B_3]) -> Free[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(_both)(Or, self, other)  #34 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __leq__(self, other: Free[T.Any]) -> bool:  #36 (line in Coconut source)
        return _coconut_tail_call_of(proofSearch)(  #36 (line in Coconut source)
            Implies(self.toExpr, other.toExpr))  #37 (line in Coconut source)


    @_coconut_tco  #40 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #40 (line in Coconut source)
        if TYPE_CHECKING:  #41 (line in Coconut source)
            return (_coconut.isinstance)(other, Free) and self.__leq__(other) and other.__leq__(self)  #41 (line in Coconut source)
        else:  #41 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Free)  #41 (line in Coconut source)
            if not _coconut_tail_operand_0:  #41 (line in Coconut source)
                return _coconut_tail_operand_0  #41 (line in Coconut source)
            _coconut_tail_operand_0 = self.__leq__(other)  #41 (line in Coconut source)
            if not _coconut_tail_operand_0:  #41 (line in Coconut source)
                return _coconut_tail_operand_0  #41 (line in Coconut source)
            return _coconut_tail_call_of(other.__leq__)(self)  #41 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #43 (line in Coconut source)
        return not self == other  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toExpr',))  #43 (line in Coconut source)

def _both(  #46 (line in Coconut source)
    node: _coconut.typing.Callable[[T.Any, T.Any], Expr[T.Any]],  #47 (line in Coconut source)
    x: Free[T.Any],  #48 (line in Coconut source)
    y: Free[T.Any]  #49 (line in Coconut source)
    ) -> Free[T.Any]:  #50 (line in Coconut source)
    return Free(node(x.toExpr, y.toExpr))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #46 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)

def liftFree(x: _coconut_typevar_A_1) -> Free[_coconut_typevar_A_1]:  #54 (line in Coconut source)
    """
    liftFree :: a -> Free a
    -- a variable
    """  #58 (line in Coconut source)
    return Free(Var(x))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftFree)  #54 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def lowerFree(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: Free[_coconut_typevar_A_2]) -> T.Any:  #62 (line in Coconut source)
    """
    lowerFree :: Lattice b => (a -> b) -> Free a -> b
    -- a formula in another lattice, given what its variables are
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(_lower)(func, x.toExpr)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerFree)  #62 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def retractFree(x: Free[T.Any]) -> T.Any:  #70 (line in Coconut source)
    """
    retractFree :: Lattice a => Free a -> a
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(lowerFree)(ident, x)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractFree)  #70 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def substFree(x: Free[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Free[_coconut_typevar_B_4]]) -> Free[_coconut_typevar_B_4]:  #77 (line in Coconut source)
    """
    substFree :: Free a -> (a -> Free b) -> Free b
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(lowerFree)(func, x)  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substFree)  #77 (line in Coconut source)


toExpr = ((lambda _coconut_obj: _coconut_obj.toExpr) if TYPE_CHECKING else _coconut.operator.attrgetter("toExpr"))  #84 (line in Coconut source)


__all__ = [  #87 (line in Coconut source)
    "Free",  #88 (line in Coconut source)
    "liftFree",  #89 (line in Coconut source)
    "lowerFree",  #90 (line in Coconut source)
    "retractFree",  #91 (line in Coconut source)
    "substFree",  #92 (line in Coconut source)
    "toExpr"]  #93 (line in Coconut source)
