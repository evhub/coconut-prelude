#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd2494bca

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/Bound/Scope.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Bound.Scope (the bound package): a term with some variables bound, such as the
body of a function. See prelude.Bound for how to make a language with it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import asTypeOf  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.foldable import foldMap  #9 (line in Coconut source)
from prelude.base.foldable import toList  #9 (line in Coconut source)
from prelude.base.foldable import traverse  #9 (line in Coconut source)
from prelude.base.foldable import traverse_  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Bound.Var import B  #11 (line in Coconut source)
from prelude.Bound.Var import F  #11 (line in Coconut source)
from prelude.Bound.Var import unvar  #11 (line in Coconut source)
from prelude.Bound.Var import Var  #11 (line in Coconut source)
from prelude.Data.Bifoldable import bitraverse_  #12 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #13 (line in Coconut source)
from prelude.Data.Bitraversable import bitraverse  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def _alone(x: T.Any, like: T.Any) -> T.Any:  #17 (line in Coconut source)
    """A term that's only this variable."""  #18 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(pure(x), like)  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alone)  #17 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #43 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #52 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Scope(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('unscope',)  #22 (line in Coconut source)
        def __new__(cls, unscope: 'T.Any') -> 'Scope[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def unscope(self) -> 'T.Any':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Scope(_coconut.typing.NamedTuple("Scope", [("unscope", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __slots__ = ()  #22 (line in Coconut source)
