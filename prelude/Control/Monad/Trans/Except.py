#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd9bc1e69

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Except.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Except: the ExceptT monad transformer, which adds
exceptions (Left) to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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

from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import Monadic  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import liftIO  #9 (line in Coconut source)
from prelude.base.classes import asActionOf  #9 (line in Coconut source)
from prelude.base.classes import Pure  #9 (line in Coconut source)
from prelude.base.trampoline import Bind  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_listen  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_pass  #21 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #32 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #49 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_ExceptT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('action',)  #24 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ExceptT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def action(self) -> 'T.Any':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_ExceptT(_coconut.NamedTuple("ExceptT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class ExceptT(_coconut_data_fields_ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype ExceptT e m a = ExceptT (m (Either e a))
    -- ExceptT(m) wraps an inner monadic Either; binds are run by a loop,
    --  so long chains of binds run in constant stack space when the inner
    --  monad is pure or stack-safe itself
    """  #30 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('action',)  #24 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        action: T.Any  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #24 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #24 (line in Coconut source)
        __iter_getitem__ = None  #24 (line in Coconut source)

    @staticmethod  #31 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ExceptT[T.Any, T.Any, _coconut_typevar_B_0]:  #32 (line in Coconut source)
        return ExceptT(pure(Right(x)))  #32 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __fmap__(self,  #34 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #34 (line in Coconut source)
            lambda a: ExceptT(pure(Right(func(a)))))  #35 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #38 (line in Coconut source)
        return ExceptT(Bind(self, func))  #41 (line in Coconut source)


    @staticmethod  #43 (line in Coconut source)
    def __fail__(msg: str) -> ExceptT:  #44 (line in Coconut source)
        return ExceptT(pure(Left(msg)))  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __empty__() -> ExceptT:  #47 (line in Coconut source)
        return ExceptT(pure(Left(mempty)))  #47 (line in Coconut source)


    def __alt__(self, other: ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> ExceptT[_coconut_typevar_E_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #49 (line in Coconut source)
        return ExceptT(  #50 (line in Coconut source)
            (bind)(  #52 (line in Coconut source)
            runExceptT(self),  #51 (line in Coconut source)
            (lambda ea: pure(ea) if (isinstance)(ea, Right) else runExceptT(other))))  #52 (line in Coconut source)


    @staticmethod  #55 (line in Coconut source)
    def __lift__(m: T.Any) -> ExceptT:  #56 (line in Coconut source)
        return ExceptT(fmap(Right, m))  #56 (line in Coconut source)


    @staticmethod  #58 (line in Coconut source)
    @_coconut_tco  #59 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ExceptT:  #59 (line in Coconut source)
        return _coconut_tail_call_of(ExceptT.__lift__)(liftIO(io))  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    @_coconut_tco  #62 (line in Coconut source)
    def __throwError__(err: T.Any) -> ExceptT:  #62 (line in Coconut source)
        return _coconut_tail_call_of(throwE)(err)  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __catchError__(self, handler: T.Any) -> ExceptT:  #64 (line in Coconut source)
        return _coconut_tail_call_of(catchE)(self, handler)  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __controlT__(func: T.Any) -> ExceptT:  #67 (line in Coconut source)
        return ExceptT(func(runExceptT))  #67 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def __resultT__(state: Either[T.Any, T.Any]) -> Maybe[T.Any]:  #70 (line in Coconut source)
        if (isinstance)(state, Right):  #71 (line in Coconut source)
            return _coconut_tail_call_of(Just)(state.x)  #71 (line in Coconut source)
        return nothing  #71 (line in Coconut source)


    def __repr__(self) -> str:  #74 (line in Coconut source)
        return "<ExceptT>"  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #74 (line in Coconut source)

_nullExceptT: ExceptT = ExceptT(pure(Right(None)))  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def asExceptT(m: T.Any) -> ExceptT:  #80 (line in Coconut source)
    """
    asExceptT :: ExceptT e m a -> ExceptT e m a
    -- resolves placeholders like pure(x) and lift(m) to ExceptT
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullExceptT)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asExceptT)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def _continue(  #88 (line in Coconut source)
    ea: Either[T.Any, T.Any],  #89 (line in Coconut source)
    next_cont: T.Any,  #90 (line in Coconut source)
    rest: T.Tuple[T.Any, ...]  #91 (line in Coconut source)
    ) -> T.Any:  #92 (line in Coconut source)
    if (isinstance)(ea, Right):  #93 (line in Coconut source)
        return _coconut_tail_call_of(_run)(asExceptT(next_cont(ea.x)), rest)  #93 (line in Coconut source)
    return _coconut_tail_call_of(pure)(ea)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_continue)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _run(m: ExceptT, conts: T.Tuple[T.Any, ...]) -> T.Any:  #96 (line in Coconut source)
    while True:  #96 (line in Coconut source)
        _coconut_match_to_0 = m.action  #97 (line in Coconut source)
        _coconut_match_check_0 = False  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #97 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #97 (line in Coconut source)
            inner = _coconut.unmatched  #97 (line in Coconut source)
            cont = _coconut.unmatched  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #97 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #97 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #97 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #97 (line in Coconut source)
                _coconut_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_match_check_0:  #97 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #97 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #97 (line in Coconut source)
        if _coconut_match_check_0:  #97 (line in Coconut source)
            try:  #98 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #98 (line in Coconut source)
            except _coconut.NameError:  #98 (line in Coconut source)
                _coconut_tre_check_0 = False  #98 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #98 (line in Coconut source)
                (m, conts,) = (asExceptT(inner), (cont, conts),)  #98 (line in Coconut source)
                continue  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asExceptT(inner), (cont, conts))  #98 (line in Coconut source)

        elif TYPE_CHECKING:  #98 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #98 (line in Coconut source)
        result = m.action  #99 (line in Coconut source)
        if not conts:  #100 (line in Coconut source)
            return result  #101 (line in Coconut source)
        next_cont, rest = conts  #102 (line in Coconut source)
        _coconut_match_to_1 = result  #103 (line in Coconut source)
        _coconut_match_check_1 = False  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #103 (line in Coconut source)
            a = _coconut.unmatched  #103 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #103 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #103 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_temp_1[0]  #103 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #103 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #103 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                        _coconut_match_set_name_a = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                        _coconut_match_check_1 = True  #103 (line in Coconut source)
        if _coconut_match_check_1:  #103 (line in Coconut source)
            a = _coconut_match_set_name_a  #103 (line in Coconut source)
        if _coconut_match_check_1:  #103 (line in Coconut source)
            try:  #104 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #104 (line in Coconut source)
            except _coconut.NameError:  #104 (line in Coconut source)
                _coconut_tre_check_0 = False  #104 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #104 (line in Coconut source)
                (m, conts,) = (asExceptT(next_cont(a)), rest,)  #104 (line in Coconut source)
                continue  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asExceptT(next_cont(a)), rest)  #104 (line in Coconut source)

        return _coconut_tail_call_of((bind))(result, (lambda ea: _continue(ea, next_cont, rest)))  #105 (line in Coconut source)
        return None  #96 (line in Coconut source)


