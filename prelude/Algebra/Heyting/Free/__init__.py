#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf69bf59b

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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
from prelude.Algebra.Lattice import bottom  #24 (line in Coconut source)
from prelude.Algebra.Lattice import join  #24 (line in Coconut source)
from prelude.Algebra.Lattice import meet  #24 (line in Coconut source)
from prelude.Algebra.Lattice import top  #24 (line in Coconut source)
from prelude.base.classes import Monadic  #25 (line in Coconut source)
from prelude.base.classes import asTypeOf  #25 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #28 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #48 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #28 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.typing.Tuple['Expr[_coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __match_args__ = ('toExpr',)  #28 (line in Coconut source)
        def __new__(cls, toExpr: 'Expr[_coconut_typevar_A_0]'):  #28 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #28 (line in Coconut source)
        @_coconut.property  #28 (line in Coconut source)
        def toExpr(self) -> 'Expr[_coconut_typevar_A_0]':  #28 (line in Coconut source)
            raise _coconut.NotImplementedError()  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    class _coconut_data_fields_Free(_coconut.NamedTuple("Free", [("toExpr", 'Expr[_coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
        __slots__ = ()  #28 (line in Coconut source)
class Free(_coconut_data_fields_Free[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #28 (line in Coconut source)
    """
    data Free a = Var a | Bottom | Top | Free a :/\\: Free a | Free a :\\/: Free a | Free a :=>: Free a
    -- a formula, whose Expr is how it's written
    """  #32 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('toExpr',)  #28 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        toExpr: Expr[_coconut_typevar_A_0]  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (toExpr,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #28 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #28 (line in Coconut source)
        __iter_getitem__ = None  #28 (line in Coconut source)
    __hash__ = None  # type: ignore  #33 (line in Coconut source)

    @staticmethod  #35 (line in Coconut source)
    def __pure__(x: T.Any) -> Free[T.Any]:  #36 (line in Coconut source)
        return Free(Var(x))  #36 (line in Coconut source)


    def __fmap__(  #38 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Free[_coconut_typevar_B_0]:  #39 (line in Coconut source)
        return Free(  #38 (line in Coconut source)
            self.toExpr.__bind__(_coconut_base_compose(func, (Var, 0, False))))  #39 (line in Coconut source)


    @_coconut_tco  #42 (line in Coconut source)
    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Free[_coconut_typevar_B_1]]) -> Free[_coconut_typevar_B_1]:  #42 (line in Coconut source)
        return _coconut_tail_call_of(substFree)(self, func)  #42 (line in Coconut source)


    def __and__(self, other: Free[_coconut_typevar_B_2]) -> Free[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_2]]:  #44 (line in Coconut source)
        return Free(  #44 (line in Coconut source)
            _and(self.toExpr, other.toExpr))  #45 (line in Coconut source)


    def __or__(self, other: Free[_coconut_typevar_B_3]) -> Free[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #48 (line in Coconut source)
        return Free(  #48 (line in Coconut source)
            _or(self.toExpr, other.toExpr))  #49 (line in Coconut source)


    def __implies__(self, other: Free[_coconut_typevar_B_4]) -> Free[_coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_4]]:  #52 (line in Coconut source)
        return Free(  #52 (line in Coconut source)
            _implies(self.toExpr, other.toExpr))  #53 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __bottom__() -> Free[T.Any]:  #57 (line in Coconut source)
        return Free(Bottom())  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __top__() -> Free[T.Any]:  #60 (line in Coconut source)
        return Free(Top())  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __leq__(self, other: Free[T.Any]) -> bool:  #62 (line in Coconut source)
        return _coconut_tail_call_of(isProvable)(implies(self, other))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __eq__(self, other: object) -> bool:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            return (_coconut.isinstance)(other, Free) and isProvable(  #64 (line in Coconut source)
                iff(self, other))  #65 (line in Coconut source)
        else:  #64 (line in Coconut source)
            _coconut_tail_operand_0 = (_coconut.isinstance)(other, Free)  #64 (line in Coconut source)
            if not _coconut_tail_operand_0:  #64 (line in Coconut source)
                return _coconut_tail_operand_0  #64 (line in Coconut source)
            return _coconut_tail_call_of(isProvable)(  #64 (line in Coconut source)
                iff(self, other))  #65 (line in Coconut source)



    def __ne__(self, other: object) -> bool:  #68 (line in Coconut source)
        return not self == other  #68 (line in Coconut source)


    # (which leave out what doesn't change anything)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('toExpr',))  #68 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    def _and(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #74 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #76 (line in Coconut source)
            return y  #76 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_1):  #77 (line in Coconut source)
            return x  #77 (line in Coconut source)
        return Bottom() if Bottom() in (x, y) else And(x, y)  #78 (line in Coconut source)


else:  #74 (line in Coconut source)
    @_coconut_tco  #74 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #74 (line in Coconut source)
    def _and(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #74 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #74 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #74 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #74 (line in Coconut source)
        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Top if TYPE_CHECKING or _coconut_type(Top) is _coconut_type else _coconut_checkable(Top)):  #76 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Top, 'Top', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_1  #76 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_0 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #76 (line in Coconut source)
                        _coconut_match_check_0 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Top, 'Top', 0, ())  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                y = _coconut_match_set_name_y  #76 (line in Coconut source)

                return y  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Top if TYPE_CHECKING or _coconut_type(Top) is _coconut_type else _coconut_checkable(Top)):  #77 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Top, 'Top', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_0 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #77 (line in Coconut source)
                        _coconut_match_check_0 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Top, 'Top', 0, ())  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)

                return x  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_5  #78 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_6  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                y = _coconut_match_set_name_y  #78 (line in Coconut source)

                if Bottom() in (x, y):  #78 (line in Coconut source)
                    return _coconut_tail_call_of(Bottom)()  #78 (line in Coconut source)
                return _coconut_tail_call_of(And)(x, y)  #78 (line in Coconut source)



        if not _coconut_match_check_0:  #74 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _and', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #74 (line in Coconut source)




