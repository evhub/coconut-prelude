#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x95e3491f

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Control/Monad/Trans/Reader.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad.Trans.Reader: the ReaderT monad transformer, which adds a
read-only environment to an inner monad.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import Monadic  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import liftIO  #8 (line in Coconut source)
from prelude.base.classes import asActionOf  #8 (line in Coconut source)
from prelude.base.classes import empty  #8 (line in Coconut source)
from prelude.base.classes import alt  #8 (line in Coconut source)
from prelude.base.classes import Pure  #8 (line in Coconut source)
from prelude.base.trampoline import Bind  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_callCC  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Control import _lift_catch  #21 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_M_0 = _coconut.typing.TypeVar("_coconut_typevar_M_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #24 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #31 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #33 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #37 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #24 (line in Coconut source)
    class _coconut_data_fields_ReaderT(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
        __match_args__ = ('action',)  #24 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'ReaderT[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
        @_coconut.property  #24 (line in Coconut source)
        def action(self) -> 'T.Any':  #24 (line in Coconut source)
            raise _coconut.NotImplementedError()  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    class _coconut_data_fields_ReaderT(_coconut.NamedTuple("ReaderT", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
        __slots__ = ()  #24 (line in Coconut source)
class ReaderT(_coconut_data_fields_ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_A_0]):  #24 (line in Coconut source)
    """
    newtype ReaderT r m a = ReaderT {runReaderT :: r -> m a}
    -- binds are run by a loop, so long chains of binds run in constant
    --  stack space when the inner monad is pure or stack-safe itself
    """  #29 (line in Coconut source)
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

    @staticmethod  #30 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> ReaderT[T.Any, T.Any, _coconut_typevar_B_0]:  #31 (line in Coconut source)
        return ReaderT(lambda _: pure(x))  #31 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __fmap__(self,  #33 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_1]:  #34 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(  #33 (line in Coconut source)
            lambda a: ReaderT(lambda _: pure(func(a))))  #34 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]]) -> ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_2]:  #37 (line in Coconut source)
        return ReaderT(Bind(self, func))  #40 (line in Coconut source)


    @staticmethod  #42 (line in Coconut source)
    def __fail__(msg: str) -> ReaderT:  #43 (line in Coconut source)
        from prelude.base.classes import fail  #44 (line in Coconut source)
        return ReaderT(lambda _: fail(msg))  #45 (line in Coconut source)


    @staticmethod  #47 (line in Coconut source)
    def __empty__() -> ReaderT:  #48 (line in Coconut source)
        return ReaderT(lambda _: empty)  #48 (line in Coconut source)


    def __alt__(self, other: ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut_typevar_B_3]) -> ReaderT[_coconut_typevar_R_0, _coconut_typevar_M_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #50 (line in Coconut source)
        return ReaderT(  #50 (line in Coconut source)
            lambda r: alt(runReaderT(self, r), runReaderT(other, r)))  #51 (line in Coconut source)


    @staticmethod  #54 (line in Coconut source)
    def __lift__(m: T.Any) -> ReaderT:  #55 (line in Coconut source)
        return ReaderT(lambda _: m)  #55 (line in Coconut source)


    @staticmethod  #57 (line in Coconut source)
    @_coconut_tco  #58 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ReaderT:  #58 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT.__lift__)(liftIO(io))  #58 (line in Coconut source)


    @staticmethod  #60 (line in Coconut source)
    def __reader__(func: T.Any) -> ReaderT:  #61 (line in Coconut source)
        return ReaderT(lambda r: pure(func(r)))  #61 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __local__(self, func: T.Any) -> ReaderT:  #63 (line in Coconut source)
        return _coconut_tail_call_of(local)(func, self)  #63 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __controlT__(func: T.Any) -> ReaderT:  #66 (line in Coconut source)
        return ReaderT(lambda r: func(_coconut_complex_partial(runReaderT, {1: r}, 2, ())))  #66 (line in Coconut source)


    @staticmethod  #68 (line in Coconut source)
    @_coconut_tco  #69 (line in Coconut source)
    def __resultT__(state: T.Any) -> Maybe[T.Any]:  #69 (line in Coconut source)
        return _coconut_tail_call_of(Just)(state)  #69 (line in Coconut source)


    def __repr__(self) -> str:  #71 (line in Coconut source)
        return "<ReaderT>"  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #71 (line in Coconut source)

_nullReaderT: ReaderT = ReaderT(lambda _: pure(None))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def asReaderT(m: T.Any) -> ReaderT:  #77 (line in Coconut source)
    """
    asReaderT :: ReaderT r m a -> ReaderT r m a
    -- resolves placeholders like pure(x) and lift(m) to ReaderT
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of((asActionOf))(m, _nullReaderT)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asReaderT)  #77 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _run(m: ReaderT, env: T.Any, conts: T.Tuple[T.Any, ...]) -> T.Any:  #85 (line in Coconut source)
    while True:  #85 (line in Coconut source)
        _coconut_match_to_0 = m.action  #86 (line in Coconut source)
        _coconut_match_check_0 = False  #86 (line in Coconut source)
        if TYPE_CHECKING:  #86 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut.unmatched  #86 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut.unmatched  #86 (line in Coconut source)
            inner = _coconut.unmatched  #86 (line in Coconut source)
            cont = _coconut.unmatched  #86 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #86 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #86 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_0[0]  #86 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_0[1]  #86 (line in Coconut source)
                _coconut_match_check_0 = True  #86 (line in Coconut source)
        if _coconut_match_check_0:  #86 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #86 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #86 (line in Coconut source)
        if _coconut_match_check_0:  #86 (line in Coconut source)
            try:  #87 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #87 (line in Coconut source)
            except _coconut.NameError:  #87 (line in Coconut source)
                _coconut_tre_check_0 = False  #87 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #87 (line in Coconut source)
                (m, env, conts,) = (asReaderT(inner), env, (cont, conts),)  #87 (line in Coconut source)
                continue  #87 (line in Coconut source)
            else:  #87 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(inner), env, (cont, conts))  #87 (line in Coconut source)

        elif TYPE_CHECKING:  #87 (line in Coconut source)
            assert not _coconut.isinstance(m.action, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #87 (line in Coconut source)
        result = m.action(env)  #88 (line in Coconut source)
        if not conts:  #89 (line in Coconut source)
            return result  #90 (line in Coconut source)
        next_cont, rest = conts  #91 (line in Coconut source)
        _coconut_match_to_1 = result  #92 (line in Coconut source)
        _coconut_match_check_1 = False  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #92 (line in Coconut source)
            a = _coconut.unmatched  #92 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_to_1, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #92 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_to_1, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #92 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_1[0]  #92 (line in Coconut source)
                _coconut_match_check_1 = True  #92 (line in Coconut source)
        if _coconut_match_check_1:  #92 (line in Coconut source)
            a = _coconut_match_set_name_a  #92 (line in Coconut source)
        if _coconut_match_check_1:  #92 (line in Coconut source)
            try:  #93 (line in Coconut source)
                _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #93 (line in Coconut source)
            except _coconut.NameError:  #93 (line in Coconut source)
                _coconut_tre_check_0 = False  #93 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #93 (line in Coconut source)
                (m, env, conts,) = (asReaderT(next_cont(a)), env, rest,)  #93 (line in Coconut source)
                continue  #93 (line in Coconut source)
            else:  #93 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asReaderT(next_cont(a)), env, rest)  #93 (line in Coconut source)

        elif TYPE_CHECKING:  #93 (line in Coconut source)
            assert not _coconut.isinstance(result, _coconut.unhandled_data_type(Pure, 1)[0] or Pure)  #93 (line in Coconut source)
        return _coconut_tail_call_of((bind))(result, (lambda a: _run(asReaderT(next_cont(a)), env, rest)))  #94 (line in Coconut source)
        return None  #85 (line in Coconut source)


_coconut_recursive_func_0 = _run  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #85 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def runReaderT(m: T.Any, env: T.Any) -> T.Any:  #97 (line in Coconut source)
    """
    runReaderT :: ReaderT r m a -> r -> m a
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asReaderT(m), env, ())  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReaderT)  #97 (line in Coconut source)


