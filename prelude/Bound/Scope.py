#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x318711dc

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #22 (line in Coconut source)
    class _coconut_data_fields_Scope(_coconut.data_own.lt, _coconut.data_own.le, _coconut.data_own.gt, _coconut.data_own.ge, _coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
        __match_args__ = ('unscope',)  #22 (line in Coconut source)
        def __new__(cls, unscope: 'T.Any') -> 'Scope[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
        @_coconut.property  #22 (line in Coconut source)
        def unscope(self) -> 'T.Any':  #22 (line in Coconut source)
            raise _coconut.NotImplementedError()  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    class _coconut_data_fields_Scope(_coconut.NamedTuple("Scope", [("unscope", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #22 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unscope,) = _coconut.data_field_getters(1)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #22 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #22 (line in Coconut source)
        __iter_getitem__ = None  #22 (line in Coconut source)

    def __eq__(self, other: T.Any) -> bool:  #30 (line in Coconut source)
        return ((_coconut.isinstance)(other, Scope) and fromScope(self) == fromScope(other))  #31 (line in Coconut source)


    def __ne__(self, other: T.Any) -> bool:  #34 (line in Coconut source)
        return not self == other  #34 (line in Coconut source)


    def __hash__(self) -> int:  #36 (line in Coconut source)
        return hash(fromScope(self))  #36 (line in Coconut source)


    def __lt__(self, other) -> bool:  #38 (line in Coconut source)
        return fromScope(self) < fromScope(other)  #38 (line in Coconut source)


    def __le__(self, other) -> bool:  #40 (line in Coconut source)
        return fromScope(self) <= fromScope(other)  #40 (line in Coconut source)


    def __gt__(self, other) -> bool:  #42 (line in Coconut source)
        return fromScope(self) > fromScope(other)  #42 (line in Coconut source)


    def __ge__(self, other) -> bool:  #44 (line in Coconut source)
        return fromScope(self) >= fromScope(other)  #44 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_C_0]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_0]:  #46 (line in Coconut source)
        return Scope(fmap((lambda v: fmap((_coconut_partial(fmap, func)), v)), self.unscope))  #47 (line in Coconut source)


    def __toList__(self) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #49 (line in Coconut source)
        return [a for v in toList(self.unscope) for term in toList(v) for a in toList(term)]  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __traverse__(self, func: T.Any) -> T.Any:  #52 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(traverse, _coconut_partial(traverse, func)), self.unscope))  #53 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_1]]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, _coconut_typevar_C_1]:  #55 (line in Coconut source)
        return Scope((bind)(self.unscope, _coconut_lambda_partial(unvar,  #56 (line in Coconut source)
            lambda b: _alone(B(b), self.unscope),  #57 (line in Coconut source)
            lambda term: (bind)(term, (lambda a: ((asTypeOf)(func(a), self)).unscope)))))  #58 (line in Coconut source)


    def __boundBind__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, T.Any]:  #61 (line in Coconut source)
        return Scope(fmap((lambda v: fmap((_coconut_complex_partial(bind, {1: func}, 2, ())), v)), self.unscope))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __hoist__(  #64 (line in Coconut source)
        self,  #65 (line in Coconut source)
        nat: _coconut.typing.Callable[[T.Any], T.Any]  #66 (line in Coconut source)
        ) -> Scope[_coconut_typevar_N_0, T.Any, _coconut_typevar_A_0]:  #67 (line in Coconut source)
        return _coconut_tail_call_of(hoistScope)(nat, self)  #67 (line in Coconut source)


    def __resolve__(self, x: T.Any) -> Scope[_coconut_typevar_N_0, _coconut_typevar_M_0, T.Any]:  #69 (line in Coconut source)
        return Scope(_alone(F(_alone(x, self.unscope)), self.unscope))  #70 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    def __lift__(m: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #73 (line in Coconut source)
        return Scope(_alone(F(m), m))  #73 (line in Coconut source)


    # Binding variables:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unscope',))  #73 (line in Coconut source)

def abstract(func: _coconut.typing.Callable[[T.Any], Maybe[T.Any]], term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #79 (line in Coconut source)
    """
    abstract :: Monad f => (a -> Maybe b) -> f a -> Scope b f a
    -- the variables that func gives a name to are bound, by that name
    """  #83 (line in Coconut source)

    if TYPE_CHECKING:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        def each(a: T.Any, name: Maybe[T.Any]) -> Var[T.Any, T.Any]:  #85 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
            if _coconut.isinstance(name, Just):  #87 (line in Coconut source)
                b = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #87 (line in Coconut source)
                return B(b)  #87 (line in Coconut source)
            return F(_alone(a, term))  #88 (line in Coconut source)

    else:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        @_coconut_match_params('2 a, name', {"a": 'T.Any', "name": 'Maybe[T.Any]', "return": 'Var[T.Any, T.Any]'}, closure={"T": lambda: T, "Maybe": lambda: Maybe, "Var": lambda: Var})  #85 (line in Coconut source)
        def each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            if not _coconut_match_check_0:  #87 (line in Coconut source)
                if _coconut_match_args_len == 2:  #87 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #87 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #87 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #87 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_1[0]  #87 (line in Coconut source)
                            if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                _coconut_match_check_0 = True  #87 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #87 (line in Coconut source)
                            _coconut_match_check_0 = None  #87 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    b = _coconut_match_set_name_b  #87 (line in Coconut source)

                    return _coconut_tail_call_of(B)(b)  #87 (line in Coconut source)

            if not _coconut_match_check_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("a" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_args[0]  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    a = _coconut_match_set_name_a  #88 (line in Coconut source)

                    return _coconut_tail_call_of(F)(_alone(a, term))  #88 (line in Coconut source)


            if not _coconut_match_check_0:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def each', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #85 (line in Coconut source)




    return Scope(fmap((lambda a: each(a, func(a))), term))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstract)  #79 (line in Coconut source)


def abstract1(a: T.Any, term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #93 (line in Coconut source)
    """
    abstract1 :: (Monad f, Eq a) => a -> f a -> Scope () f a
    -- one variable is bound, by the name ()
    """  #97 (line in Coconut source)
    return Scope(fmap((lambda x: B(()) if x == a else F(_alone(x, term))), term))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstract1)  #93 (line in Coconut source)


def abstractEither(  #101 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]],  #102 (line in Coconut source)
    term: T.Any  #103 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #104 (line in Coconut source)
    """
    abstractEither :: Monad f => (a -> Either b c) -> f a -> Scope b f c
    """  #107 (line in Coconut source)

    if TYPE_CHECKING:  #109 (line in Coconut source)
        @_coconut_tco  #109 (line in Coconut source)
        def each(a: Either[T.Any, T.Any]) -> Var[T.Any, T.Any]:  #109 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #109 (line in Coconut source)
                if _coconut.isinstance(a, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(a, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #109 (line in Coconut source)
                    pass  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut.match_must_be_total(a)  #109 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
            if _coconut.isinstance(a, Left):  #111 (line in Coconut source)
                b = _coconut.data_fields_tuple(_coconut.fields_of(Left)(a))[0]  #111 (line in Coconut source)
                return B(b)  #111 (line in Coconut source)
            if _coconut.isinstance(a, Right):  #112 (line in Coconut source)
                c = _coconut.data_fields_tuple(_coconut.fields_of(Right)(a))[0]  #112 (line in Coconut source)
                return F(_alone(c, term))  #112 (line in Coconut source)

            raise _coconut.NotImplementedError  #109 (line in Coconut source)
    else:  #109 (line in Coconut source)
        @_coconut_tco  #109 (line in Coconut source)
        @_coconut_match_params('1 a', {"a": 'Either[T.Any, T.Any]', "return": 'Var[T.Any, T.Any]'}, closure={"Either": lambda: Either, "T": lambda: T, "Var": lambda: Var})  #109 (line in Coconut source)
        def each(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            if not _coconut_match_check_1:  #111 (line in Coconut source)
                if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #111 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #111 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #111 (line in Coconut source)
                            _coconut_match_set_name_b = _coconut_match_temp_3[0]  #111 (line in Coconut source)
                            if not _coconut_match_kwargs:  #111 (line in Coconut source)
                                _coconut_match_check_1 = True  #111 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #111 (line in Coconut source)
                            _coconut_match_check_1 = None  #111 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_2, Left, 'Left', 1, ())  #111 (line in Coconut source)
                if _coconut_match_check_1:  #111 (line in Coconut source)
                    b = _coconut_match_set_name_b  #111 (line in Coconut source)

                    return _coconut_tail_call_of(B)(b)  #111 (line in Coconut source)

            if not _coconut_match_check_1:  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #112 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Right, 'Right', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #112 (line in Coconut source)
                            _coconut_match_set_name_c = _coconut_match_temp_5[0]  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_1 = True  #112 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #112 (line in Coconut source)
                            _coconut_match_check_1 = None  #112 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_4, Right, 'Right', 1, ())  #112 (line in Coconut source)
                if _coconut_match_check_1:  #112 (line in Coconut source)
                    c = _coconut_match_set_name_c  #112 (line in Coconut source)

                    return _coconut_tail_call_of(F)(_alone(c, term))  #112 (line in Coconut source)


            if not _coconut_match_check_1:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def each', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #109 (line in Coconut source)




    return Scope(fmap(_coconut_base_compose(func, (each, 0, False)), term))  #114 (line in Coconut source)


# Putting terms in for them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abstractEither)  #101 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def instantiate(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #120 (line in Coconut source)
    """
    instantiate :: Monad f => (b -> f a) -> Scope b f a -> f a
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_partial(unvar, func, ident))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiate)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def instantiate1(term: T.Any, scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #127 (line in Coconut source)
    """
    instantiate1 :: Monad f => f a -> Scope n f a -> f a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(instantiate)(lambda _: term, scope)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiate1)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def instantiateEither(  #134 (line in Coconut source)
    func: _coconut.typing.Callable[[Either[T.Any, T.Any]], T.Any],  #135 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #136 (line in Coconut source)
    ) -> T.Any:  #137 (line in Coconut source)
    """
    instantiateEither :: Monad f => (Either b a -> f c) -> Scope b f a -> f c
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(splat)(_coconut_base_compose(Right, (func, 0, False)), _coconut_base_compose(Left, (func, 0, False)), scope)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateEither)  #134 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def instantiateVars(names: _coconut.typing.Sequence[T.Any], scope: Scope[int, T.Any, T.Any]) -> T.Any:  #144 (line in Coconut source)
    """
    instantiateVars :: Monad t => [a] -> Scope Int t a -> t a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(instantiate)(lambda i: _alone(names[i], scope.unscope), scope)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(instantiateVars)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def splat(  #151 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #152 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #153 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #154 (line in Coconut source)
    ) -> T.Any:  #155 (line in Coconut source)
    """
    splat :: Monad f => (a -> f c) -> (b -> f c) -> Scope b f a -> f c
    -- both kinds of variables at once
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_partial(unvar, on_bound, (_coconut_complex_partial(bind, {1: on_free}, 2, ()))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splat)  #151 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def fromScope(scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #163 (line in Coconut source)
    """
    fromScope :: Monad f => Scope b f a -> f (Var b a)
    -- as a term with both kinds of variables, to go on inside of the scope
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((bind))(scope.unscope, _coconut_lambda_partial(unvar, lambda b: _alone(B(b), scope.unscope), _coconut_partial(fmap, F)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromScope)  #163 (line in Coconut source)


def toScope(term: T.Any) -> Scope[T.Any, T.Any, T.Any]:  #171 (line in Coconut source)
    """
    toScope :: Monad f => f (Var b a) -> Scope b f a
    """  #174 (line in Coconut source)
    return Scope(fmap((lambda v: fmap(_coconut_complex_partial(_alone, {1: term}, 2, ()), v)), term))  #175 (line in Coconut source)


# Functions of the variables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toScope)  #171 (line in Coconut source)


def bindings(scope: Scope[T.Any, T.Any, T.Any]) -> _coconut.typing.Sequence[T.Any]:  #181 (line in Coconut source)
    """
    bindings :: Foldable f => Scope b f a -> [b]
    -- each use of a bound variable
    """  #185 (line in Coconut source)
    return [v.bound for v in toList(scope.unscope) if (isinstance)(v, B)]  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bindings)  #181 (line in Coconut source)


def mapBound(  #189 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #190 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #191 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #192 (line in Coconut source)
    """
    mapBound :: Functor f => (b -> b') -> Scope b f a -> Scope b' f a
    """  #195 (line in Coconut source)
    return Scope(fmap(_coconut_partial(bimap, func, ident), scope.unscope))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapBound)  #189 (line in Coconut source)


def mapScope(  #199 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #200 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #201 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #202 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #203 (line in Coconut source)
    """
    mapScope :: Functor f => (b -> d) -> (a -> c) -> Scope b f a -> Scope d f c
    """  #206 (line in Coconut source)
    return Scope(fmap(_coconut_partial(bimap, on_bound, _coconut_partial(fmap, on_free)), scope.unscope))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapScope)  #199 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def liftMBound(  #210 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #211 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #212 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #213 (line in Coconut source)
    """
    liftMBound :: Monad m => (b -> b') -> Scope b m a -> Scope b' m a
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(mapBound)(func, scope)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMBound)  #210 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def liftMScope(  #220 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #221 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #222 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #223 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #224 (line in Coconut source)
    """
    liftMScope :: Monad m => (b -> d) -> (a -> c) -> Scope b m a -> Scope d m c
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(mapScope)(on_bound, on_free, scope)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftMScope)  #220 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def foldMapBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #231 (line in Coconut source)
    """
    foldMapBound :: (Foldable f, Monoid r) => (b -> r) -> Scope b f a -> r
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(func, bindings(scope))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapBound)  #231 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def foldMapScope(  #238 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #239 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #240 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #241 (line in Coconut source)
    ) -> T.Any:  #242 (line in Coconut source)
    """
    foldMapScope :: (Foldable f, Monoid r) => (b -> r) -> (a -> r) -> Scope b f a -> r
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(_coconut_partial(unvar, on_bound, _coconut_partial(foldMap, on_free)), scope.unscope)  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapScope)  #238 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def traverseBound_(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #249 (line in Coconut source)
    """
    traverseBound_ :: (Applicative g, Foldable f) => (b -> g d) -> Scope b f a -> g ()
    """  #252 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, bindings(scope))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBound_)  #249 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def traverseScope_(  #256 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #257 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #258 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #259 (line in Coconut source)
    ) -> T.Any:  #260 (line in Coconut source)
    """
    traverseScope_ :: (Applicative g, Foldable f) => (b -> g d) -> (a -> g c) -> Scope b f a -> g ()
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(_coconut_partial(bitraverse_, on_bound, _coconut_partial(traverse_, on_free)), scope.unscope)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseScope_)  #256 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def mapMBound_(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #267 (line in Coconut source)
    """
    mapMBound_ :: (Monad g, Foldable f) => (b -> g d) -> Scope b f a -> g ()
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(traverseBound_)(func, scope)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMBound_)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def mapMScope_(  #274 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #275 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #276 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #277 (line in Coconut source)
    ) -> T.Any:  #278 (line in Coconut source)
    """
    mapMScope_ :: (Monad m, Foldable f) => (b -> m d) -> (a -> m c) -> Scope b f a -> m ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(traverseScope_)(on_bound, on_free, scope)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMScope_)  #274 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def traverseBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #285 (line in Coconut source)
    """
    traverseBound :: (Applicative g, Traversable f) => (b -> g c) -> Scope b f a -> g (Scope c f a)
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(bitraverse, func, pure), scope.unscope))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseBound)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def traverseScope(  #292 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #293 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #294 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #295 (line in Coconut source)
    ) -> T.Any:  #296 (line in Coconut source)
    """
    traverseScope :: (Applicative g, Traversable f) => (b -> g d) -> (a -> g c) -> Scope b f a -> g (Scope d f c)
    """  #299 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, traverse(_coconut_partial(bitraverse, on_bound, _coconut_partial(traverse, on_free)), scope.unscope))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseScope)  #292 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def mapMBound(func: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #303 (line in Coconut source)
    """
    mapMBound :: (Monad m, Traversable f) => (b -> m c) -> Scope b f a -> m (Scope c f a)
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(traverseBound)(func, scope)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMBound)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def mapMScope(  #310 (line in Coconut source)
    on_bound: _coconut.typing.Callable[[T.Any], T.Any],  #311 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #312 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #313 (line in Coconut source)
    ) -> T.Any:  #314 (line in Coconut source)
    """
    mapMScope :: (Monad m, Traversable f) => (b -> m d) -> (a -> m c) -> Scope b f a -> m (Scope d f c)
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(traverseScope)(on_bound, on_free, scope)  #318 (line in Coconut source)


# Functions of the terms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMScope)  #310 (line in Coconut source)


def hoistScope(  #324 (line in Coconut source)
    nat: _coconut.typing.Callable[[T.Any], T.Any],  #325 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #326 (line in Coconut source)
    ) -> Scope[T.Any, T.Any, T.Any]:  #327 (line in Coconut source)
    """
    hoistScope :: Functor f => (forall x. f x -> g x) -> Scope b f a -> Scope b g a
    """  #330 (line in Coconut source)
    return Scope(nat(fmap(_coconut_partial(fmap, nat), scope.unscope)))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistScope)  #324 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def transverseScope(nat: _coconut.typing.Callable[[T.Any], T.Any], scope: Scope[T.Any, T.Any, T.Any]) -> T.Any:  #334 (line in Coconut source)
    """
    transverseScope :: (Applicative f, Monad f, Traversable g) => (forall r. g r -> f (h r)) -> Scope b g a -> f (Scope b h a)
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, (bind)(traverse(_coconut_partial(traverse, nat), scope.unscope), nat))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(transverseScope)  #334 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def bitransverseScope(  #341 (line in Coconut source)
    tau: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #342 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #343 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #344 (line in Coconut source)
    ) -> T.Any:  #345 (line in Coconut source)
    """
    bitransverseScope
        :: Applicative f
        => (forall a a'. (a -> f a') -> t a -> f (u a')) -> (c -> f c') -> Scope b t c -> f (Scope b u c')
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(Scope, tau(_coconut_partial(bitraverse, pure, _coconut_partial(tau, func)), scope.unscope))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitransverseScope)  #341 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def bitraverseScope(  #354 (line in Coconut source)
    on_first: _coconut.typing.Callable[[T.Any], T.Any],  #355 (line in Coconut source)
    on_free: _coconut.typing.Callable[[T.Any], T.Any],  #356 (line in Coconut source)
    scope: Scope[T.Any, T.Any, T.Any]  #357 (line in Coconut source)
    ) -> T.Any:  #358 (line in Coconut source)
    """
    bitraverseScope
        :: (Bitraversable t, Applicative f) => (k -> f k') -> (a -> f a') -> Scope b (t k) a -> f (Scope b (t k') a')
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(bitransverseScope)(_coconut_partial(bitraverse, on_first), on_free, scope)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bitraverseScope)  #354 (line in Coconut source)


__all__ = [  #366 (line in Coconut source)
    "Scope",  #367 (line in Coconut source)
    "abstract",  #368 (line in Coconut source)
    "abstract1",  #369 (line in Coconut source)
    "abstractEither",  #370 (line in Coconut source)
    "instantiate",  #371 (line in Coconut source)
    "instantiate1",  #372 (line in Coconut source)
    "instantiateEither",  #373 (line in Coconut source)
    "instantiateVars",  #374 (line in Coconut source)
    "splat",  #375 (line in Coconut source)
    "fromScope",  #376 (line in Coconut source)
    "toScope",  #377 (line in Coconut source)
    "bindings",  #378 (line in Coconut source)
    "mapBound",  #379 (line in Coconut source)
    "mapScope",  #380 (line in Coconut source)
    "liftMBound",  #381 (line in Coconut source)
    "liftMScope",  #382 (line in Coconut source)
    "foldMapBound",  #383 (line in Coconut source)
    "foldMapScope",  #384 (line in Coconut source)
    "traverseBound_",  #385 (line in Coconut source)
    "traverseScope_",  #386 (line in Coconut source)
    "mapMBound_",  #387 (line in Coconut source)
    "mapMScope_",  #388 (line in Coconut source)
    "traverseBound",  #389 (line in Coconut source)
    "traverseScope",  #390 (line in Coconut source)
    "mapMBound",  #391 (line in Coconut source)
    "mapMScope",  #392 (line in Coconut source)
    "hoistScope",  #393 (line in Coconut source)
    "transverseScope",  #394 (line in Coconut source)
    "bitransverseScope",  #395 (line in Coconut source)
    "bitraverseScope"]  #396 (line in Coconut source)