class Scope(_coconut_data_fields_Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    newtype Scope b f a = Scope { unscope :: f (Var b (f a)) }
    -- a term of f, whose bound variables are B(b), and whose free variables
    --  are F of terms: those come from outside, so they can be put in, or
    --  taken out, without going through them
    """  #28 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('unscope',)  #22 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        unscope: T.Any  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unscope,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #29 (line in Coconut source)
        return (isinstance)(other, Scope) and fromScope(self) == fromScope(other)  #29 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #31 (line in Coconut source)
        return not self == other  #31 (line in Coconut source)


    def __hash__(self) -> int:  #33 (line in Coconut source)
        return hash(fromScope(self))  #33 (line in Coconut source)


    def __lt__(self, other) -> bool:  #35 (line in Coconut source)
        return fromScope(self) < fromScope(other)  #35 (line in Coconut source)


    def __le__(self, other) -> bool:  #37 (line in Coconut source)
        return fromScope(self) <= fromScope(other)  #37 (line in Coconut source)


    def __gt__(self, other) -> bool:  #39 (line in Coconut source)
        return fromScope(self) > fromScope(other)  #39 (line in Coconut source)


    def __ge__(self, other) -> bool:  #41 (line in Coconut source)
        return fromScope(self) >= fromScope(other)  #41 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_0]:  #43 (line in Coconut source)
        return Scope(fmap((lambda v: fmap((_coconut_partial(fmap, func)), v)), self.unscope))  #44 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #46 (line in Coconut source)
        return [a for v in toList(self.unscope) for term in toList(v) for a in toList(term)]  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #49 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(traverse, _coconut_partial(traverse, func)), self.unscope))  #50 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_1]]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_1]:  #52 (line in Coconut source)
        return Scope((bind)(self.unscope, _coconut_lambda_partial(unvar,  #53 (line in Coconut source)
            lambda b: _alone(B(b), self.unscope),  #54 (line in Coconut source)
            lambda term: (bind)(term, (lambda a: ((asTypeOf)(func(a), self)).unscope)))))  #55 (line in Coconut source)


    def __boundBind__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, T.Any]:  #58 (line in Coconut source)
        return Scope(fmap((lambda v: fmap((_coconut_complex_partial(bind, {1: func}, 2, ())), v)), self.unscope))  #59 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Scope[_coconut_typevar_N_0, T.Any, _coconut_typevar_A_0]:  #61 (line in Coconut source)
        return _coconut_tail_call_of(hoistScope)(nat, self)  #61 (line in Coconut source)


    def __resolve__(self, x: T.Any) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, T.Any]:  #63 (line in Coconut source)
        return Scope(_alone(F(_alone(x, self.unscope)), self.unscope))  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __lift__(m: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #67 (line in Coconut source)
        return Scope(_alone(F(m), m))  #67 (line in Coconut source)


# Binding variables:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unscope',))  #67 (line in Coconut source)

def abstract(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #73 (line in Coconut source)
    """
    abstract :: Monad f => (a -> Maybe b) -> f a -> Scope b f a
    -- the variables that func gives a name to are bound, by that name
    """  #77 (line in Coconut source)

    if TYPE_CHECKING:  #79 (line in Coconut source)
        @_coconut_tco  #79 (line in Coconut source)
        def each(a: T.Any, name: Maybe[T.Any]) -> Var[T.Any, T.Any]:  #79 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
            if _coconut.isinstance(name, Just):  #81 (line in Coconut source)
                b = _coconut.fields_of(Just)(name)[0]  #81 (line in Coconut source)
                return B(b)  #81 (line in Coconut source)
            return F(_alone(a, term))  #82 (line in Coconut source)

    else:  #79 (line in Coconut source)
        @_coconut_tco  #79 (line in Coconut source)
        @_coconut_match_params('2 a, name', {"a": 'T.Any', "name": 'Maybe[T.Any]', "return": 'Var[T.Any, T.Any]'}, closure={"T": lambda: T, "Maybe": lambda: Maybe, "Var": lambda: Var})  #80 (line in Coconut source)
        def each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
            if not _coconut_match_check_0:  #81 (line in Coconut source)
                if _coconut_match_args_len == 2:  #81 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #81 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just):  #81 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_1[0]  #81 (line in Coconut source)
                            if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                _coconut_match_check_0 = True  #81 (line in Coconut source)
                if _coconut_match_check_0:  #81 (line in Coconut source)
                    b = _coconut_match_set_name_b  #81 (line in Coconut source)

                    return _coconut_tail_call_of(B)(b)  #81 (line in Coconut source)

            if not _coconut_match_check_0:  #82 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #82 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #82 (line in Coconut source)
                    if not _coconut_match_kwargs:  #82 (line in Coconut source)
                        _coconut_match_check_0 = True  #82 (line in Coconut source)
                if _coconut_match_check_0:  #82 (line in Coconut source)
                    a = _coconut_match_set_name_a  #82 (line in Coconut source)

                    return _coconut_tail_call_of(F)(_alone(a, term))  #82 (line in Coconut source)


            if _coconut_match_check_0 is False:  #79 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def each:', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




    return Scope(fmap((lambda a: each(a, func(a))), term))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstract)  #73 (line in Coconut source)


def abstract1(a: T.Any, term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #87 (line in Coconut source)
    """
    abstract1 :: (Monad f, Eq a) => a -> f a -> Scope () f a
    -- one variable is bound, by the name ()
    """  #91 (line in Coconut source)
    return Scope(fmap((lambda x: B(()) if x == a else F(_alone(x, term))), term))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstract1)  #87 (line in Coconut source)


def abstractEither(func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]], term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #95 (line in Coconut source)
    """
    abstractEither :: Monad f => (a -> Either b c) -> f a -> Scope b f c
    """  #98 (line in Coconut source)

    if TYPE_CHECKING:  #100 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        def each(a: Either[T.Any, T.Any]) -> Var[T.Any, T.Any]:  #100 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
            if _coconut.isinstance(a, Left):  #102 (line in Coconut source)
                b = _coconut.fields_of(Left)(a)[0]  #102 (line in Coconut source)
                return B(b)  #102 (line in Coconut source)
            if _coconut.isinstance(a, Right):  #103 (line in Coconut source)
                c = _coconut.fields_of(Right)(a)[0]  #103 (line in Coconut source)
                return F(_alone(c, term))  #103 (line in Coconut source)

            raise _coconut.NotImplementedError  #100 (line in Coconut source)
        def _coconut_case_def_exhaustiveness_check_0_0(a: Either[T.Any, T.Any]) -> None:  #100 (line in Coconut source)
            if _coconut.isinstance(a, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(a, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #100 (line in Coconut source)
                pass  #100 (line in Coconut source)
            else:  #100 (line in Coconut source)
                _coconut.match_must_be_total(a)  #100 (line in Coconut source)

    else:  #100 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 a', {"a": 'Either[T.Any, T.Any]', "return": 'Var[T.Any, T.Any]'}, closure={"Either": lambda: Either, "T": lambda: T, "Var": lambda: Var})  #101 (line in Coconut source)
        def each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if not _coconut_match_check_1:  #102 (line in Coconut source)
                if _coconut_match_args_len == 1:  #102 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #102 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Left):  #102 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #102 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_3[0]  #102 (line in Coconut source)
                            if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                _coconut_match_check_1 = True  #102 (line in Coconut source)
                if _coconut_match_check_1:  #102 (line in Coconut source)
                    b = _coconut_match_set_name_b  #102 (line in Coconut source)

                    return _coconut_tail_call_of(B)(b)  #102 (line in Coconut source)

            if not _coconut_match_check_1:  #103 (line in Coconut source)
                if _coconut_match_args_len == 1:  #103 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #103 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Right):  #103 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #103 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #103 (line in Coconut source)
                            if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                _coconut_match_check_1 = True  #103 (line in Coconut source)
                if _coconut_match_check_1:  #103 (line in Coconut source)
                    c = _coconut_match_set_name_c  #103 (line in Coconut source)

                    return _coconut_tail_call_of(F)(_alone(c, term))  #103 (line in Coconut source)


            if _coconut_match_check_1 is False:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def each:', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




    return Scope(fmap(_coconut_base_compose(func, (each, 0, False)), term))  #105 (line in Coconut source)


# Putting terms in for them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstractEither)  #95 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def instantiate(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #111 (line in Coconut source)
    """
    instantiate :: Monad f => (b -> f a) -> Scope b f a -> f a
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_partial(unvar, func, ident))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiate)  #111 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def instantiate1(term: T.Any, scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #118 (line in Coconut source)
    """
    instantiate1 :: Monad f => f a -> Scope n f a -> f a
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(instantiate)(lambda _: term, scope)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiate1)  #118 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def instantiateEither(func: _coconut.typing.Callable[[Either[T.Any, T.Any]], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    instantiateEither :: Monad f => (Either b a -> f c) -> Scope b f a -> f c
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(splat)(_coconut_base_compose(Right, (func, 0, False)), _coconut_base_compose(Left, (func, 0, False)), scope)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateEither)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def instantiateVars(names: _coconut.typing.Sequence[T.Any], scope: Scope[int, T.Any, T.Any]) -> T.Any:  #132 (line in Coconut source)
    """
    instantiateVars :: Monad t => [a] -> Scope Int t a -> t a
    """  #135 (line in Coconut source)
    return _coconut_tail_call_of(instantiate)(lambda i: _alone(names[i], scope.unscope), scope)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateVars)  #132 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def splat(on_free: _coconut.typing.Callable[[T.Any], T.Any], on_bound: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #139 (line in Coconut source)
    """
    splat :: Monad f => (a -> f c) -> (b -> f c) -> Scope b f a -> f c
    -- both kinds of variables at once
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_partial(unvar, on_bound, (_coconut_complex_partial(bind, {1: on_free}, 2, ()))))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splat)  #139 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def fromScope(scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #147 (line in Coconut source)
    """
    fromScope :: Monad f => Scope b f a -> f (Var b a)
    -- as a term with both kinds of variables, to go on inside of the scope
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_lambda_partial(unvar, lambda b: _alone(B(b), scope.unscope), _coconut_partial(fmap, F)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromScope)  #147 (line in Coconut source)


def toScope(term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #155 (line in Coconut source)
    """
    toScope :: Monad f => f (Var b a) -> Scope b f a
    """  #158 (line in Coconut source)
    return Scope(fmap((lambda v: fmap(_coconut_complex_partial(_alone, {1: term}, 2, ()), v)), term))  #159 (line in Coconut source)


# Functions of the variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toScope)  #155 (line in Coconut source)


def bindings(scope: Scope[T.Any, T.Any, T.Any]) -> _coconut.typing.Sequence[T.Any]:  #165 (line in Coconut source)
    """
    bindings :: Foldable f => Scope b f a -> [b]
    -- each use of a bound variable
    """  #169 (line in Coconut source)
    return [v.bound for v in toList(scope.unscope) if (isinstance)(v, B)]  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindings)  #165 (line in Coconut source)


def mapBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> Scope[T.Any, T.Any, T.Any]:  #173 (line in Coconut source)
    """
    mapBound :: Functor f => (b -> b') -> Scope b f a -> Scope b' f a
    """  #176 (line in Coconut source)
    return Scope(fmap(_coconut_partial(bimap, func, ident), scope.unscope))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapBound)  #173 (line in Coconut source)


def mapScope(  #180 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]  #181 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #182 (line in Coconut source)
    """
    mapScope :: Functor f => (b -> d) -> (a -> c) -> Scope b f a -> Scope d f c
    """  #185 (line in Coconut source)
    return Scope(fmap(_coconut_partial(bimap, on_bound, _coconut_partial(fmap, on_free)), scope.unscope))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapScope)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def liftMBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> Scope[T.Any, T.Any, T.Any]:  #189 (line in Coconut source)
    """
    liftMBound :: Monad m => (b -> b') -> Scope b m a -> Scope b' m a
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(mapBound)(func, scope)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMBound)  #189 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def liftMScope(  #196 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]  #197 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #198 (line in Coconut source)
    """
    liftMScope :: Monad m => (b -> d) -> (a -> c) -> Scope b m a -> Scope d m c
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(mapScope)(on_bound, on_free, scope)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMScope)  #196 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def foldMapBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #205 (line in Coconut source)
    """
    foldMapBound :: (Foldable f, Monoid r) => (b -> r) -> Scope b f a -> r
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, bindings(scope))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapBound)  #205 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def foldMapScope(on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #212 (line in Coconut source)
    """
    foldMapScope :: (Foldable f, Monoid r) => (b -> r) -> (a -> r) -> Scope b f a -> r
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(_coconut_partial(unvar, on_bound, _coconut_partial(foldMap, on_free)), scope.unscope)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapScope)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def traverseBound_(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #219 (line in Coconut source)
    """
    traverseBound_ :: (Applicative g, Foldable f) => (b -> g d) -> Scope b f a -> g ()
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, bindings(scope))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBound_)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def traverseScope_(on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #226 (line in Coconut source)
    """
    traverseScope_ :: (Applicative g, Foldable f) => (b -> g d) -> (a -> g c) -> Scope b f a -> g ()
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(_coconut_partial(bitraverse_, on_bound, _coconut_partial(traverse_, on_free)), scope.unscope)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseScope_)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def mapMBound_(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #233 (line in Coconut source)
    """
    mapMBound_ :: (Monad g, Foldable f) => (b -> g d) -> Scope b f a -> g ()
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(traverseBound_)(func, scope)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMBound_)  #233 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def mapMScope_(on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #240 (line in Coconut source)
    """
    mapMScope_ :: (Monad m, Foldable f) => (b -> m d) -> (a -> m c) -> Scope b f a -> m ()
    """  #243 (line in Coconut source)
    return _coconut_tail_call_of(traverseScope_)(on_bound, on_free, scope)  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMScope_)  #240 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def traverseBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #247 (line in Coconut source)
    """
    traverseBound :: (Applicative g, Traversable f) => (b -> g c) -> Scope b f a -> g (Scope c f a)
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(bitraverse, func, pure), scope.unscope))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBound)  #247 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def traverseScope(on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #254 (line in Coconut source)
    """
    traverseScope :: (Applicative g, Traversable f) => (b -> g d) -> (a -> g c) -> Scope b f a -> g (Scope d f c)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(bitraverse, on_bound, _coconut_partial(traverse, on_free)), scope.unscope))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseScope)  #254 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def mapMBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #261 (line in Coconut source)
    """
    mapMBound :: (Monad m, Traversable f) => (b -> m c) -> Scope b f a -> m (Scope c f a)
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(traverseBound)(func, scope)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMBound)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def mapMScope(on_bound: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #268 (line in Coconut source)
    """
    mapMScope :: (Monad m, Traversable f) => (b -> m d) -> (a -> m c) -> Scope b f a -> m (Scope d f c)
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(traverseScope)(on_bound, on_free, scope)  #272 (line in Coconut source)