if TYPE_CHECKING:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    def _or(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #81 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #83 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #83 (line in Coconut source)
            return y  #83 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #84 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_3):  #84 (line in Coconut source)
            return x  #84 (line in Coconut source)
        return Top() if Top() in (x, y) else Or(x, y)  #85 (line in Coconut source)


else:  #81 (line in Coconut source)
    @_coconut_tco  #81 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #81 (line in Coconut source)
    def _or(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #81 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #81 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #81 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #81 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #81 (line in Coconut source)
        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Bottom if TYPE_CHECKING or _coconut_type(Bottom) is _coconut_type else _coconut_checkable(Bottom)):  #83 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_8  #83 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Bottom, 'Bottom', 0, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                y = _coconut_match_set_name_y  #83 (line in Coconut source)

                return y  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("x" not in _coconut_match_kwargs):  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #84 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #84 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Bottom if TYPE_CHECKING or _coconut_type(Bottom) is _coconut_type else _coconut_checkable(Bottom)):  #84 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #84 (line in Coconut source)
                        if not _coconut_match_kwargs:  #84 (line in Coconut source)
                            _coconut_match_check_1 = True  #84 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #84 (line in Coconut source)
                        _coconut_match_check_1 = None  #84 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, Bottom, 'Bottom', 0, ())  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)

                return x  #84 (line in Coconut source)

        if not _coconut_match_check_1:  #85 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #85 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #85 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_13  #85 (line in Coconut source)
                if not _coconut_match_kwargs:  #85 (line in Coconut source)
                    _coconut_match_check_1 = True  #85 (line in Coconut source)
            if _coconut_match_check_1:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
                y = _coconut_match_set_name_y  #85 (line in Coconut source)

                if Top() in (x, y):  #85 (line in Coconut source)
                    return _coconut_tail_call_of(Top)()  #85 (line in Coconut source)
                return _coconut_tail_call_of(Or)(x, y)  #85 (line in Coconut source)



        if not _coconut_match_check_1:  #81 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #81 (line in Coconut source)




if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def _implies(x: Expr[T.Any], y: Expr[T.Any]) -> Expr[T.Any]:  #88 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #90 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #90 (line in Coconut source)
            return Top()  #90 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #91 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #91 (line in Coconut source)
            return y  #91 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #92 (line in Coconut source)
        if _coconut.is_instance(y, _coconut_case_instance_6):  #92 (line in Coconut source)
            return Top()  #92 (line in Coconut source)
        return Implies(x, y)  #93 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 x, y', {"x": 'Expr[T.Any]', "y": 'Expr[T.Any]', "return": 'Expr[T.Any]'})  #88 (line in Coconut source)
    def _implies(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_2:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2:  #90 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #90 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Bottom if TYPE_CHECKING or _coconut_type(Bottom) is _coconut_type else _coconut_checkable(Bottom)):  #90 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #90 (line in Coconut source)
                        if not _coconut_match_kwargs:  #90 (line in Coconut source)
                            _coconut_match_check_2 = True  #90 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #90 (line in Coconut source)
                        _coconut_match_check_2 = None  #90 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, Bottom, 'Bottom', 0, ())  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)

                return _coconut_tail_call_of(Top)()  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #91 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #91 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Top if TYPE_CHECKING or _coconut_type(Top) is _coconut_type else _coconut_checkable(Top)):  #91 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_16, Top, 'Top', 0)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_17  #91 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #91 (line in Coconut source)
                        if not _coconut_match_kwargs:  #91 (line in Coconut source)
                            _coconut_match_check_2 = True  #91 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #91 (line in Coconut source)
                        _coconut_match_check_2 = None  #91 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, Top, 'Top', 0, ())  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                y = _coconut_match_set_name_y  #91 (line in Coconut source)

                return y  #91 (line in Coconut source)

        if not _coconut_match_check_2:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #92 (line in Coconut source)
            if _coconut_match_args_len == 2:  #92 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #92 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Top if TYPE_CHECKING or _coconut_type(Top) is _coconut_type else _coconut_checkable(Top)):  #92 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Top, 'Top', 0)  # type: _coconut_matched_fields  #92 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #92 (line in Coconut source)
                        if not _coconut_match_kwargs:  #92 (line in Coconut source)
                            _coconut_match_check_2 = True  #92 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #92 (line in Coconut source)
                        _coconut_match_check_2 = None  #92 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, Top, 'Top', 0, ())  #92 (line in Coconut source)
            if _coconut_match_check_2:  #92 (line in Coconut source)

                return _coconut_tail_call_of(Top)()  #92 (line in Coconut source)

        if not _coconut_match_check_2:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21  #93 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_22  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_2 = True  #93 (line in Coconut source)
            if _coconut_match_check_2:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                y = _coconut_match_set_name_y  #93 (line in Coconut source)

                return _coconut_tail_call_of(Implies)(x, y)  #93 (line in Coconut source)



        if not _coconut_match_check_2:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _implies', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #88 (line in Coconut source)




@_coconut_tco  #96 (line in Coconut source)
def isProvable(x: Free[T.Any]) -> bool:  #96 (line in Coconut source)
    """Whether a formula is the top: true, whatever its variables are."""  #97 (line in Coconut source)
    return _coconut_tail_call_of(proofSearch)(x.toExpr)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProvable)  #96 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #101 (line in Coconut source)

def liftFree(x: _coconut_typevar_A_1) -> Free[_coconut_typevar_A_1]:  #101 (line in Coconut source)
    """
    liftFree :: a -> Free a
    -- a variable
    """  #105 (line in Coconut source)
    return Free(Var(x))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftFree)  #101 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _lower(func: _coconut.typing.Callable[[T.Any], T.Any], x: Expr[T.Any]) -> T.Any:  #109 (line in Coconut source)
        """What a formula is in another Heyting algebra."""  #109 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Var, 1)[0] or Var) or _coconut.isinstance(x, _coconut.unhandled_data_type(Bottom, 0)[0] or Bottom) or _coconut.isinstance(x, _coconut.unhandled_data_type(Top, 0)[0] or Top) or _coconut.isinstance(x, _coconut.unhandled_data_type(And, 2)[0] or And) or _coconut.isinstance(x, _coconut.unhandled_data_type(Or, 2)[0] or Or) or _coconut.isinstance(x, _coconut.unhandled_data_type(Implies, 2)[0] or Implies):  #109 (line in Coconut source)
                pass  #109 (line in Coconut source)
            else:  #109 (line in Coconut source)
                _coconut.match_must_be_total(x)  #109 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Var, 'Var', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Top, 'Top', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, And, 'And', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Or, 'Or', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Implies, 'Implies', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        if _coconut.isinstance(x, Var):  #112 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Var)(x))[0]  #112 (line in Coconut source)
            return func(_coconut_case_x_0)  #112 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Bottom, _coconut.typing.cast(Bottom, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #113 (line in Coconut source)
            return bottom  #113 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(Top, _coconut.typing.cast(Top, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_8):  #114 (line in Coconut source)
            return top  #114 (line in Coconut source)
        if _coconut.isinstance(x, And):  #115 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(And)(x))[0]  #115 (line in Coconut source)
            _coconut_case_y_0 = _coconut.data_fields_tuple(_coconut.fields_of(And)(x))[1]  #115 (line in Coconut source)
            return meet(_lower(func, _coconut_case_x_1), _lower(func, _coconut_case_y_0))  #115 (line in Coconut source)
        if _coconut.isinstance(x, Or):  #116 (line in Coconut source)
            _coconut_case_x_2 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(x))[0]  #116 (line in Coconut source)
            _coconut_case_y_1 = _coconut.data_fields_tuple(_coconut.fields_of(Or)(x))[1]  #116 (line in Coconut source)
            return join(_lower(func, _coconut_case_x_2), _lower(func, _coconut_case_y_1))  #116 (line in Coconut source)
        if _coconut.isinstance(x, Implies):  #117 (line in Coconut source)
            _coconut_case_x_3 = _coconut.data_fields_tuple(_coconut.fields_of(Implies)(x))[0]  #117 (line in Coconut source)
            _coconut_case_y_2 = _coconut.data_fields_tuple(_coconut.fields_of(Implies)(x))[1]  #117 (line in Coconut source)
            return implies(_lower(func, _coconut_case_x_3), _lower(func, _coconut_case_y_2))  #117 (line in Coconut source)


        raise _coconut.NotImplementedError  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "x": 'Expr[T.Any]', "return": 'T.Any'})  #109 (line in Coconut source)
    def _lower(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """What a formula is in another Heyting algebra."""  #109 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #109 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
        if not _coconut_match_check_3:  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #112 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #112 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Var if TYPE_CHECKING or _coconut_type(Var) is _coconut_type else _coconut_checkable(Var)):  #112 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Var, 'Var', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_3 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #112 (line in Coconut source)
                        _coconut_match_check_3 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_23, Var, 'Var', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_3:  #112 (line in Coconut source)
                func = _coconut_match_set_name_func  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(func)(x)  #112 (line in Coconut source)

        if not _coconut_match_check_3:  #113 (line in Coconut source)
            if _coconut_match_args_len == 2:  #113 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Bottom if TYPE_CHECKING or _coconut_type(Bottom) is _coconut_type else _coconut_checkable(Bottom)):  #113 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, Bottom, 'Bottom', 0)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_3 = True  #113 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #113 (line in Coconut source)
                        _coconut_match_check_3 = None  #113 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_25, Bottom, 'Bottom', 0, ())  #113 (line in Coconut source)
            if _coconut_match_check_3:  #113 (line in Coconut source)

                return bottom  #113 (line in Coconut source)

        if not _coconut_match_check_3:  #114 (line in Coconut source)
            if _coconut_match_args_len == 2:  #114 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Top if TYPE_CHECKING or _coconut_type(Top) is _coconut_type else _coconut_checkable(Top)):  #114 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Top, 'Top', 0)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_3 = True  #114 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #114 (line in Coconut source)
                        _coconut_match_check_3 = None  #114 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_27, Top, 'Top', 0, ())  #114 (line in Coconut source)
            if _coconut_match_check_3:  #114 (line in Coconut source)

                return top  #114 (line in Coconut source)

        if not _coconut_match_check_3:  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #115 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, And if TYPE_CHECKING or _coconut_type(And) is _coconut_type else _coconut_checkable(And)):  #115 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, And, 'And', 2)  # type: _coconut_matched_fields  #115 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #115 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_30[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_30[1]  #115 (line in Coconut source)
                        if not _coconut_match_kwargs:  #115 (line in Coconut source)
                            _coconut_match_check_3 = True  #115 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #115 (line in Coconut source)
                        _coconut_match_check_3 = None  #115 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_29, And, 'And', 2, ())  #115 (line in Coconut source)
            if _coconut_match_check_3:  #115 (line in Coconut source)
                func = _coconut_match_set_name_func  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)
                y = _coconut_match_set_name_y  #115 (line in Coconut source)

                return _coconut_tail_call_of(meet)(_lower(func, x), _lower(func, y))  #115 (line in Coconut source)

        if not _coconut_match_check_3:  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #116 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, Or if TYPE_CHECKING or _coconut_type(Or) is _coconut_type else _coconut_checkable(Or)):  #116 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Or, 'Or', 2)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_32[1]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_3 = True  #116 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #116 (line in Coconut source)
                        _coconut_match_check_3 = None  #116 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_31, Or, 'Or', 2, ())  #116 (line in Coconut source)
            if _coconut_match_check_3:  #116 (line in Coconut source)
                func = _coconut_match_set_name_func  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)
                y = _coconut_match_set_name_y  #116 (line in Coconut source)

                return _coconut_tail_call_of(join)(_lower(func, x), _lower(func, y))  #116 (line in Coconut source)

        if not _coconut_match_check_3:  #117 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #117 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #117 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Implies if TYPE_CHECKING or _coconut_type(Implies) is _coconut_type else _coconut_checkable(Implies)):  #117 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Implies, 'Implies', 2)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #117 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_34[1]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_3 = True  #117 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #117 (line in Coconut source)
                        _coconut_match_check_3 = None  #117 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_33, Implies, 'Implies', 2, ())  #117 (line in Coconut source)
            if _coconut_match_check_3:  #117 (line in Coconut source)
                func = _coconut_match_set_name_func  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)
                y = _coconut_match_set_name_y  #117 (line in Coconut source)

                return _coconut_tail_call_of(implies)(_lower(func, x), _lower(func, y))  #117 (line in Coconut source)



        if not _coconut_match_check_3:  #109 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lower', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #109 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def lowerFree(func: _coconut.typing.Callable[[_coconut_typevar_A_2], T.Any], x: Free[_coconut_typevar_A_2]) -> T.Any:  #120 (line in Coconut source)
    """
    lowerFree :: Heyting b => (a -> b) -> Free a -> b
    -- given what its variables are
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_lower)(func, x.toExpr)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lowerFree)  #120 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def retractFree(x: Free[T.Any]) -> T.Any:  #128 (line in Coconut source)
    """
    retractFree :: Heyting a => Free a -> a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(lowerFree)(ident, x)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(retractFree)  #128 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #138 (line in Coconut source)
def substFree(x: Free[_coconut_typevar_A_3], func: _coconut.typing.Callable[[_coconut_typevar_A_3], Free[_coconut_typevar_B_5]]) -> Free[_coconut_typevar_B_5]:  #135 (line in Coconut source)
    """
    substFree :: Free a -> (a -> Free b) -> Free b
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(lowerFree(func, x), x)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(substFree)  #135 (line in Coconut source)


toExpr = ((lambda _coconut_obj: _coconut_obj.toExpr) if TYPE_CHECKING else _coconut.operator.attrgetter("toExpr"))  #142 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "Free",  #146 (line in Coconut source)
    "isProvable",  #147 (line in Coconut source)
    "liftFree",  #148 (line in Coconut source)
    "lowerFree",  #149 (line in Coconut source)
    "retractFree",  #150 (line in Coconut source)
    "substFree",  #151 (line in Coconut source)
    "toExpr"]  #152 (line in Coconut source)
