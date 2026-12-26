#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3dfc103

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Control/Monad/Reader/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Reader: the Reader monad.

Reader computations are run by a stack-safe trampoline. Note that plain
functions are also Reader monads (with the same instances), so
Reader(f) is mostly useful for readability and for ask/local.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

from prelude.base.classes import Generalizable  #11 (line in Coconut source)
from prelude.base.classes import Monadic  #11 (line in Coconut source)
from prelude.base.classes import asActionOf  #11 (line in Coconut source)
from prelude.base.classes import asTypeOf  #11 (line in Coconut source)
from prelude.base.classes import bind  #11 (line in Coconut source)
from prelude.base.trampoline import Bind  #12 (line in Coconut source)
from prelude.base.trampoline import Stopped  #12 (line in Coconut source)
from prelude.base.trampoline import advance  #12 (line in Coconut source)
from prelude.base.trampoline import drive  #12 (line in Coconut source)
from prelude.base.trampoline import resumed  #12 (line in Coconut source)
from prelude.base.types import _Knot  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import mapReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import withReaderT  # NOQA (re-exported, as mtl does)  #14 (line in Coconut source)


@_coconut_tco  #17 (line in Coconut source)
def _any_local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #17 (line in Coconut source)
    from prelude.Control.Monad.Reader.Class import local as any_local  #18 (line in Coconut source)
    return _coconut_tail_call_of(any_local)(func, m)  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_any_local)  #17 (line in Coconut source)