_coconut_recursive_func_0 = _run  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #96 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def runExceptT(m: T.Any) -> T.Any:  #108 (line in Coconut source)
    """
    runExceptT :: ExceptT e m a -> m (Either e a)
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asExceptT(m), ())  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExceptT)  #108 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #115 (line in Coconut source)

def except_(e: Either[_coconut_typevar_E_1, _coconut_typevar_A_1]) -> ExceptT[_coconut_typevar_E_1, T.Any, _coconut_typevar_A_1]:  #115 (line in Coconut source)
    """
    except :: Monad m => Either e a -> ExceptT e m a
    """  #118 (line in Coconut source)
    return ExceptT(pure(e))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(except_)  #115 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #122 (line in Coconut source)

def throwE(err: _coconut_typevar_E_2) -> ExceptT[_coconut_typevar_E_2, T.Any, T.Any]:  #122 (line in Coconut source)
    """
    throwE :: Monad m => e -> ExceptT e m a
    """  #125 (line in Coconut source)
    return ExceptT(pure(Left(err)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwE)  #122 (line in Coconut source)


def catchE(m: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> ExceptT:  #129 (line in Coconut source)
    """
    catchE :: Monad m => ExceptT e m a -> (e -> ExceptT e' m a) -> ExceptT e' m a
    """  #132 (line in Coconut source)
    return ExceptT(  #133 (line in Coconut source)
        (bind)(  #135 (line in Coconut source)
        runExceptT(m),  #134 (line in Coconut source)
        (lambda ea: runExceptT(handler(ea.x)) if (isinstance)(ea, Left) else pure(ea))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catchE)  #129 (line in Coconut source)


@_coconut_tco  #139 (line in Coconut source)
def handleE(handler: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #139 (line in Coconut source)
    """
    handleE :: Monad m => (e -> ExceptT e' m a) -> ExceptT e m a -> ExceptT e' m a
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(catchE)(m, handler)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleE)  #139 (line in Coconut source)


def tryE(m: T.Any) -> ExceptT:  #146 (line in Coconut source)
    """
    tryE :: Monad m => ExceptT e m a -> ExceptT e m (Either e a)
    """  #149 (line in Coconut source)
    return ExceptT(fmap(Right, runExceptT(m)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryE)  #146 (line in Coconut source)


def finallyE(m: T.Any, closer: T.Any) -> ExceptT:  #153 (line in Coconut source)
    """
    finallyE :: Monad m => ExceptT e m a -> ExceptT e m () -> ExceptT e m a
    """  #156 (line in Coconut source)
    return ExceptT(  #157 (line in Coconut source)
        (bind)(  #159 (line in Coconut source)
        runExceptT(m),  #158 (line in Coconut source)
            (lambda ea: (bind)(runExceptT(closer),  #160 (line in Coconut source)
                (lambda eb: pure(ea if (isinstance)(eb, Right) else eb))))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(finallyE)  #153 (line in Coconut source)


def withExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #167 (line in Coconut source)
    """
    withExceptT :: Functor m => (e -> e') -> ExceptT e m a -> ExceptT e' m a
    """  #170 (line in Coconut source)
    return ExceptT(fmap(lambda ea: Left(func(ea.x)) if (isinstance)(ea, Left) else ea, runExceptT(m)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExceptT)  #167 (line in Coconut source)


def mapExceptT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #174 (line in Coconut source)
    """
    mapExceptT :: (m (Either e a) -> n (Either e' b)) -> ExceptT e m a -> ExceptT e' n b
    """  #177 (line in Coconut source)
    return ExceptT(func(runExceptT(m)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExceptT)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def onE(m: T.Any, handler: T.Any) -> ExceptT:  #181 (line in Coconut source)
    """
    onE :: Monad m => ExceptT e m a -> ExceptT e m b -> ExceptT e m a
    -- runs handler, and then fails with m's error (or handler's, if it has
    --  one), if m fails
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(catchE)(m, lambda err: asExceptT(handler).__bind__(lambda _: throwE(err)))  #187 (line in Coconut source)


# Except e = ExceptT e Identity:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(onE)  #181 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #192 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #192 (line in Coconut source)
if TYPE_CHECKING:  #192 (line in Coconut source)
    Except = _coconut.TypeAliasType("Except", 'ExceptT[_coconut_typevar_E_3, Identity, _coconut_typevar_A_2]', type_params=(_coconut_typevar_E_3, _coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    Except = _coconut_type_alias('Except', 'ExceptT[_coconut_typevar_E_3, Identity, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_E_3, _coconut_typevar_A_2,))  #192 (line in Coconut source)



@_coconut_tco  #195 (line in Coconut source)
def runExcept(m: T.Any) -> Either[T.Any, T.Any]:  #195 (line in Coconut source)
    """
    runExcept :: Except e a -> Either e a
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runExceptT(m))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runExcept)  #195 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def mapExcept(func: _coconut.typing.Callable[[Either[T.Any, T.Any]], Either[T.Any, T.Any]], m: T.Any) -> ExceptT:  #202 (line in Coconut source)
    """
    mapExcept :: (Either e a -> Either e' b) -> Except e a -> Except e' b
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(mapExceptT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapExcept)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def withExcept(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ExceptT:  #209 (line in Coconut source)
    """
    withExcept :: (e -> e') -> Except e a -> Except e' a
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(withExceptT)(func, m)  #213 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (ExceptT m) a b
#: -- where a' is what the inner monad returns for an a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withExcept)  #209 (line in Coconut source)


liftCallCC = _coconut_partial(_lift_callCC, ExceptT)  #220 (line in Coconut source)

#: liftListen :: Monad m => Listen w m a' -> Listen w (ExceptT m) a
liftListen = _coconut_partial(_lift_listen, ExceptT)  #223 (line in Coconut source)

#: liftPass :: Monad m => Pass w m a' -> Pass w (ExceptT m) a
liftPass = _coconut_partial(_lift_pass, ExceptT)  #226 (line in Coconut source)


__all__ = [  #229 (line in Coconut source)
    "ExceptT",  #230 (line in Coconut source)
    "asExceptT",  #231 (line in Coconut source)
    "runExceptT",  #232 (line in Coconut source)
    "except_",  #233 (line in Coconut source)
    "throwE",  #234 (line in Coconut source)
    "catchE",  #235 (line in Coconut source)
    "handleE",  #236 (line in Coconut source)
    "tryE",  #237 (line in Coconut source)
    "finallyE",  #238 (line in Coconut source)
    "withExceptT",  #239 (line in Coconut source)
    "mapExceptT",  #240 (line in Coconut source)
    "onE",  #241 (line in Coconut source)
    "Except",  #242 (line in Coconut source)
    "runExcept",  #243 (line in Coconut source)
    "mapExcept",  #244 (line in Coconut source)
    "withExcept",  #245 (line in Coconut source)
    "liftCallCC",  #246 (line in Coconut source)
    "liftListen",  #247 (line in Coconut source)
    "liftPass"]  #248 (line in Coconut source)