def reader(func: _coconut.typing.Callable[[T.Any], T.Any]) -> ReaderT:  #104 (line in Coconut source)
    """
    reader :: Monad m => (r -> a) -> ReaderT r m a
    """  #107 (line in Coconut source)
    return ReaderT(lambda r: pure(func(r)))  #108 (line in Coconut source)


#: ask :: Monad m => ReaderT r m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reader)  #104 (line in Coconut source)


ask: ReaderT = ReaderT(lambda r: pure(r))  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)


_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #115 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #115 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def asks(func: _coconut.typing.Callable[[_coconut_typevar_R_1], _coconut_typevar_A_1]) -> ReaderT[_coconut_typevar_R_1, T.Any, _coconut_typevar_A_1]:  #115 (line in Coconut source)
    """
    asks :: Monad m => (r -> a) -> ReaderT r m a
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(reader)(func)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asks)  #115 (line in Coconut source)


def local(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #122 (line in Coconut source)
    """
    local :: (r -> r) -> ReaderT r m a -> ReaderT r m a
    """  #125 (line in Coconut source)
    return ReaderT(lambda r: runReaderT(m, func(r)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(local)  #122 (line in Coconut source)


withReaderT = local  #129 (line in Coconut source)


def mapReaderT(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #132 (line in Coconut source)
    """
    mapReaderT :: (m a -> n b) -> ReaderT r m a -> ReaderT r n b
    """  #135 (line in Coconut source)
    return ReaderT(lambda r: func(runReaderT(m, r)))  #136 (line in Coconut source)


# Reader r = ReaderT r Identity (Control.Monad.Reader has a faster Reader type):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReaderT)  #132 (line in Coconut source)


Reader = ReaderT  #141 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def runReader(m: T.Any, env: T.Any) -> T.Any:  #144 (line in Coconut source)
    """
    runReader :: Reader r a -> r -> a
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(runIdentity)(runReaderT(m, env))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReader)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def mapReader(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> ReaderT:  #151 (line in Coconut source)
    """
    mapReader :: (a -> b) -> Reader r a -> Reader r b
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(mapReaderT)(_coconut_base_compose(runIdentity, (func, 0, False), (pure, 0, False)), m)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapReader)  #151 (line in Coconut source)


withReader = withReaderT  #158 (line in Coconut source)


# Lifting other operations (see Control.Monad.Signatures for their types):

#: liftCallCC :: CallCC m a' b' -> CallCC (ReaderT m) a b
#: -- where a' is what the inner monad returns for an a
liftCallCC = _coconut_partial(_lift_callCC, ReaderT)  #165 (line in Coconut source)

#: liftCatch :: Catch e m a' -> Catch e (ReaderT m) a
liftCatch = _coconut_partial(_lift_catch, ReaderT)  #168 (line in Coconut source)


__all__ = [  #171 (line in Coconut source)
    "ReaderT",  #172 (line in Coconut source)
    "asReaderT",  #173 (line in Coconut source)
    "runReaderT",  #174 (line in Coconut source)
    "reader",  #175 (line in Coconut source)
    "ask",  #176 (line in Coconut source)
    "asks",  #177 (line in Coconut source)
    "local",  #178 (line in Coconut source)
    "withReaderT",  #179 (line in Coconut source)
    "mapReaderT",  #180 (line in Coconut source)
    "Reader",  #181 (line in Coconut source)
    "runReader",  #182 (line in Coconut source)
    "mapReader",  #183 (line in Coconut source)
    "withReader",  #184 (line in Coconut source)
    "liftCallCC",  #185 (line in Coconut source)
    "liftCatch"]  #186 (line in Coconut source)
