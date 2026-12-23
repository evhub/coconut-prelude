#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e88f7c9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Algebra/Heyting/Free/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Algebra.Heyting.Free: the free Heyting algebra, whose values are formulas,
which are equal if each can be proved from the other (in constructive logic).

    a, b = liftFree("a"), liftFree("b")
    a & (a | b) == a
    neg(a | b) == neg(a) & neg(b)
    neg(a & b) != neg(a) | neg(b)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

from prelude.Algebra.Heyting import iff  #13 (line in Coconut source)
from prelude.Algebra.Heyting import implies  #13 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import And  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Bottom  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Expr  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Implies  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Or  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Top  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import Var  #14 (line in Coconut source)
from prelude.Algebra.Heyting.Free.Expr import proofSearch  #14 (line in Coconut source)
from prelude.Algebra.Lattice import bottom  #15 (line in Coconut source)
from prelude.Algebra.Lattice import join  #15 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #15 (line in Coconut source)
from prelude.Algebra.Lattice import top  #15 (line in Coconut source)
from prelude.base.classes import Monadic  #16 (line in Coconut source)
from prelude.base.classes import asTypeOf  #16 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #29 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.Tuple['Expr[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __match_args__ = ('toExpr',)  #19 (line in Coconut source)
        def __new__(cls, toExpr: 'Expr[_coconut_typevar_A_0]'):  #19 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #19 (line in Coconut source)
        @_coconut.property  #19 (line in Coconut source)
        def toExpr(self) -> 'Expr[_coconut_typevar_A_0]':  #19 (line in Coconut source)
            raise _coconut.NotImplementedError()  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.NamedTuple("Free", [("toExpr", 'Expr[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
        __slots__ = ()  #19 (line in Coconut source)
class Free(_coconut_data_fields_Free[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #19 (line in Coconut source)
    """
    data Free a = Var a | Bottom | Top | Free a :/\\: Free a | Free a :\\/: Free a | Free a :=>: Free a
    -- a formula, whose Expr is how it's written
    """  #23 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('toExpr',)  #19 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        toExpr: Expr[_coconut_typevar_A_0]  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toExpr,) = _coconut.data_field_getters(1)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    __hash__ = None  # type: ignore  #24 (line in Coconut source)

    @staticmethod  #26 (line in Coconut source)
    def __pure__(x: T.Any) -> Free[T.Any]:  #27 (line in Coconut source)
        return Free(Var(x))  #27 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Free[_coconut_typevar_B_0]:  #29 (line in Coconut source)
        return Free(self.toExpr.__bind__(_coconut_base_compose(func, (Var, 0, False))))  #29 (line in Coconut source)


    @_coconut_tco  #31 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Free[_coconut_typevar_B_1]]) -> Free[_coconut_typevar_B_1]:  #31 (line in Coconut source)
        return _coconut_tail_call_of(substFree)(self, func)  #31 (line in Coconut source)


    def __and__(self, other: Free[_coconut_typevar_B_2]) -> Free[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #33 (line in Coconut source)
        return Free(_and(self.toExpr, other.toExpr))  #33 (line in Coconut source)


    def __or__(self, other: Free[_coconut_typevar_B_3]) -> Free[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #35 (line in Coconut source)
        return Free(_or(self.toExpr, other.toExpr))  #35 (line in Coconut source)


    def __implies__(self, other: Free[_coconut_typevar_A_0]) -> Free[_coconut_typevar_A_0]:  #37 (line in Coconut source)
        return Free(_implies(self.toExpr, other.toExpr))  #37 (line in Coconut source)


    @staticmethod  #39 (line in Coconut source)
    def __bottom__() -> Free[T.Any]:  #40 (line in Coconut source)
        return Free(Bottom())  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __top__() -> Free[T.Any]:  #43 (line in Coconut source)
        return Free(Top())  #43 (line in Coconut source)


    @_coconut_tco  #45 (line in Coconut source)
    def __leq__(self, other: Free[_coconut_typevar_A_0]) -> bool:  #45 (line in Coconut source)
        return _coconut_tail_call_of(isProvable)(implies(self, other))  #45 (line in Coconut source)


    @_coconut_tco  #47 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #47 (line in Coconut source)
        if TYPE_CHECKING:  #47 (line in Coconut source)
            return (isinstance)(other, Free) and isProvable(iff(self, other))  #47 (line in Coconut source)
        else:  #47 (line in Coconut source)
            _coconut_tail_operand_0 = (isinstance)(other, Free)  #47 (line in Coconut source)
            if not _coconut_tail_operand_0:  #47 (line in Coconut source)
                return _coconut_tail_operand_0  #47 (line in Coconut source)
            return _coconut_tail_call_of(isProvable)(iff(self, other))  #47 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #49 (line in Coconut source)
        return not self == other  #49 (line in Coconut source)


# (which leave out what doesn't change anything)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toExpr',))  #49 (line in Coconut source)

if TYPE_CHECKING:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    def _and(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #55 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #57 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #57 (line in Coconut source)
            return y  #57 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #58 (line in Coconut source)
            return x  #58 (line in Coconut source)
        return Bottom() if Bottom() in (x, y) else And(x, y)  #59 (line in Coconut source)


else:  #55 (line in Coconut source)
    @_coconut_tco  #55 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #56 (line in Coconut source)
    def _and(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #55 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #55 (line in Coconut source)
        if not _coconut_match_check_0:  #57 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #57 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #57 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Top):  #57 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Top, 'Top', 0)  # type: _coconut_matched_fields  #57 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1  #57 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #57 (line in Coconut source)
                        if not _coconut_match_kwargs:  #57 (line in Coconut source)
                            _coconut_match_check_0 = True  #57 (line in Coconut source)
            if _coconut_match_check_0:  #57 (line in Coconut source)
                y = _coconut_match_set_name_y  #57 (line in Coconut source)

                return y  #57 (line in Coconut source)

        if not _coconut_match_check_0:  #58 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #58 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #58 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #58 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Top):  #58 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Top, 'Top', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #58 (line in Coconut source)
                        if not _coconut_match_kwargs:  #58 (line in Coconut source)
                            _coconut_match_check_0 = True  #58 (line in Coconut source)
            if _coconut_match_check_0:  #58 (line in Coconut source)
                x = _coconut_match_set_name_x  #58 (line in Coconut source)

                return x  #58 (line in Coconut source)

        if not _coconut_match_check_0:  #59 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #59 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #59 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #59 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #59 (line in Coconut source)
                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                    _coconut_match_check_0 = True  #59 (line in Coconut source)
            if _coconut_match_check_0:  #59 (line in Coconut source)
                x = _coconut_match_set_name_x  #59 (line in Coconut source)
                y = _coconut_match_set_name_y  #59 (line in Coconut source)

                if Bottom() in (x, y):  #59 (line in Coconut source)
                    return _coconut_tail_call_of(Bottom)()  #59 (line in Coconut source)
                return _coconut_tail_call_of(And)(x, y)  #59 (line in Coconut source)



        if _coconut_match_check_0 is False:  #55 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _and:', _coconut_match_args, _coconut_match_kwargs)  #55 (line in Coconut source)




if TYPE_CHECKING:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def _or(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #62 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #64 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #64 (line in Coconut source)
            return y  #64 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #65 (line in Coconut source)
            return x  #65 (line in Coconut source)
        return Top() if Top() in (x, y) else Or(x, y)  #66 (line in Coconut source)


else:  #62 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #63 (line in Coconut source)
    def _or(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #62 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #62 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #62 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #62 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #62 (line in Coconut source)
        if not _coconut_match_check_1:  #64 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #64 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #64 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #64 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Bottom):  #64 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #64 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #64 (line in Coconut source)
                        if not _coconut_match_kwargs:  #64 (line in Coconut source)
                            _coconut_match_check_1 = True  #64 (line in Coconut source)
            if _coconut_match_check_1:  #64 (line in Coconut source)
                y = _coconut_match_set_name_y  #64 (line in Coconut source)

                return y  #64 (line in Coconut source)

        if not _coconut_match_check_1:  #65 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #65 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #65 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #65 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #65 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bottom):  #65 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #65 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_1 = True  #65 (line in Coconut source)
            if _coconut_match_check_1:  #65 (line in Coconut source)
                x = _coconut_match_set_name_x  #65 (line in Coconut source)

                return x  #65 (line in Coconut source)

        if not _coconut_match_check_1:  #66 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #66 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #66 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #66 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #66 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13  #66 (line in Coconut source)
                if not _coconut_match_kwargs:  #66 (line in Coconut source)
                    _coconut_match_check_1 = True  #66 (line in Coconut source)
            if _coconut_match_check_1:  #66 (line in Coconut source)
                x = _coconut_match_set_name_x  #66 (line in Coconut source)
                y = _coconut_match_set_name_y  #66 (line in Coconut source)

                if Top() in (x, y):  #66 (line in Coconut source)
                    return _coconut_tail_call_of(Top)()  #66 (line in Coconut source)
                return _coconut_tail_call_of(Or)(x, y)  #66 (line in Coconut source)



        if _coconut_match_check_1 is False:  #62 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or:', _coconut_match_args, _coconut_match_kwargs)  #62 (line in Coconut source)




if TYPE_CHECKING:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def _implies(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #69 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #71 (line in Coconut source)
            return Top()  #71 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #72 (line in Coconut source)
            return y  #72 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_6):  #73 (line in Coconut source)
            return Top()  #73 (line in Coconut source)
        return Implies(x, y)  #74 (line in Coconut source)


else:  #69 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #70 (line in Coconut source)
    def _implies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #69 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #69 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #69 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #69 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #69 (line in Coconut source)
        if not _coconut_match_check_2:  #71 (line in Coconut source)
            if _coconut_match_args_len == 2:  #71 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Bottom):  #71 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_2 = True  #71 (line in Coconut source)
            if _coconut_match_check_2:  #71 (line in Coconut source)

                return _coconut_tail_call_of(Top)()  #71 (line in Coconut source)

        if not _coconut_match_check_2:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Top):  #72 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Top, 'Top', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_17  #72 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_2 = True  #72 (line in Coconut source)
            if _coconut_match_check_2:  #72 (line in Coconut source)
                y = _coconut_match_set_name_y  #72 (line in Coconut source)

                return y  #72 (line in Coconut source)

        if not _coconut_match_check_2:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 2:  #73 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Top):  #73 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Top, 'Top', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_2 = True  #73 (line in Coconut source)
            if _coconut_match_check_2:  #73 (line in Coconut source)

                return _coconut_tail_call_of(Top)()  #73 (line in Coconut source)

        if not _coconut_match_check_2:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #74 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #74 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_22  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_2 = True  #74 (line in Coconut source)
            if _coconut_match_check_2:  #74 (line in Coconut source)
                x = _coconut_match_set_name_x  #74 (line in Coconut source)
                y = _coconut_match_set_name_y  #74 (line in Coconut source)

                return _coconut_tail_call_of(Implies)(x, y)  #74 (line in Coconut source)



        if _coconut_match_check_2 is False:  #69 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _implies:', _coconut_match_args, _coconut_match_kwargs)  #69 (line in Coconut source)




@_coconut_tco  #77 (line in Coconut source)
def isProvable(x: Free[T.Any]) -> bool:  #77 (line in Coconut source)
    """Whether a formula is the top: true, whatever its variables are."""  #78 (line in Coconut source)
    return _coconut_tail_call_of(proofSearch)(x.toExpr)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProvable)  #77 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #82 (line in Coconut source)

def liftFree(x: _coconut_typevar_A_1) -> Free[_coconut_typevar_A_1]:  #82 (line in Coconut source)
    """
    liftFree :: a -> Free a
    -- a variable
    """  #86 (line in Coconut source)
    return Free(Var(x))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftFree)  #82 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _lower(func: _coconut.typing.Callable[[T.Any], T.Any], x: Expr[T.Any]) -> T.Any:  #90 (line in Coconut source)
        """What a formula is in another Heyting algebra."""  #90 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, Var, 'Var', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #96 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Or, 'Or', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Implies, 'Implies', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #93 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(Var)(x)[0]  #93 (line in Coconut source)
            return func(_coconut_case_x_0)  #93 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #94 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #94 (line in Coconut source)
            return bottom  #94 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #95 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #95 (line in Coconut source)
            return top  #95 (line in Coconut source)
        if _coconut.isinstance(x, And):  #96 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(And)(x)[0]  #96 (line in Coconut source)
            _coconut_case_y_0 = _coconut.fields_of(And)(x)[1]  #96 (line in Coconut source)
            return meet(_lower(func, _coconut_case_x_1), _lower(func, _coconut_case_y_0))  #96 (line in Coconut source)
        if _coconut.isinstance(x, Or):  #97 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(Or)(x)[0]  #97 (line in Coconut source)
            _coconut_case_y_1 = _coconut.fields_of(Or)(x)[1]  #97 (line in Coconut source)
            return join(_lower(func, _coconut_case_x_2), _lower(func, _coconut_case_y_1))  #97 (line in Coconut source)
        if _coconut.isinstance(x, Implies):  #98 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(Implies)(x)[0]  #98 (line in Coconut source)
            _coconut_case_y_2 = _coconut.fields_of(Implies)(x)[1]  #98 (line in Coconut source)
            return implies(_lower(func, _coconut_case_x_3), _lower(func, _coconut_case_y_2))  #98 (line in Coconut source)


        raise _coconut.NotImplementedError  #90 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(func: _coconut.typing.Callable[[T.Any], T.Any], x: Expr[T.Any]) -> None:  #90 (line in Coconut source)
        if _coconut.isinstance(x, _coconut.unhandled_data_type(Var, 1)[0] or Var) or _coconut.isinstance(x, _coconut.unhandled_data_type(Bottom, 0)[0] or Bottom) or _coconut.isinstance(x, _coconut.unhandled_data_type(Top, 0)[0] or Top) or _coconut.isinstance(x, _coconut.unhandled_data_type(And, 2)[0] or And) or _coconut.isinstance(x, _coconut.unhandled_data_type(Or, 2)[0] or Or) or _coconut.isinstance(x, _coconut.unhandled_data_type(Implies, 2)[0] or Implies):  #90 (line in Coconut source)
            pass  #90 (line in Coconut source)
        else:  #90 (line in Coconut source)
            _coconut.match_must_be_total(x)  #90 (line in Coconut source)

else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'Expr[T.Any]', "return": 'T.Any'})  #91 (line in Coconut source)
    def _lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)
        """What a formula is in another Heyting algebra."""  #90 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_3:  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Var):  #93 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Var, 'Var', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_3 = True  #93 (line in Coconut source)
            if _coconut_match_check_3:  #93 (line in Coconut source)
                func = _coconut_match_set_name_func  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #93 (line in Coconut source)

        if not _coconut_match_check_3:  #94 (line in Coconut source)
            if _coconut_match_args_len == 2:  #94 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Bottom):  #94 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #94 (line in Coconut source)
                        if not _coconut_match_kwargs:  #94 (line in Coconut source)
                            _coconut_match_check_3 = True  #94 (line in Coconut source)
            if _coconut_match_check_3:  #94 (line in Coconut source)

                return bottom  #94 (line in Coconut source)

        if not _coconut_match_check_3:  #95 (line in Coconut source)
            if _coconut_match_args_len == 2:  #95 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Top):  #95 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Top, 'Top', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_3 = True  #95 (line in Coconut source)
            if _coconut_match_check_3:  #95 (line in Coconut source)

                return top  #95 (line in Coconut source)

        if not _coconut_match_check_3:  #96 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #96 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, And):  #96 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, And, 'And', 2)  # type: _coconut_matched_fields  #96 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #96 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #96 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[1]  #96 (line in Coconut source)
                        if not _coconut_match_kwargs:  #96 (line in Coconut source)
                            _coconut_match_check_3 = True  #96 (line in Coconut source)
            if _coconut_match_check_3:  #96 (line in Coconut source)
                func = _coconut_match_set_name_func  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                y = _coconut_match_set_name_y  #96 (line in Coconut source)

                return _coconut_tail_call_of(meet)(_lower(func, x), _lower(func, y))  #96 (line in Coconut source)

        if not _coconut_match_check_3:  #97 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #97 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #97 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #97 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Or):  #97 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Or, 'Or', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #97 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #97 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[1]  #97 (line in Coconut source)
                        if not _coconut_match_kwargs:  #97 (line in Coconut source)
                            _coconut_match_check_3 = True  #97 (line in Coconut source)
            if _coconut_match_check_3:  #97 (line in Coconut source)
                func = _coconut_match_set_name_func  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)
                y = _coconut_match_set_name_y  #97 (line in Coconut source)

                return _coconut_tail_call_of(join)(_lower(func, x), _lower(func, y))  #97 (line in Coconut source)

        if not _coconut_match_check_3:  #98 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #98 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #98 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Implies):  #98 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Implies, 'Implies', 2)  # type: _coconut_matched_fields  #98 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #98 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_34[1]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_3 = True  #98 (line in Coconut source)
            if _coconut_match_check_3:  #98 (line in Coconut source)
                func = _coconut_match_set_name_func  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)
                y = _coconut_match_set_name_y  #98 (line in Coconut source)

                return _coconut_tail_call_of(implies)(_lower(func, x), _lower(func, y))  #98 (line in Coconut source)



        if _coconut_match_check_3 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lower:', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #101 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def lowerFree(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: Free[_coconut_typevar_A_2]) -> T.Any:  #101 (line in Coconut source)
    """
    lowerFree :: Heyting b => (a -> b) -> Free a -> b
    -- given what its variables are
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(_lower)(func, x.toExpr)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerFree)  #101 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def retractFree(x: Free[T.Any]) -> T.Any:  #109 (line in Coconut source)
    """
    retractFree :: Heyting a => Free a -> a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(lowerFree)(ident, x)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractFree)  #109 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def substFree(x: Free[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Free[_coconut_typevar_B_4]]) -> Free[_coconut_typevar_B_4]:  #116 (line in Coconut source)
    """
    substFree :: Free a -> (a -> Free b) -> Free b
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(lowerFree(func, x), x)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substFree)  #116 (line in Coconut source)


toExpr = ((lambda _coconut_obj: _coconut_obj.toExpr) if TYPE_CHECKING else _coconut.operator.attrgetter("toExpr"))  #123 (line in Coconut source)


__all__ = [  #126 (line in Coconut source)
    "Free",  #127 (line in Coconut source)
    "isProvable",  #128 (line in Coconut source)
    "liftFree",  #129 (line in Coconut source)
    "lowerFree",  #130 (line in Coconut source)
    "retractFree",  #131 (line in Coconut source)
    "substFree",  #132 (line in Coconut source)
    "toExpr"]  #133 (line in Coconut source)