# Functions of the terms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMScope)  #268 (line in Coconut source)


def hoistScope(nat: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> Scope[T.Any, T.Any, T.Any]:  #278 (line in Coconut source)
    """
    hoistScope :: Functor f => (forall x. f x -> g x) -> Scope b f a -> Scope b g a
    """  #281 (line in Coconut source)
    return Scope(nat(fmap(_coconut_partial(fmap, nat), scope.unscope)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistScope)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def transverseScope(nat: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #285 (line in Coconut source)
    """
    transverseScope :: (Applicative f, Monad f, Traversable g) => (forall r. g r -> f (h r)) -> Scope b g a -> f (Scope b h a)
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, (bind)(traverse(_coconut_partial(traverse, nat), scope.unscope), nat))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transverseScope)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def bitransverseScope(tau: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #292 (line in Coconut source)
    """
    bitransverseScope
        :: Applicative f
        => (forall a a'. (a -> f a') -> t a -> f (u a')) -> (c -> f c') -> Scope b t c -> f (Scope b u c')
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, tau(_coconut_partial(bitraverse, pure, _coconut_partial(tau, func)), scope.unscope))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitransverseScope)  #292 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def bitraverseScope(on_first: _coconut.typing.Callable[[T.Any], T.Any], on_free: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #301 (line in Coconut source)
    """
    bitraverseScope
        :: (Bitraversable t, Applicative f) => (k -> f k') -> (a -> f a') -> Scope b (t k) a -> f (Scope b (t k') a')
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(bitransverseScope)(_coconut_partial(bitraverse, on_first), on_free, scope)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverseScope)  #301 (line in Coconut source)


__all__ = [  #309 (line in Coconut source)
    "Scope",  #310 (line in Coconut source)
    "abstract",  #311 (line in Coconut source)
    "abstract1",  #312 (line in Coconut source)
    "abstractEither",  #313 (line in Coconut source)
    "instantiate",  #314 (line in Coconut source)
    "instantiate1",  #315 (line in Coconut source)
    "instantiateEither",  #316 (line in Coconut source)
    "instantiateVars",  #317 (line in Coconut source)
    "splat",  #318 (line in Coconut source)
    "fromScope",  #319 (line in Coconut source)
    "toScope",  #320 (line in Coconut source)
    "bindings",  #321 (line in Coconut source)
    "mapBound",  #322 (line in Coconut source)
    "mapScope",  #323 (line in Coconut source)
    "liftMBound",  #324 (line in Coconut source)
    "liftMScope",  #325 (line in Coconut source)
    "foldMapBound",  #326 (line in Coconut source)
    "foldMapScope",  #327 (line in Coconut source)
    "traverseBound_",  #328 (line in Coconut source)
    "traverseScope_",  #329 (line in Coconut source)
    "mapMBound_",  #330 (line in Coconut source)
    "mapMScope_",  #331 (line in Coconut source)
    "traverseBound",  #332 (line in Coconut source)
    "traverseScope",  #333 (line in Coconut source)
    "mapMBound",  #334 (line in Coconut source)
    "mapMScope",  #335 (line in Coconut source)
    "hoistScope",  #336 (line in Coconut source)
    "transverseScope",  #337 (line in Coconut source)
    "bitransverseScope",  #338 (line in Coconut source)
    "bitraverseScope"]  #339 (line in Coconut source)