class _Local(_coconut.collections.namedtuple("_Local", ('func', 'm'))):  #22 (line in Coconut source)
    """The primitive of local(func, m)."""  #23 (line in Coconut source)


    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('func', 'm')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, m,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #26 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    class _coconut_data_fields_Reader(_coconut.typing.Tuple['_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind, _Local]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __match_args__ = ('action',)  #26 (line in Coconut source)
        def __new__(cls, action: '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind, _Local]'):  #26 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #26 (line in Coconut source)
        @_coconut.property  #26 (line in Coconut source)
        def action(self) -> '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind, _Local]':  #26 (line in Coconut source)
            raise _coconut.NotImplementedError()  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    class _coconut_data_fields_Reader(_coconut.NamedTuple("Reader", [("action", '_coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind, _Local]')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
        __slots__ = ()  #26 (line in Coconut source)
class Reader(_coconut_data_fields_Reader[_coconut_typevar_R_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], Generalizable, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_A_0]):  #26 (line in Coconut source)
    """
    newtype Reader r a = Reader {runReader :: r -> a}
    -- Reader(func) wraps a function from an environment to a result; run
    --  it with runReader(m, env)
    """  #31 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ('action',)  #26 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        action: _coconut.typing.Union[(_coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_A_0]), Bind, _Local]  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

    @staticmethod  #32 (line in Coconut source)
    def __pure__(x: T.Any) -> Reader[T.Any, T.Any]:  #33 (line in Coconut source)
        return Reader(lambda _: x)  #33 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Reader[_coconut_typevar_R_0, _coconut_typevar_B_0]:  #35 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda x: Reader(lambda _: func(x)))  #36 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], Reader[_coconut_typevar_R_0, _coconut_typevar_B_1]]) -> Reader[_coconut_typevar_R_0, _coconut_typevar_B_1]:  #38 (line in Coconut source)
        return Reader(Bind(self, func))  #39 (line in Coconut source)


    @staticmethod  #41 (line in Coconut source)
    def __reader__(func: T.Any) -> Reader:  #42 (line in Coconut source)
        return Reader(func)  #42 (line in Coconut source)


    def __local__(self, func: T.Any) -> Reader:  #44 (line in Coconut source)
        return Reader(_Local(func, self))  #44 (line in Coconut source)


    @staticmethod  #46 (line in Coconut source)
    def __mfix__(func: _coconut.typing.Callable[[_coconut.typing.Callable[[], T.Any]], T.Any]) -> Reader:  #47 (line in Coconut source)
        @_coconut_tco  #48 (line in Coconut source)
        def action(r: T.Any) -> T.Any:  #48 (line in Coconut source)
            knot = _Knot()  #49 (line in Coconut source)
            return _coconut_tail_call_of(knot.tie)(runReader(func(knot), r))  #50 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(action, None, lambda: {"T": lambda: T})  #48 (line in Coconut source)


        return Reader(action)  #52 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def generalize(self) -> T.Any:  #54 (line in Coconut source)
        from prelude.Control.Monad.Reader.Class import reader as any_reader  #55 (line in Coconut source)
        return _coconut_tail_call_of((bind))(any_reader(lambda r: advance(self, _part_step, r)[0]), resumed)  #56 (line in Coconut source)


    def __repr__(self) -> str:  #58 (line in Coconut source)
        return "<Reader>"  #58 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #58 (line in Coconut source)

_nullReader: Reader = Reader(lambda _: None)  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def asReader(m: T.Any) -> Reader:  #64 (line in Coconut source)
    """
    asReader :: Reader r a -> Reader r a
    -- resolves placeholders like pure(x) to Reader
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullReader)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asReader)  #64 (line in Coconut source)


if TYPE_CHECKING:  #72 (line in Coconut source)
    def _run_step(primitive: T.Any, env: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #72 (line in Coconut source)

        if _coconut.isinstance(primitive, _Local):  #74 (line in Coconut source)
            _coconut_case_func_0 = primitive.func  #74 (line in Coconut source)
            m = primitive.m  #74 (line in Coconut source)
            return (runReader(m, _coconut_case_func_0(env)), env)  #74 (line in Coconut source)
        _coconut_case_func_1 = primitive  #75 (line in Coconut source)
        return (_coconut_case_func_1(env), env)  #75 (line in Coconut source)


else:  #72 (line in Coconut source)
    @_coconut_match_params('1 primitive, env', {"primitive": 'T.Any', "env": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #72 (line in Coconut source)
    def _run_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #72 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #72 (line in Coconut source)
        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, _Local):  #74 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _Local and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, _Local, '_Local', 2)  #74 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_temp_1  #74 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #74 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_2[0]  #74 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_2[1]  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                func = _coconut_match_set_name_func  #74 (line in Coconut source)
                m = _coconut_match_set_name_m  #74 (line in Coconut source)
                env = _coconut_match_set_name_env  #74 (line in Coconut source)

                return (runReader(m, func(env)), env)  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #75 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #75 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_3  #75 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_4  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                func = _coconut_match_set_name_func  #75 (line in Coconut source)
                env = _coconut_match_set_name_env  #75 (line in Coconut source)

                return (func(env), env)  #75 (line in Coconut source)



        if _coconut_match_check_0 is False:  #72 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_step', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)




if TYPE_CHECKING:  #78 (line in Coconut source)
    def _part_step(primitive: T.Any, env: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #78 (line in Coconut source)
        """_run_step for advance, where m might go on in some other monad."""  #78 (line in Coconut source)

        if _coconut.isinstance(primitive, _Local):  #81 (line in Coconut source)
            _coconut_case_func_2 = primitive.func  #81 (line in Coconut source)
            m = primitive.m  #81 (line in Coconut source)
            result = advance((asTypeOf)(m, _nullReader), _part_step, _coconut_case_func_2(env))[0]  #82 (line in Coconut source)
            return (  #83 (line in Coconut source)
                Stopped(  #84 (line in Coconut source)
                    _any_local(_coconut_case_func_2, result.resume()), ()  #85 (line in Coconut source)
                ) if (isinstance)(result, Stopped) else result,  #86 (line in Coconut source)
                env)  #87 (line in Coconut source)
        _coconut_case_func_3 = primitive  #89 (line in Coconut source)
        return (_coconut_case_func_3(env), env)  #89 (line in Coconut source)


else:  #78 (line in Coconut source)
    @_coconut_match_params('1 primitive, env', {"primitive": 'T.Any', "env": 'T.Any', "return": '(_coconut.typing.Tuple[T.Any, T.Any])'})  #78 (line in Coconut source)
    def _part_step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """_run_step for advance, where m might go on in some other monad."""  #78 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #78 (line in Coconut source)
        if not _coconut_match_check_1:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #81 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #81 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Local):  #81 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Local and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Local, '_Local', 2)  #81 (line in Coconut source)
                    _coconut_match_set_name_env = _coconut_match_temp_6  #81 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #81 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_7[0]  #81 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_7[1]  #81 (line in Coconut source)
                        if not _coconut_match_kwargs:  #81 (line in Coconut source)
                            _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)
                func = _coconut_match_set_name_func  #81 (line in Coconut source)
                m = _coconut_match_set_name_m  #81 (line in Coconut source)
                env = _coconut_match_set_name_env  #81 (line in Coconut source)

                result = advance((asTypeOf)(m, _nullReader), _part_step, func(env))[0]  #82 (line in Coconut source)
                return (Stopped(  #84 (line in Coconut source)
                        _any_local(func, result.resume()), ()  #85 (line in Coconut source)
                    ) if (isinstance)(result, Stopped) else result,  #86 (line in Coconut source)
                    env)  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("env" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #89 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("env")  #89 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #89 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_temp_9  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                func = _coconut_match_set_name_func  #89 (line in Coconut source)
                env = _coconut_match_set_name_env  #89 (line in Coconut source)

                return (func(env), env)  #89 (line in Coconut source)



        if _coconut_match_check_1 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _part_step', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #92 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #92 (line in Coconut source)

def reader(func: _coconut.typing.Callable[[_coconut_typevar_R_1], _coconut_typevar_A_1]) -> Reader[_coconut_typevar_R_1, _coconut_typevar_A_1]:  #92 (line in Coconut source)
    """
    reader :: (r -> a) -> Reader r a
    """  #95 (line in Coconut source)
    return Reader(func)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #92 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #99 (line in Coconut source)
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #99 (line in Coconut source)

def runReader(m: Reader[_coconut_typevar_R_2, _coconut_typevar_A_2], env: _coconut_typevar_R_2) -> _coconut_typevar_A_2:  #99 (line in Coconut source)
    """
    runReader :: Reader r a -> r -> a
    """  #102 (line in Coconut source)
    return drive(asReader(m), _run_step, env, asReader)[0]  #103 (line in Coconut source)


#: ask :: Reader r r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #99 (line in Coconut source)


ask: Reader[T.Any, T.Any] = Reader(lambda env: env)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)


_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #110 (line in Coconut source)

def asks(func: _coconut.typing.Callable[[_coconut_typevar_R_3], _coconut_typevar_A_3]) -> Reader[_coconut_typevar_R_3, _coconut_typevar_A_3]:  #110 (line in Coconut source)
    """
    asks :: (r -> a) -> Reader r a
    """  #113 (line in Coconut source)
    return Reader(func)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #110 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    _coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #117 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #117 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[_coconut_typevar_R_4], _coconut_typevar_R_4], m: Reader[_coconut_typevar_R_4, _coconut_typevar_A_4]) -> Reader[_coconut_typevar_R_4, _coconut_typevar_A_4]:  #117 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func
    """  #117 (line in Coconut source)

        if _coconut.isinstance(m, Reader):  #124 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Reader[_coconut_typevar_R_4, _coconut_typevar_A_4], None)), Reader) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Reader, None)), _coconut.typing.cast(Reader[_coconut_typevar_R_4, _coconut_typevar_A_4], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
            _coconut_case_m_0 = m  #124 (line in Coconut source)
            return Reader(_Local(func, _coconut_case_m_0))  #124 (line in Coconut source)
        raise _coconut.NotImplementedError  #125 (line in Coconut source)
    @_coconut.typing.overload  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #117 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func
    """  #117 (line in Coconut source)

        if _coconut.isinstance(m, Reader):  #124 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(T.Any, None)), Reader) or _coconut.instance_fits(_coconut.exactly(_coconut.typing.cast(Reader, None)), _coconut.typing.cast(T.Any, None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Reader[_coconut_typevar_R_4, _coconut_typevar_A_4], None)), Reader) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(Reader[_coconut_typevar_R_4, _coconut_typevar_A_4], None)), _coconut.typing.cast(Reader, None))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #124 (line in Coconut source)
            _coconut_case_m_0 = m  #124 (line in Coconut source)
            return Reader(_Local(func, _coconut_case_m_0))  #124 (line in Coconut source)
        return _any_local(func, m)  #125 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def local(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func
    """  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 func, m')  #117 (line in Coconut source)
    def local(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    local :: MonadReader r m => (r -> r) -> m a -> m a
    -- runs m in an environment modified by func
    """  #117 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_2:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #124 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #124 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_10  #124 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, Reader):  #124 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #124 (line in Coconut source)
                    if not _coconut_match_kwargs:  #124 (line in Coconut source)
                        _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                func = _coconut_match_set_name_func  #124 (line in Coconut source)
                m = _coconut_match_set_name_m  #124 (line in Coconut source)

                return Reader(_Local(func, m))  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #125 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #125 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #125 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_13  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_2 = True  #125 (line in Coconut source)
            if _coconut_match_check_2:  #125 (line in Coconut source)
                func = _coconut_match_set_name_func  #125 (line in Coconut source)
                m = _coconut_match_set_name_m  #125 (line in Coconut source)

                return _coconut_tail_call_of(_any_local)(func, m)  #125 (line in Coconut source)



        if _coconut_match_check_2 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def local[R, A]', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




withReader = local  #128 (line in Coconut source)


_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #131 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #131 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def mapReader(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_2], m: Reader[_coconut_typevar_R_5, _coconut_typevar_A_5]) -> Reader[_coconut_typevar_R_5, _coconut_typevar_B_2]:  #131 (line in Coconut source)
    """
    mapReader :: (a -> b) -> Reader r a -> Reader r b
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(m.__fmap__)(func)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReader)  #131 (line in Coconut source)


__all__ = [  #138 (line in Coconut source)
    "Reader",  #139 (line in Coconut source)
    "asReader",  #140 (line in Coconut source)
    "reader",  #141 (line in Coconut source)
    "runReader",  #142 (line in Coconut source)
    "ask",  #143 (line in Coconut source)
    "asks",  #144 (line in Coconut source)
    "local",  #145 (line in Coconut source)
    "withReader",  #146 (line in Coconut source)
    "ReaderT",  #147 (line in Coconut source)
    "runReaderT",  #148 (line in Coconut source)
    "mapReaderT",  #149 (line in Coconut source)
    "withReaderT",  #150 (line in Coconut source)
    "mapReader"]  #151 (line in Coconut source)
