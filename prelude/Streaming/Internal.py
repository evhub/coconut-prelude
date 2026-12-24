#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc84d5944

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../prelude-source/Streaming/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Streaming.Internal (from the streaming package): Stream, and the functions
that work whatever its steps are.

A stream is a tree of nodes that hold the rest of it as further streams, put
off with Delay, so that nothing is done until it's needed, and expose finds
its first step, by a loop that keeps what comes after on a stack of its own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.classes import Monadic  #12 (line in Coconut source)
from prelude.base.classes import fmap  #12 (line in Coconut source)
from prelude.base.classes import lift  #12 (line in Coconut source)
from prelude.base.classes import asTypeOf  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import onwards  #12 (line in Coconut source)
from prelude.base.classes import join  #12 (line in Coconut source)
from prelude.base.classes import liftA2  #12 (line in Coconut source)
from prelude.base.classes import liftIO  #12 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import mempty  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.types import Either  #26 (line in Coconut source)
from prelude.base.types import Just  #26 (line in Coconut source)
from prelude.base.types import Left  #26 (line in Coconut source)
from prelude.base.types import Right  #26 (line in Coconut source)
from prelude.base.types import nothing  #26 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #27 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #28 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local as _local  #29 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #30 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #31 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #31 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #31 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #56 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Stream: 'Stream[_coconut.typing.Any, _coconut.typing.Any]'  #34 (line in Coconut source)
class _coconut_union_Stream(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #34 (line in Coconut source)
    """
    data Stream f m r = Step !(f (Stream f m r)) | Effect (m (Stream f m r)) | Return r
    -- steps, each an f of the rest of the stream, with actions in between, and
    --  a result at the end. A stream of ints is a Stream[Of[int, T.Any], R].
    --  (The type here doesn't say which monad the actions are in.)
    """  #40 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('Step', 'Effect', 'Return', 'Delay', '_After')  #34 (line in Coconut source)
    """What every kind of stream can do."""  #47 (line in Coconut source)

    @staticmethod  #49 (line in Coconut source)
    def __pure__(x: T.Any) -> Stream[T.Any, T.Any]:  #50 (line in Coconut source)
        return Return(x)  #50 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_S_0]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_0]:  # pyright: ignore[reportGeneralTypeIssues]  #52 (line in Coconut source)
        return _After(  #52 (line in Coconut source)
            self, lambda x: Return(func(x)))  #53 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #56 (line in Coconut source)
        return _After(self, func)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __lift__(m: T.Any) -> Stream[T.Any, T.Any]:  #62 (line in Coconut source)
        return Effect(fmap(Return, m))  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Stream[T.Any, T.Any]:  #65 (line in Coconut source)
        return Effect(  #65 (line in Coconut source)
            fmap(Return, liftIO(io)))  #66 (line in Coconut source)


    @staticmethod  #69 (line in Coconut source)
    def __fail__(msg: str) -> Stream[T.Any, T.Any]:  #70 (line in Coconut source)
        from prelude.base.classes import fail  #71 (line in Coconut source)
        return Effect(fail(msg))  #72 (line in Coconut source)


    @staticmethod  #74 (line in Coconut source)
    def __empty__() -> Stream[T.Any, T.Any]:  #75 (line in Coconut source)
        return never  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #77 (line in Coconut source)
        return _coconut_tail_call_of(zipsWith_)(  #77 (line in Coconut source)
            liftA2, self, other)  #78 (line in Coconut source)


    @staticmethod  #81 (line in Coconut source)
    def __mempty__() -> Stream[T.Any, T.Any]:  #82 (line in Coconut source)
        return Return(mempty)  #82 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #84 (line in Coconut source)
            mappend, self, other)  #85 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        return _coconut_tail_call_of(through)(  #88 (line in Coconut source)
            _coconut_partial(hoist, nat), Step, self, lambda m: Effect(nat(fmap(_coconut_partial(hoist, nat), m))))  #89 (line in Coconut source)


    @_coconut_tco  #92 (line in Coconut source)
    def __embed__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #92 (line in Coconut source)
        return _coconut_tail_call_of(_embed)(func, self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __local__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        return _coconut_tail_call_of(hoist)(_coconut_partial(  #94 (line in Coconut source)
            _local, func), self)  #95 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #98 (line in Coconut source)
        return "<Stream>"  #98 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #34 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stream'))(_coconut_union_Stream)  #34 (line in Coconut source)
if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.typing.Tuple['_coconut_typevar_F_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #41 (line in Coconut source)
        __match_args__ = ('layer',)  #41 (line in Coconut source)
        def __new__(cls, layer: '_coconut_typevar_F_0') -> 'Step[_coconut_typevar_F_0, _coconut.typing.Any]':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
        @_coconut.property  #41 (line in Coconut source)
        def layer(self) -> '_coconut_typevar_F_0':  #41 (line in Coconut source)
            raise _coconut.NotImplementedError()  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.typing.NamedTuple("Step", [("layer", '_coconut_typevar_F_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #41 (line in Coconut source)
        __slots__ = ()  #41 (line in Coconut source)
class Step(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Step[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('layer',)  #41 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        layer: _coconut_typevar_F_0  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layer,) = _coconut.data_field_getters(1)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layer',))  #41 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #42 (line in Coconut source)
        __match_args__ = ('action',)  #42 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Effect[_coconut.typing.Any, _coconut.typing.Any]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def action(self) -> 'T.Any':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.typing.NamedTuple("Effect", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class Effect(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('action',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        action: T.Any  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #42 (line in Coconut source)
if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #43 (line in Coconut source)
        __match_args__ = ('result',)  #43 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_0') -> 'Return[_coconut.typing.Any, _coconut_typevar_R_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_0':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.NamedTuple("Return", [("result", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Return(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Return[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('result',)  #43 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        result: _coconut_typevar_R_0  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #43 (line in Coconut source)
if TYPE_CHECKING:  #44 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #44 (line in Coconut source)
        __match_args__ = ('thunk',)  #44 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> 'Delay[_coconut.typing.Any, _coconut.typing.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
        @_coconut.property  #44 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #44 (line in Coconut source)
            raise _coconut.NotImplementedError()  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.typing.NamedTuple("Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #44 (line in Coconut source)
        __slots__ = ()  #44 (line in Coconut source)
class Delay(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('thunk',)  #44 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #44 (line in Coconut source)
if TYPE_CHECKING:  #45 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #45 (line in Coconut source)
        __match_args__ = ('stream', 'conts')  #45 (line in Coconut source)
        def __new__(cls, stream: 'T.Any', conts: 'T.Any') -> '_After[_coconut.typing.Any, _coconut.typing.Any]':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def stream(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
        @_coconut.property  #45 (line in Coconut source)
        def conts(self) -> 'T.Any':  #45 (line in Coconut source)
            raise _coconut.NotImplementedError()  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.typing.NamedTuple("_After", [("stream", 'T.Any'), ("conts", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #45 (line in Coconut source)
        __slots__ = ()  #45 (line in Coconut source)
class _After(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields__After[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ('stream', 'conts')  #45 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        stream: T.Any  #45 (line in Coconut source)
        conts: T.Any  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stream, conts,) = _coconut.data_field_getters(2)  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stream', 'conts'))  #45 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Stream = _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_Stream.__union_variants__ = (Step, Effect, Return, Delay, _After)  #34 (line in Coconut source)
    _coconut_union_Stream.__union__ = _coconut_union_Stream  #34 (line in Coconut source)
    Stream = _coconut_union_Stream  #34 (line in Coconut source)

if TYPE_CHECKING:  #101 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #101 (line in Coconut source)
else:  #101 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #101 (line in Coconut source)



def asStream(m: T.Any) -> _Any:  #104 (line in Coconut source)
    """A stream, resolving placeholders like pure(x) and lift(m)."""  #105 (line in Coconut source)
    stream = (asTypeOf)(m, _done)  #106 (line in Coconut source)
    if not (isinstance)(stream, (Step, Effect, Return, Delay, _After)):  #107 (line in Coconut source)
        raise TypeError(  #108 (line in Coconut source)
            f"expected a Stream, but got {stream!r} (use lift to run an action in a stream)")  #109 (line in Coconut source)
    return stream  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStream)  #104 (line in Coconut source)


_done: _Any = Return(())  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def expose(  #117 (line in Coconut source)
    stream: T.Any,  #118 (line in Coconut source)
    conts: T.Any=()) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #119 (line in Coconut source)
    """
    The first step, action, or result of a stream. conts are what comes after
    it, as a stack: () or (cont, conts), where a cont can be a stack itself.
    """  #124 (line in Coconut source)
    while True:  #117 (line in Coconut source)
        _coconut_case_match_to_0 = asStream(stream)  #124 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #126 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #126 (line in Coconut source)
            thunk = _coconut_sentinel  #126 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Delay):  #126 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Delay, 'Delay', 1)  #126 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #126 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_0[0]  #126 (line in Coconut source)
                _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0:  #126 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            try:  #127 (line in Coconut source)
                _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #127 (line in Coconut source)
            except _coconut.NameError:  #127 (line in Coconut source)
                _coconut_tre_check_0 = False  #127 (line in Coconut source)
            if _coconut_tre_check_0:  #127 (line in Coconut source)
                (stream, conts,) = (thunk(), conts,)  #127 (line in Coconut source)
                continue  #127 (line in Coconut source)
            else:  #127 (line in Coconut source)
                return _coconut_tail_call_of(expose)(thunk(), conts)  #127 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #128 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #128 (line in Coconut source)
                before = _coconut_sentinel  #128 (line in Coconut source)
                after = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _After):  #128 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _After, '_After', 2)  #128 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #128 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_1[0]  #128 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[1]  #128 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_case_match_check_0:  #128 (line in Coconut source)
                before = _coconut_match_set_name_before  #128 (line in Coconut source)
                after = _coconut_match_set_name_after  #128 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #128 (line in Coconut source)
                try:  #129 (line in Coconut source)
                    _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #129 (line in Coconut source)
                except _coconut.NameError:  #129 (line in Coconut source)
                    _coconut_tre_check_0 = False  #129 (line in Coconut source)
                if _coconut_tre_check_0:  #129 (line in Coconut source)
                    (stream, conts,) = (before, (after, conts),)  #129 (line in Coconut source)
                    continue  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    return _coconut_tail_call_of(expose)(before, (after, conts))  #129 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #130 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #130 (line in Coconut source)
                done = _coconut_sentinel  #130 (line in Coconut source)
                result = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Return):  #130 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_case_match_to_0  #130 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Return, 'Return', 1)  #130 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #130 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_2[0]  #130 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_case_match_check_0:  #130 (line in Coconut source)
                done = _coconut_match_set_name_done  #130 (line in Coconut source)
                result = _coconut_match_set_name_result  #130 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(done, result, conts)  #131 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #132 (line in Coconut source)
                step = _coconut_sentinel  #132 (line in Coconut source)
                layer = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Step):  #132 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_case_match_to_0  #132 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Step, 'Step', 1)  #132 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #132 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_3[0]  #132 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #132 (line in Coconut source)
            if _coconut_case_match_check_0:  #132 (line in Coconut source)
                step = _coconut_match_set_name_step  #132 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #132 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
                return step if conts == () else Step(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), layer))  #133 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #134 (line in Coconut source)
            if TYPE_CHECKING:  #134 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #134 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_sentinel  #134 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #134 (line in Coconut source)
                effect_ = _coconut_sentinel  #134 (line in Coconut source)
                action = _coconut_sentinel  #134 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Effect):  #134 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_case_match_to_0  #134 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Effect, 'Effect', 1)  #134 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #134 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_4[0]  #134 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_case_match_check_0:  #134 (line in Coconut source)
                effect_ = _coconut_match_set_name_effect_  #134 (line in Coconut source)
                action = _coconut_match_set_name_action  #134 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #134 (line in Coconut source)
                return effect_ if conts == () else Effect(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), action))  #135 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Delay) or _coconut.isinstance(_coconut_case_match_to_0, _After) or _coconut.isinstance(_coconut_case_match_to_0, Return) or _coconut.isinstance(_coconut_case_match_to_0, Step) or _coconut.isinstance(_coconut_case_match_to_0, Effect):  #125 (line in Coconut source)
                    _coconut.match_already_handled()  #125 (line in Coconut source)
                else:  #125 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #125 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #125 (line in Coconut source)
        return None  #117 (line in Coconut source)
_coconut_recursive_func_0 = expose  #117 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expose)  #117 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def _continue(done: Return[T.Any, T.Any], result: T.Any, conts: T.Any) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #138 (line in Coconut source)
        """A stream that begins when another is done."""  #138 (line in Coconut source)

        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 0:  #143 (line in Coconut source)
            return done  #143 (line in Coconut source)
        _coconut_case_item_0 = conts  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #144 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #144 (line in Coconut source)
            _coconut_case_item_1 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, tuple)  #147 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #144 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #144 (line in Coconut source)
            _coconut_case_item_2 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #144 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 0  #144 (line in Coconut source)
            _coconut_case_cont_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
            _coconut_case_rest_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
            return _continue(done, result, (_coconut_case_cont_0, _coconut_case_rest_0))  #148 (line in Coconut source)
        _coconut_case_item_3 = conts  #149 (line in Coconut source)
        if _coconut.bool():  #149 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #149 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #149 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, tuple)  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #149 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #149 (line in Coconut source)
            _coconut_case_cont_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
            more = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
            _coconut_case_rest_1 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #149 (line in Coconut source)
            return _continue(done, result, (_coconut_case_cont_1, (more, _coconut_case_rest_1)))  #153 (line in Coconut source)
        if _coconut.isinstance(conts, _coconut.abc.Sequence) and not _coconut.isinstance(conts, (_coconut.str, _coconut.bytes)) and _coconut.len(conts) == 2:  #154 (line in Coconut source)
            _coconut_case_cont_2 = _coconut_sentinel  #154 (line in Coconut source)
            _coconut_case_rest_2 = conts[1]  # pyright: ignore[reportGeneralTypeIssues]  #154 (line in Coconut source)
            return expose(_coconut_case_cont_2(result), _coconut_case_rest_2)  #154 (line in Coconut source)


        raise _coconut.NotImplementedError  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('3 done, result, conts', {"done": 'Return[T.Any, T.Any]', "result": 'T.Any', "conts": 'T.Any', "return": '_coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]'})  #139 (line in Coconut source)
    def _continue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """A stream that begins when another is done."""  #138 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #138 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #138 (line in Coconut source)
        while True:  #138 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #138 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
            if not _coconut_match_check_0:  #143 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #143 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #143 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #143 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_0 = True  #143 (line in Coconut source)
                if _coconut_match_check_0:  #143 (line in Coconut source)
                    done = _coconut_match_set_name_done  #143 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #143 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #143 (line in Coconut source)

                    return done  #143 (line in Coconut source)

            if not _coconut_match_check_0:  #144 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #144 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #144 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #144 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (  #144 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_6[0], tuple)):  #147 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #144 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #144 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_7[0]  #144 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #144 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #144 (line in Coconut source)
                                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                                    _coconut_match_check_0 = True  #144 (line in Coconut source)
                if _coconut_match_check_0:  #144 (line in Coconut source)
                    done = _coconut_match_set_name_done  #144 (line in Coconut source)
                    result = _coconut_match_set_name_result  #144 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #144 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #144 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #144 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)

                    try:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #148 (line in Coconut source)
                    except _coconut.NameError:  #148 (line in Coconut source)
                        _coconut_tre_check_0 = False  #148 (line in Coconut source)
                    if _coconut_tre_check_0:  #148 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, rest))  #144 (line in Coconut source)
                        continue  #144 (line in Coconut source)
                    else:  #148 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, rest))  #148 (line in Coconut source)


            if not _coconut_match_check_0:  #149 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #149 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #149 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #149 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #149 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and (  #149 (line in Coconut source)
                        (isinstance)(_coconut_match_temp_9[0], tuple)):  #152 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #149 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #149 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_10[0]  #149 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_10[1]  #149 (line in Coconut source)
                            if not _coconut_match_kwargs:  #149 (line in Coconut source)
                                _coconut_match_check_0 = True  #149 (line in Coconut source)
                if _coconut_match_check_0:  #149 (line in Coconut source)
                    done = _coconut_match_set_name_done  #149 (line in Coconut source)
                    result = _coconut_match_set_name_result  #149 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #149 (line in Coconut source)
                    more = _coconut_match_set_name_more  #149 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #149 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #149 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)

                    try:  #153 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #153 (line in Coconut source)
                    except _coconut.NameError:  #153 (line in Coconut source)
                        _coconut_tre_check_0 = False  #153 (line in Coconut source)
                    if _coconut_tre_check_0:  #153 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, (more, rest)))  #149 (line in Coconut source)
                        continue  #149 (line in Coconut source)
                    else:  #153 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, (more, rest)))  #153 (line in Coconut source)


            if not _coconut_match_check_0:  #154 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("result" not in _coconut_match_kwargs):  #154 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #154 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #154 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #154 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_11[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_0 = True  #154 (line in Coconut source)
                if _coconut_match_check_0:  #154 (line in Coconut source)
                    result = _coconut_match_set_name_result  #154 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #154 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #154 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #154 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)

                    return _coconut_tail_call_of(expose)(cont(result), rest)  #154 (line in Coconut source)



            if _coconut_match_check_0 is False:  #138 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _continue:', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)
            return None  #138 (line in Coconut source)

    _coconut_recursive_func_1 = _continue  #138 (line in Coconut source)



if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _changed(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any], _Any], on_effect: _coconut.typing.Callable[[T.Any], _Any], stream: _Any) -> _Any:  #157 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #164 (line in Coconut source)
            layer = stream.layer  #164 (line in Coconut source)
            return on_step(fmap(rec, layer))  #164 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #165 (line in Coconut source)
            action = stream.action  #165 (line in Coconut source)
            return on_effect(action)  #165 (line in Coconut source)
        return stream  #166 (line in Coconut source)


else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 rec, on_step, on_effect, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any], _Any]', "on_effect": '_coconut.typing.Callable[[T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #158 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        if not _coconut_match_check_1:  #164 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("rec" not in _coconut_match_kwargs) and ("on_step" not in _coconut_match_kwargs):  #164 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #164 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #164 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Step):  #164 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Step, 'Step', 1)  #164 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_13[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_1 = True  #164 (line in Coconut source)
            if _coconut_match_check_1:  #164 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #164 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #164 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #164 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(fmap(rec, layer))  #164 (line in Coconut source)

        if not _coconut_match_check_1:  #165 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_effect" not in _coconut_match_kwargs):  #165 (line in Coconut source)
                _coconut_match_set_name_on_effect = _coconut_match_args[2]  #165 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Effect):  #165 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Effect, 'Effect', 1)  #165 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_15[0]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_1 = True  #165 (line in Coconut source)
            if _coconut_match_check_1:  #165 (line in Coconut source)
                on_effect = _coconut_match_set_name_on_effect  #165 (line in Coconut source)
                action = _coconut_match_set_name_action  #165 (line in Coconut source)

                return _coconut_tail_call_of(on_effect)(action)  #165 (line in Coconut source)

        if not _coconut_match_check_1:  #166 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("stream" in _coconut_match_kwargs)):  #166 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("stream")  #166 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_temp_16  #166 (line in Coconut source)
                if not _coconut_match_kwargs:  #166 (line in Coconut source)
                    _coconut_match_check_1 = True  #166 (line in Coconut source)
            if _coconut_match_check_1:  #166 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #166 (line in Coconut source)

                return stream  #166 (line in Coconut source)



        if _coconut_match_check_1 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




def through(  #169 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], T.Any],  #170 (line in Coconut source)
    on_step: _coconut.typing.Callable[[T.Any], T.Any],  #171 (line in Coconut source)
    stream: T.Any,  #172 (line in Coconut source)
    on_effect: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], T.Any])]=None  #173 (line in Coconut source)
    ) -> _Any:  #174 (line in Coconut source)
    """
    A stream made from the first part of another, and rec (usually the
    function that's calling this) of the rest: on_step gets a step whose rest
    has already been through rec, and on_effect an action whose rest hasn't.
    """  #179 (line in Coconut source)
    return Delay(  #180 (line in Coconut source)
        lambda: _changed(  #181 (line in Coconut source)
            rec, on_step, ((lambda m: Effect(fmap(rec, m))) if on_effect is None else on_effect), expose(stream)))  #182 (line in Coconut source)


# Constructing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #169 (line in Coconut source)


def effect(m: T.Any) -> _Any:  #190 (line in Coconut source)
    """
    effect :: (Monad m, Functor f) => m (Stream f m r) -> Stream f m r
    -- a stream that an action results in
    """  #194 (line in Coconut source)
    return Effect(m)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effect)  #190 (line in Coconut source)


def wrap(layer: T.Any) -> _Any:  #198 (line in Coconut source)
    """
    wrap :: (Monad m, Functor f) => f (Stream f m r) -> Stream f m r
    -- a step, given with the stream that comes after it
    """  #202 (line in Coconut source)
    return Step(layer)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #198 (line in Coconut source)


def yields(layer: T.Any) -> _Any:  #206 (line in Coconut source)
    """
    yields :: (Monad m, Functor f) => f r -> Stream f m r
    -- one step
    """  #210 (line in Coconut source)
    return Step(fmap(Return, layer))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yields)  #206 (line in Coconut source)


def unfold(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #214 (line in Coconut source)
    """
    unfold :: (Monad m, Functor f) => (s -> m (Either r (f s))) -> s -> Stream f m r
    """  #217 (line in Coconut source)
    return Delay(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #214 (line in Coconut source)


if TYPE_CHECKING:  #221 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #221 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #221 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #221 (line in Coconut source)
                pass  #221 (line in Coconut source)
            else:  #221 (line in Coconut source)
                _coconut.match_must_be_total(result)  #221 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #223 (line in Coconut source)
            r = _coconut.fields_of(Left)(result)[0]  #223 (line in Coconut source)
            return Return(r)  #223 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #224 (line in Coconut source)
            layer = _coconut.fields_of(Right)(result)[0]  #224 (line in Coconut source)
            return Step(fmap(_coconut_partial(unfold, func), layer))  #224 (line in Coconut source)


        raise _coconut.NotImplementedError  #221 (line in Coconut source)
else:  #221 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #221 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #221 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #221 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #221 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #221 (line in Coconut source)
        if not _coconut_match_check_2:  #223 (line in Coconut source)
            if _coconut_match_args_len == 2:  #223 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #223 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #223 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #223 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #223 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_18[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_2 = True  #223 (line in Coconut source)
            if _coconut_match_check_2:  #223 (line in Coconut source)
                r = _coconut_match_set_name_r  #223 (line in Coconut source)

                return Return(r)  #223 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #224 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Right):  #224 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_20[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                func = _coconut_match_set_name_func  #224 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #224 (line in Coconut source)

                return Step(fmap(_coconut_partial(unfold, func), layer))  #224 (line in Coconut source)



        if _coconut_match_check_2 is False:  #221 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded:', _coconut_match_args, _coconut_match_kwargs)  #221 (line in Coconut source)




def repeats(layer: T.Any) -> _Any:  #227 (line in Coconut source)
    """
    repeats :: (Monad m, Functor f) => f () -> Stream f m r
    -- the same step forever
    """  #231 (line in Coconut source)
    return Delay(lambda: Step(fmap(lambda _: repeats(layer), layer)))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeats)  #227 (line in Coconut source)


def repeatsM(m: T.Any) -> _Any:  #235 (line in Coconut source)
    """
    repeatsM :: (Monad m, Functor f) => m (f ()) -> Stream f m r
    -- the steps that an action results in, running it again and again
    """  #239 (line in Coconut source)
    return Delay(lambda: Effect(fmap(lambda layer: Step(fmap(lambda _: repeatsM(m), layer)), m)))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatsM)  #235 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def replicates(n: int, layer: T.Any) -> _Any:  #243 (line in Coconut source)
    """
    replicates :: (Monad m, Functor f) => Int -> f () -> Stream f m ()
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeats(layer))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicates)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def cycles(stream: T.Any) -> _Any:  #250 (line in Coconut source)
    """
    cycles :: (Monad m, Functor f) => Stream f m () -> Stream f m r
    -- a stream, again and again
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asStream(stream), (lambda _: cycles(stream)))  #255 (line in Coconut source)


#: never :: (Monad m, Applicative f) => Stream f m r
#: -- empty steps, forever
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycles)  #250 (line in Coconut source)


never: _Any = Delay(lambda: Step(pure(never)))  #260 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #260 (line in Coconut source)


def delays(seconds: float) -> _Any:  #263 (line in Coconut source)
    """
    delays :: (MonadIO m, Applicative f) => Double -> Stream f m r
    -- empty steps, a while apart
    """  #267 (line in Coconut source)
    return Delay(  #268 (line in Coconut source)
        lambda: Effect(  #269 (line in Coconut source)
            fmap(  #270 (line in Coconut source)
                lambda _: Step(pure(delays(seconds))),  #271 (line in Coconut source)
                liftIO(threadDelay(int(seconds * 10**6))))))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delays)  #263 (line in Coconut source)


def untilJust(m: T.Any) -> _Any:  #278 (line in Coconut source)
    """
    untilJust :: (Monad m, Applicative f) => m (Maybe r) -> Stream f m r
    -- runs an action until it results in a Just, with an empty step after
    --  each time that it doesn't
    """  #283 (line in Coconut source)
    return Delay(  #284 (line in Coconut source)
        lambda: Effect(  #285 (line in Coconut source)
            fmap(  #286 (line in Coconut source)
                lambda found: Return(found.x) if (isinstance)(found, Just) else Step(  #287 (line in Coconut source)
                    pure(untilJust(m))),  #288 (line in Coconut source)
                m)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #278 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def streamBuild(phi: _coconut.typing.Callable[[T.Any, T.Any, T.Any], _Any]) -> _Any:  #296 (line in Coconut source)
    """
    streamBuild :: (forall b. (r -> b) -> (m b -> b) -> (f b -> b) -> b) -> Stream f m r
    -- phi is given Return, Effect, and Step
    """  #300 (line in Coconut source)
    return _coconut_tail_call_of(phi)(Return, Effect, Step)  #301 (line in Coconut source)


# Eliminating them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamBuild)  #296 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def inspect(stream: T.Any) -> T.Any:  #307 (line in Coconut source)
    """
    inspect :: Monad m => Stream f m r -> m (Either r (f (Stream f m r)))
    -- runs a stream until its first step, or its result
    """  #311 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #312 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #313 (line in Coconut source)
    if TYPE_CHECKING:  #313 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #313 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #313 (line in Coconut source)
        r = _coconut_sentinel  #313 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return):  #313 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_1, Return, 'Return', 1)  #313 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #313 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_21[0]  #313 (line in Coconut source)
            _coconut_case_match_check_1 = True  #313 (line in Coconut source)
    if _coconut_case_match_check_1:  #313 (line in Coconut source)
        r = _coconut_match_set_name_r  #313 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #313 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(r))  #314 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #315 (line in Coconut source)
        if TYPE_CHECKING:  #315 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #315 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #315 (line in Coconut source)
            layer = _coconut_sentinel  #315 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step):  #315 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_1, Step, 'Step', 1)  #315 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #315 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_22[0]  #315 (line in Coconut source)
                _coconut_case_match_check_1 = True  #315 (line in Coconut source)
        if _coconut_case_match_check_1:  #315 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #315 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #315 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Right(layer))  #316 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #317 (line in Coconut source)
        if TYPE_CHECKING:  #317 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #317 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #317 (line in Coconut source)
            m = _coconut_sentinel  #317 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect):  #317 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  #317 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #317 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23[0]  #317 (line in Coconut source)
                _coconut_case_match_check_1 = True  #317 (line in Coconut source)
        if _coconut_case_match_check_1:  #317 (line in Coconut source)
            m = _coconut_match_set_name_m  #317 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #317 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, inspect)  #318 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #312 (line in Coconut source)
        if TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #312 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Return) or _coconut.isinstance(_coconut_case_match_to_1, Step) or _coconut.isinstance(_coconut_case_match_to_1, Effect):  #312 (line in Coconut source)
                _coconut.match_already_handled()  #312 (line in Coconut source)
            else:  #312 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #312 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #312 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspect)  #307 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def destroy(  #321 (line in Coconut source)
    stream: T.Any,  #322 (line in Coconut source)
    construct: _coconut.typing.Callable[[T.Any], T.Any],  #323 (line in Coconut source)
    the_effect: _coconut.typing.Callable[[T.Any], T.Any],  #324 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any]  #325 (line in Coconut source)
    ) -> T.Any:  #326 (line in Coconut source)
    """
    destroy :: (Functor f, Monad m) => Stream f m r -> (f b -> b) -> (m b -> b) -> (r -> b) -> b
    -- replaces a stream's constructors
    """  #330 (line in Coconut source)
    rec = _coconut_complex_partial(destroy, {1: construct, 2: the_effect, 3: done}, 4, ())  #331 (line in Coconut source)
    _coconut_case_match_to_2 = expose(stream)  #332 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #333 (line in Coconut source)
    if TYPE_CHECKING:  #333 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #333 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #333 (line in Coconut source)
        r = _coconut_sentinel  #333 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Return):  #333 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_2, Return, 'Return', 1)  #333 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #333 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_24[0]  #333 (line in Coconut source)
            _coconut_case_match_check_2 = True  #333 (line in Coconut source)
    if _coconut_case_match_check_2:  #333 (line in Coconut source)
        r = _coconut_match_set_name_r  #333 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #333 (line in Coconut source)
        return _coconut_tail_call_of(done)(r)  #334 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING:  #335 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #335 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #335 (line in Coconut source)
            layer = _coconut_sentinel  #335 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Step):  #335 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_2, Step, 'Step', 1)  #335 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #335 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_25[0]  #335 (line in Coconut source)
                _coconut_case_match_check_2 = True  #335 (line in Coconut source)
        if _coconut_case_match_check_2:  #335 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #335 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #335 (line in Coconut source)
            return _coconut_tail_call_of(construct)(fmap(rec, layer))  #336 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #337 (line in Coconut source)
        if TYPE_CHECKING:  #337 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #337 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #337 (line in Coconut source)
            m = _coconut_sentinel  #337 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Effect):  #337 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  #337 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #337 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_26[0]  #337 (line in Coconut source)
                _coconut_case_match_check_2 = True  #337 (line in Coconut source)
        if _coconut_case_match_check_2:  #337 (line in Coconut source)
            m = _coconut_match_set_name_m  #337 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #337 (line in Coconut source)
            return _coconut_tail_call_of(the_effect)(fmap(rec, m))  #338 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #332 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Return) or _coconut.isinstance(_coconut_case_match_to_2, Step) or _coconut.isinstance(_coconut_case_match_to_2, Effect):  #332 (line in Coconut source)
                _coconut.match_already_handled()  #332 (line in Coconut source)
            else:  #332 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #332 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroy)  #321 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def streamFold(  #341 (line in Coconut source)
    done: _coconut.typing.Callable[[T.Any], T.Any],  #342 (line in Coconut source)
    the_effect: _coconut.typing.Callable[[T.Any], T.Any],  #343 (line in Coconut source)
    construct: _coconut.typing.Callable[[T.Any], T.Any],  #344 (line in Coconut source)
    stream: T.Any  #345 (line in Coconut source)
    ) -> T.Any:  #346 (line in Coconut source)
    """
    streamFold :: (Functor f, Monad m) => (r -> b) -> (m b -> b) -> (f b -> b) -> Stream f m r -> b
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(destroy)(stream, construct, the_effect, done)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFold)  #341 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def iterT(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #353 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> Stream f m a -> m a
    """  #356 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #357 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #358 (line in Coconut source)
    if TYPE_CHECKING:  #358 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #358 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #358 (line in Coconut source)
        r = _coconut_sentinel  #358 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return):  #358 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_3, Return, 'Return', 1)  #358 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #358 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_27[0]  #358 (line in Coconut source)
            _coconut_case_match_check_3 = True  #358 (line in Coconut source)
    if _coconut_case_match_check_3:  #358 (line in Coconut source)
        r = _coconut_match_set_name_r  #358 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #358 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #359 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #360 (line in Coconut source)
        if TYPE_CHECKING:  #360 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #360 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #360 (line in Coconut source)
            layer = _coconut_sentinel  #360 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step):  #360 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_3, Step, 'Step', 1)  #360 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #360 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_28[0]  #360 (line in Coconut source)
                _coconut_case_match_check_3 = True  #360 (line in Coconut source)
        if _coconut_case_match_check_3:  #360 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #360 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #360 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterT, func), layer))  #361 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #362 (line in Coconut source)
        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #362 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #362 (line in Coconut source)
            m = _coconut_sentinel  #362 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect):  #362 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  #362 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #362 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29[0]  #362 (line in Coconut source)
                _coconut_case_match_check_3 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_3:  #362 (line in Coconut source)
            m = _coconut_match_set_name_m  #362 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #362 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(iterT, func))  #363 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #357 (line in Coconut source)
        if TYPE_CHECKING:  #357 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #357 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Return) or _coconut.isinstance(_coconut_case_match_to_3, Step) or _coconut.isinstance(_coconut_case_match_to_3, Effect):  #357 (line in Coconut source)
                _coconut.match_already_handled()  #357 (line in Coconut source)
            else:  #357 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #357 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #353 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def iterTM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #366 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> Stream f m a -> t m a
    """  #369 (line in Coconut source)
    _coconut_case_match_to_4 = expose(stream)  #370 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #371 (line in Coconut source)
    if TYPE_CHECKING:  #371 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #371 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #371 (line in Coconut source)
        r = _coconut_sentinel  #371 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Return):  #371 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_4, Return, 'Return', 1)  #371 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #371 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_30[0]  #371 (line in Coconut source)
            _coconut_case_match_check_4 = True  #371 (line in Coconut source)
    if _coconut_case_match_check_4:  #371 (line in Coconut source)
        r = _coconut_match_set_name_r  #371 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #371 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #372 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #373 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #373 (line in Coconut source)
            layer = _coconut_sentinel  #373 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Step):  #373 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_4, Step, 'Step', 1)  #373 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #373 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_31[0]  #373 (line in Coconut source)
                _coconut_case_match_check_4 = True  #373 (line in Coconut source)
        if _coconut_case_match_check_4:  #373 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #373 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #373 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterTM, func), layer))  #374 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #375 (line in Coconut source)
        if TYPE_CHECKING:  #375 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #375 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #375 (line in Coconut source)
            m = _coconut_sentinel  #375 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Effect):  #375 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  #375 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #375 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_32[0]  #375 (line in Coconut source)
                _coconut_case_match_check_4 = True  #375 (line in Coconut source)
        if _coconut_case_match_check_4:  #375 (line in Coconut source)
            m = _coconut_match_set_name_m  #375 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #375 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(lift(m), _coconut_partial(iterTM, func))  #376 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #370 (line in Coconut source)
        if TYPE_CHECKING:  #370 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #370 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Return) or _coconut.isinstance(_coconut_case_match_to_4, Step) or _coconut.isinstance(_coconut_case_match_to_4, Effect):  #370 (line in Coconut source)
                _coconut.match_already_handled()  #370 (line in Coconut source)
            else:  #370 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #370 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #370 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #366 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def run(stream: T.Any) -> T.Any:  #379 (line in Coconut source)
    """
    run :: Monad m => Stream m m r -> m r
    -- runs a stream whose steps are actions too
    """  #383 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #384 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #385 (line in Coconut source)
    if TYPE_CHECKING:  #385 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #385 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #385 (line in Coconut source)
        r = _coconut_sentinel  #385 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return):  #385 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_5, Return, 'Return', 1)  #385 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #385 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_33[0]  #385 (line in Coconut source)
            _coconut_case_match_check_5 = True  #385 (line in Coconut source)
    if _coconut_case_match_check_5:  #385 (line in Coconut source)
        r = _coconut_match_set_name_r  #385 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #385 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #386 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #387 (line in Coconut source)
        if TYPE_CHECKING:  #387 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #387 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #387 (line in Coconut source)
            m = _coconut_sentinel  #387 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step):  #387 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_5, Step, 'Step', 1)  #387 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #387 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_34[0]  #387 (line in Coconut source)
                _coconut_case_match_check_5 = True  #387 (line in Coconut source)
        if _coconut_case_match_check_5:  #387 (line in Coconut source)
            m = _coconut_match_set_name_m  #387 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #387 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #388 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #389 (line in Coconut source)
        if TYPE_CHECKING:  #389 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #389 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #389 (line in Coconut source)
            m = _coconut_sentinel  #389 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect):  #389 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  #389 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #389 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_35[0]  #389 (line in Coconut source)
                _coconut_case_match_check_5 = True  #389 (line in Coconut source)
        if _coconut_case_match_check_5:  #389 (line in Coconut source)
            m = _coconut_match_set_name_m  #389 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #389 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #390 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #384 (line in Coconut source)
        if TYPE_CHECKING:  #384 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #384 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Return) or _coconut.isinstance(_coconut_case_match_to_5, Step) or _coconut.isinstance(_coconut_case_match_to_5, Effect):  #384 (line in Coconut source)
                _coconut.match_already_handled()  #384 (line in Coconut source)
            else:  #384 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #384 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #384 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #379 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def mapsM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #393 (line in Coconut source)
    """
    mapsM_ :: (Functor f, Monad m) => (forall x. f x -> m x) -> Stream f m r -> m r
    -- runs an action for each step
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(run)(maps(func, stream))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM_)  #393 (line in Coconut source)


def concats(stream: T.Any) -> _Any:  #401 (line in Coconut source)
    """
    concats :: (Monad m, Functor f) => Stream (Stream f m) m r -> Stream f m r
    -- joins a stream of streams
    """  #405 (line in Coconut source)
    return Delay(lambda: _concats(expose(stream)))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concats)  #401 (line in Coconut source)


if TYPE_CHECKING:  #409 (line in Coconut source)
    @_coconut_tco  #409 (line in Coconut source)
    def _concats(stream: _Any) -> _Any:  #409 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #411 (line in Coconut source)
            inner = stream.layer  #411 (line in Coconut source)
            return (bind)(asStream(inner), concats)  #411 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #412 (line in Coconut source)
            m = stream.action  #412 (line in Coconut source)
            return Effect(fmap(concats, m))  #412 (line in Coconut source)
        done = stream  #413 (line in Coconut source)
        return done  #413 (line in Coconut source)


else:  #409 (line in Coconut source)
    @_coconut_tco  #409 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #410 (line in Coconut source)
    def _concats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #409 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #409 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #409 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #409 (line in Coconut source)
        if not _coconut_match_check_3:  #411 (line in Coconut source)
            if _coconut_match_args_len == 1:  #411 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #411 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step):  #411 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Step, 'Step', 1)  #411 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #411 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[0]  #411 (line in Coconut source)
                        if not _coconut_match_kwargs:  #411 (line in Coconut source)
                            _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #411 (line in Coconut source)

                return _coconut_tail_call_of((bind))(asStream(inner), concats)  #411 (line in Coconut source)

        if not _coconut_match_check_3:  #412 (line in Coconut source)
            if _coconut_match_args_len == 1:  #412 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #412 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Effect):  #412 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, Effect, 'Effect', 1)  #412 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #412 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_39[0]  #412 (line in Coconut source)
                        if not _coconut_match_kwargs:  #412 (line in Coconut source)
                            _coconut_match_check_3 = True  #412 (line in Coconut source)
            if _coconut_match_check_3:  #412 (line in Coconut source)
                m = _coconut_match_set_name_m  #412 (line in Coconut source)

                return Effect(fmap(concats, m))  #412 (line in Coconut source)

        if not _coconut_match_check_3:  #413 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #413 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #413 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_40  #413 (line in Coconut source)
                if not _coconut_match_kwargs:  #413 (line in Coconut source)
                    _coconut_match_check_3 = True  #413 (line in Coconut source)
            if _coconut_match_check_3:  #413 (line in Coconut source)
                done = _coconut_match_set_name_done  #413 (line in Coconut source)

                return done  #413 (line in Coconut source)



        if _coconut_match_check_3 is False:  #409 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _concats:', _coconut_match_args, _coconut_match_kwargs)  #409 (line in Coconut source)




@_coconut_tco  #416 (line in Coconut source)
def intercalates(sep: T.Any, stream: T.Any) -> T.Any:  #416 (line in Coconut source)
    """
    intercalates :: (Monad m, Monad (t m), MonadTrans t) => t m x -> Stream (t m) m r -> t m r
    -- concats, with a stream (or an action of another transformer) between
    --  each and the next
    """  #421 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #422 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #423 (line in Coconut source)
    if TYPE_CHECKING:  #423 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #423 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #423 (line in Coconut source)
        r = _coconut_sentinel  #423 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return):  #423 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_6, Return, 'Return', 1)  #423 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #423 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_41[0]  #423 (line in Coconut source)
            _coconut_case_match_check_6 = True  #423 (line in Coconut source)
    if _coconut_case_match_check_6:  #423 (line in Coconut source)
        r = _coconut_match_set_name_r  #423 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #423 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #424 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #425 (line in Coconut source)
        if TYPE_CHECKING:  #425 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #425 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #425 (line in Coconut source)
            inner = _coconut_sentinel  #425 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step):  #425 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_6, Step, 'Step', 1)  #425 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #425 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_42[0]  #425 (line in Coconut source)
                _coconut_case_match_check_6 = True  #425 (line in Coconut source)
        if _coconut_case_match_check_6:  #425 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #425 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #425 (line in Coconut source)
            return _coconut_tail_call_of((bind))(inner, _coconut_partial(_intercalate_rest, sep))  #426 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #427 (line in Coconut source)
        if TYPE_CHECKING:  #427 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #427 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #427 (line in Coconut source)
            m = _coconut_sentinel  #427 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect):  #427 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  #427 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #427 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_43[0]  #427 (line in Coconut source)
                _coconut_case_match_check_6 = True  #427 (line in Coconut source)
        if _coconut_case_match_check_6:  #427 (line in Coconut source)
            m = _coconut_match_set_name_m  #427 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #427 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(intercalates, sep))  #428 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #422 (line in Coconut source)
        if TYPE_CHECKING:  #422 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #422 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Return) or _coconut.isinstance(_coconut_case_match_to_6, Step) or _coconut.isinstance(_coconut_case_match_to_6, Effect):  #422 (line in Coconut source)
                _coconut.match_already_handled()  #422 (line in Coconut source)
            else:  #422 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #422 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #422 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalates)  #416 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def _intercalate_rest(sep: T.Any, stream: T.Any) -> T.Any:  #431 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #432 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #433 (line in Coconut source)
    if TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #433 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #433 (line in Coconut source)
        r = _coconut_sentinel  #433 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return):  #433 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_7, Return, 'Return', 1)  #433 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #433 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #433 (line in Coconut source)
            _coconut_case_match_check_7 = True  #433 (line in Coconut source)
    if _coconut_case_match_check_7:  #433 (line in Coconut source)
        r = _coconut_match_set_name_r  #433 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #433 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #434 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #435 (line in Coconut source)
        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #435 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #435 (line in Coconut source)
            inner = _coconut_sentinel  #435 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step):  #435 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_7, Step, 'Step', 1)  #435 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #435 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #435 (line in Coconut source)
                _coconut_case_match_check_7 = True  #435 (line in Coconut source)
        if _coconut_case_match_check_7:  #435 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #435 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #435 (line in Coconut source)
            return _coconut_tail_call_of((bind))(((bind)(sep, (lambda _: inner))), _coconut_partial(_intercalate_rest, sep))  #436 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #437 (line in Coconut source)
        if TYPE_CHECKING:  #437 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #437 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #437 (line in Coconut source)
            m = _coconut_sentinel  #437 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect):  #437 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  #437 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #437 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_46[0]  #437 (line in Coconut source)
                _coconut_case_match_check_7 = True  #437 (line in Coconut source)
        if _coconut_case_match_check_7:  #437 (line in Coconut source)
            m = _coconut_match_set_name_m  #437 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #437 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(_intercalate_rest, sep))  #438 (line in Coconut source)


# Transforming them:


    if _coconut_case_match_check_7 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #432 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Return) or _coconut.isinstance(_coconut_case_match_to_7, Step) or _coconut.isinstance(_coconut_case_match_to_7, Effect):  #432 (line in Coconut source)
                _coconut.match_already_handled()  #432 (line in Coconut source)
            else:  #432 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #432 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #432 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_intercalate_rest)  #431 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def maps(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #444 (line in Coconut source)
    """
    maps :: (Monad m, Functor f) => (forall x. f x -> g x) -> Stream f m r -> Stream g m r
    -- changes each step
    """  #448 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(maps, phi), _coconut_base_compose(phi, (Step, 0, False)), stream)  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maps)  #444 (line in Coconut source)


@_coconut_tco  #452 (line in Coconut source)
def mapsM(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #452 (line in Coconut source)
    """
    mapsM :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
    -- changes each step with an action
    """  #456 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(mapsM, phi), lambda layer: Effect(fmap(Step, phi(layer))), stream)  #457 (line in Coconut source)


#: mapped :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM)  #452 (line in Coconut source)


mapped = mapsM  #461 (line in Coconut source)

# (these only differ from the ones above in which functor they need to be able to map over)
mapsPost = maps  #464 (line in Coconut source)
mapsMPost = mapsM  #465 (line in Coconut source)
mappedPost = mapsM  #466 (line in Coconut source)
hoistUnexposed = hoist  #467 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def _embed(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #470 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(_embed, func), Step, stream, lambda m: (bind)(func(m), _coconut_partial(_embed, func)))  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embed)  #470 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def decompose(stream: T.Any) -> _Any:  #474 (line in Coconut source)
    """
    decompose :: (Monad m, Functor f) => Stream (Compose m f) m r -> Stream f m r
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(mapsM)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), stream)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompose)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def distribute(stream: T.Any) -> T.Any:  #481 (line in Coconut source)
    """
    distribute :: (Monad m, Functor f, MonadTrans t, MFunctor t, Monad (t (Stream f m))) => Stream f (t m) r -> t (Stream f m) r
    -- moves the stream inside of the transformer that its actions are in
    """  #485 (line in Coconut source)
    _coconut_case_match_to_8 = expose(stream)  #486 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #487 (line in Coconut source)
    if TYPE_CHECKING:  #487 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #487 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #487 (line in Coconut source)
        r = _coconut_sentinel  #487 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Return):  #487 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_8, Return, 'Return', 1)  #487 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #487 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #487 (line in Coconut source)
            _coconut_case_match_check_8 = True  #487 (line in Coconut source)
    if _coconut_case_match_check_8:  #487 (line in Coconut source)
        r = _coconut_match_set_name_r  #487 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #487 (line in Coconut source)
        return _coconut_tail_call_of(lift)(Return(r))  #488 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #489 (line in Coconut source)
        if TYPE_CHECKING:  #489 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #489 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #489 (line in Coconut source)
            layer = _coconut_sentinel  #489 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Step):  #489 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_8, Step, 'Step', 1)  #489 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #489 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_48[0]  #489 (line in Coconut source)
                _coconut_case_match_check_8 = True  #489 (line in Coconut source)
        if _coconut_case_match_check_8:  #489 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #489 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #489 (line in Coconut source)
            return _coconut_tail_call_of(join)(lift(Step(fmap(_coconut_base_compose(distribute, (Return, 0, False)), layer))))  #490 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #491 (line in Coconut source)
        if TYPE_CHECKING:  #491 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #491 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #491 (line in Coconut source)
            m = _coconut_sentinel  #491 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Effect):  #491 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  #491 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #491 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_49[0]  #491 (line in Coconut source)
                _coconut_case_match_check_8 = True  #491 (line in Coconut source)
        if _coconut_case_match_check_8:  #491 (line in Coconut source)
            m = _coconut_match_set_name_m  #491 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #491 (line in Coconut source)
            return _coconut_tail_call_of((bind))(hoist(lift, m), distribute)  #492 (line in Coconut source)


# Splitting them:


    if _coconut_case_match_check_8 is False:  #486 (line in Coconut source)
        if TYPE_CHECKING:  #486 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #486 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Return) or _coconut.isinstance(_coconut_case_match_to_8, Step) or _coconut.isinstance(_coconut_case_match_to_8, Effect):  #486 (line in Coconut source)
                _coconut.match_already_handled()  #486 (line in Coconut source)
            else:  #486 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #486 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #486 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distribute)  #481 (line in Coconut source)


def splitsAt(n: int, stream: T.Any) -> _Any:  #498 (line in Coconut source)
    """
    splitsAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
    -- the first n steps, resulting in the rest
    """  #502 (line in Coconut source)
    return Return(asStream(stream)) if n <= 0 else Delay(lambda: _splits_at(n, expose(stream)))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitsAt)  #498 (line in Coconut source)


if TYPE_CHECKING:  #506 (line in Coconut source)
    def _splits_at(n: int, stream: _Any) -> _Any:  #506 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #508 (line in Coconut source)
            layer = stream.layer  #508 (line in Coconut source)
            return Step(fmap(_coconut_partial(splitsAt, n - 1), layer))  #508 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #509 (line in Coconut source)
            m = stream.action  #509 (line in Coconut source)
            return Effect(fmap(_coconut_partial(splitsAt, n), m))  #509 (line in Coconut source)
        done = stream  #510 (line in Coconut source)
        return Return(done)  #510 (line in Coconut source)


else:  #506 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #506 (line in Coconut source)
    def _splits_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #506 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #506 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #506 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #506 (line in Coconut source)
        if not _coconut_match_check_4:  #508 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #508 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #508 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #508 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Step):  #508 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, Step, 'Step', 1)  #508 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #508 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_51[0]  #508 (line in Coconut source)
                        if not _coconut_match_kwargs:  #508 (line in Coconut source)
                            _coconut_match_check_4 = True  #508 (line in Coconut source)
            if _coconut_match_check_4:  #508 (line in Coconut source)
                n = _coconut_match_set_name_n  #508 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #508 (line in Coconut source)

                return Step(fmap(_coconut_partial(splitsAt, n - 1), layer))  #508 (line in Coconut source)

        if not _coconut_match_check_4:  #509 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #509 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #509 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #509 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Effect):  #509 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Effect, 'Effect', 1)  #509 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #509 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_53[0]  #509 (line in Coconut source)
                        if not _coconut_match_kwargs:  #509 (line in Coconut source)
                            _coconut_match_check_4 = True  #509 (line in Coconut source)
            if _coconut_match_check_4:  #509 (line in Coconut source)
                n = _coconut_match_set_name_n  #509 (line in Coconut source)
                m = _coconut_match_set_name_m  #509 (line in Coconut source)

                return Effect(fmap(_coconut_partial(splitsAt, n), m))  #509 (line in Coconut source)

        if not _coconut_match_check_4:  #510 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #510 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #510 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_54  #510 (line in Coconut source)
                if not _coconut_match_kwargs:  #510 (line in Coconut source)
                    _coconut_match_check_4 = True  #510 (line in Coconut source)
            if _coconut_match_check_4:  #510 (line in Coconut source)
                done = _coconut_match_set_name_done  #510 (line in Coconut source)

                return Return(done)  #510 (line in Coconut source)



        if _coconut_match_check_4 is False:  #506 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _splits_at:', _coconut_match_args, _coconut_match_kwargs)  #506 (line in Coconut source)




@_coconut_tco  #513 (line in Coconut source)
def takes(n: int, stream: T.Any) -> _Any:  #513 (line in Coconut source)
    """
    takes :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), splitsAt(n, stream))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes)  #513 (line in Coconut source)


def chunksOf(n: int, stream: T.Any) -> _Any:  #520 (line in Coconut source)
    """
    chunksOf :: (Monad m, Functor f) => Int -> Stream f m r -> Stream (Stream f m) m r
    -- a stream of streams, each of n steps
    """  #524 (line in Coconut source)
    return Delay(lambda: _chunks_of(n, expose(stream)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #520 (line in Coconut source)


if TYPE_CHECKING:  #528 (line in Coconut source)
    def _chunks_of(n: int, stream: _Any) -> _Any:  #528 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #530 (line in Coconut source)
            layer = stream.layer  #530 (line in Coconut source)
            return Step(  #530 (line in Coconut source)
                fmap(_coconut_partial(chunksOf, n), Step(fmap(_coconut_partial(splitsAt, n - 1), layer))))  #531 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #533 (line in Coconut source)
            m = stream.action  #533 (line in Coconut source)
            return Effect(fmap(_coconut_partial(chunksOf, n), m))  #533 (line in Coconut source)
        done = stream  #534 (line in Coconut source)
        return done  #534 (line in Coconut source)


else:  #528 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #528 (line in Coconut source)
    def _chunks_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #528 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #528 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #528 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #528 (line in Coconut source)
        if not _coconut_match_check_5:  #530 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #530 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Step):  #530 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, Step, 'Step', 1)  #530 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #530 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_56[0]  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_5 = True  #530 (line in Coconut source)
            if _coconut_match_check_5:  #530 (line in Coconut source)
                n = _coconut_match_set_name_n  #530 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #530 (line in Coconut source)

                return Step(  #530 (line in Coconut source)
                    fmap(_coconut_partial(chunksOf, n), Step(fmap(_coconut_partial(splitsAt, n - 1), layer))))  #531 (line in Coconut source)

        if not _coconut_match_check_5:  #533 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #533 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #533 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #533 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Effect):  #533 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Effect, 'Effect', 1)  #533 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #533 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_58[0]  #533 (line in Coconut source)
                        if not _coconut_match_kwargs:  #533 (line in Coconut source)
                            _coconut_match_check_5 = True  #533 (line in Coconut source)
            if _coconut_match_check_5:  #533 (line in Coconut source)
                n = _coconut_match_set_name_n  #533 (line in Coconut source)
                m = _coconut_match_set_name_m  #533 (line in Coconut source)

                return Effect(fmap(_coconut_partial(chunksOf, n), m))  #533 (line in Coconut source)

        if not _coconut_match_check_5:  #534 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #534 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #534 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_59  #534 (line in Coconut source)
                if not _coconut_match_kwargs:  #534 (line in Coconut source)
                    _coconut_match_check_5 = True  #534 (line in Coconut source)
            if _coconut_match_check_5:  #534 (line in Coconut source)
                done = _coconut_match_set_name_done  #534 (line in Coconut source)

                return done  #534 (line in Coconut source)



        if _coconut_match_check_5 is False:  #528 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chunks_of:', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)




def cutoff(n: int, stream: T.Any) -> _Any:  #537 (line in Coconut source)
    """
    cutoff :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Maybe r)
    -- at most n steps, resulting in Nothing if there were more
    """  #541 (line in Coconut source)
    return Return(nothing) if n == 0 else Delay(lambda: _cutoff(n, expose(stream)))  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #537 (line in Coconut source)


if TYPE_CHECKING:  #545 (line in Coconut source)
    @_coconut_tco  #545 (line in Coconut source)
    def _cutoff(n: int, stream: _Any) -> _Any:  #545 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #547 (line in Coconut source)
            layer = stream.layer  #547 (line in Coconut source)
            return Step(fmap(_coconut_partial(cutoff, n - 1), layer))  #547 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #548 (line in Coconut source)
            m = stream.action  #548 (line in Coconut source)
            return Effect(fmap(_coconut_partial(cutoff, n), m))  #548 (line in Coconut source)
        done = stream  #549 (line in Coconut source)
        return fmap(Just, done)  #549 (line in Coconut source)


else:  #545 (line in Coconut source)
    @_coconut_tco  #545 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #546 (line in Coconut source)
    def _cutoff(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #545 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #545 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #545 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #545 (line in Coconut source)
        if not _coconut_match_check_6:  #547 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #547 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #547 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #547 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Step):  #547 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Step, 'Step', 1)  #547 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #547 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_61[0]  #547 (line in Coconut source)
                        if not _coconut_match_kwargs:  #547 (line in Coconut source)
                            _coconut_match_check_6 = True  #547 (line in Coconut source)
            if _coconut_match_check_6:  #547 (line in Coconut source)
                n = _coconut_match_set_name_n  #547 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #547 (line in Coconut source)

                return Step(fmap(_coconut_partial(cutoff, n - 1), layer))  #547 (line in Coconut source)

        if not _coconut_match_check_6:  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Effect):  #548 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Effect, 'Effect', 1)  #548 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #548 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_63[0]  #548 (line in Coconut source)
                        if not _coconut_match_kwargs:  #548 (line in Coconut source)
                            _coconut_match_check_6 = True  #548 (line in Coconut source)
            if _coconut_match_check_6:  #548 (line in Coconut source)
                n = _coconut_match_set_name_n  #548 (line in Coconut source)
                m = _coconut_match_set_name_m  #548 (line in Coconut source)

                return Effect(fmap(_coconut_partial(cutoff, n), m))  #548 (line in Coconut source)

        if not _coconut_match_check_6:  #549 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #549 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #549 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #549 (line in Coconut source)
                if not _coconut_match_kwargs:  #549 (line in Coconut source)
                    _coconut_match_check_6 = True  #549 (line in Coconut source)
            if _coconut_match_check_6:  #549 (line in Coconut source)
                done = _coconut_match_set_name_done  #549 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Just, done)  #549 (line in Coconut source)



        if _coconut_match_check_6 is False:  #545 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cutoff:', _coconut_match_args, _coconut_match_kwargs)  #545 (line in Coconut source)




def groups(stream: T.Any) -> _Any:  #552 (line in Coconut source)
    """
    groups :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream (Sum (Stream f m) (Stream g m)) m r
    -- puts consecutive steps of the same kind together
    """  #556 (line in Coconut source)
    return Delay(lambda: _groups(expose(stream)))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groups)  #552 (line in Coconut source)


if TYPE_CHECKING:  #560 (line in Coconut source)
    def _groups(stream: _Any) -> _Any:  #560 (line in Coconut source)

        if _coconut.isinstance(stream, Step) and _coconut.bool():  #562 (line in Coconut source)
            side = _coconut_sentinel  #562 (line in Coconut source)
            whole = stream  #562 (line in Coconut source)
            return Step(  #562 (line in Coconut source)
                type(side)(fmap(groups, _only(type(side), whole))))  #563 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #565 (line in Coconut source)
            m = stream.action  #565 (line in Coconut source)
            return Effect(fmap(groups, m))  #565 (line in Coconut source)
        done = stream  #566 (line in Coconut source)
        return done  #566 (line in Coconut source)


else:  #560 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #560 (line in Coconut source)
    def _groups(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #560 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #560 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #560 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #560 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #560 (line in Coconut source)
        if not _coconut_match_check_7:  #562 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #562 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("whole" in _coconut_match_kwargs)):  #562 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("whole")  #562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Step):  #562 (line in Coconut source)
                    _coconut_match_set_name_whole = _coconut_match_temp_65  #562 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, Step, 'Step', 1)  #562 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and ((isinstance)(_coconut_match_temp_66[0], (InL, InR))):  #562 (line in Coconut source)
                        _coconut_match_set_name_side = _coconut_match_temp_66[0]  #562 (line in Coconut source)
                        if not _coconut_match_kwargs:  #562 (line in Coconut source)
                            _coconut_match_check_7 = True  #562 (line in Coconut source)
            if _coconut_match_check_7:  #562 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #562 (line in Coconut source)
                side = _coconut_match_set_name_side  #562 (line in Coconut source)

                return Step(  #562 (line in Coconut source)
                    type(side)(fmap(groups, _only(type(side), whole))))  #563 (line in Coconut source)

        if not _coconut_match_check_7:  #565 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #565 (line in Coconut source)
            if _coconut_match_args_len == 1:  #565 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #565 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Effect):  #565 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Effect, 'Effect', 1)  #565 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #565 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_68[0]  #565 (line in Coconut source)
                        if not _coconut_match_kwargs:  #565 (line in Coconut source)
                            _coconut_match_check_7 = True  #565 (line in Coconut source)
            if _coconut_match_check_7:  #565 (line in Coconut source)
                m = _coconut_match_set_name_m  #565 (line in Coconut source)

                return Effect(fmap(groups, m))  #565 (line in Coconut source)

        if not _coconut_match_check_7:  #566 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #566 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #566 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #566 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_69  #566 (line in Coconut source)
                if not _coconut_match_kwargs:  #566 (line in Coconut source)
                    _coconut_match_check_7 = True  #566 (line in Coconut source)
            if _coconut_match_check_7:  #566 (line in Coconut source)
                done = _coconut_match_set_name_done  #566 (line in Coconut source)

                return done  #566 (line in Coconut source)



        if _coconut_match_check_7 is False:  #560 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _groups:', _coconut_match_args, _coconut_match_kwargs)  #560 (line in Coconut source)




def _only(side: type, stream: T.Any) -> _Any:  #569 (line in Coconut source)
    """The steps of a stream up to the first that's of the other kind, resulting in the rest."""  #570 (line in Coconut source)
    return Delay(lambda: _of_side(side, expose(stream)))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #569 (line in Coconut source)


if TYPE_CHECKING:  #574 (line in Coconut source)
    def _of_side(side: type, stream: _Any) -> _Any:  #574 (line in Coconut source)

        if _coconut.isinstance(stream, Step):  #578 (line in Coconut source)
            layer = stream.layer  #578 (line in Coconut source)
            if (isinstance)(layer, side):  #578 (line in Coconut source)
                return Step(fmap(_coconut_partial(_only, side), layer.x))  #579 (line in Coconut source)
        if _coconut.isinstance(stream, Effect):  #580 (line in Coconut source)
            m = stream.action  #580 (line in Coconut source)
            return Effect(fmap(_coconut_partial(_only, side), m))  #580 (line in Coconut source)
        rest = stream  #581 (line in Coconut source)
        return Return(rest)  #581 (line in Coconut source)


# Zipping and unzipping them:


else:  #574 (line in Coconut source)
    @_coconut_match_params('2 side, stream', {"side": 'type', "stream": '_Any', "return": '_Any'})  #574 (line in Coconut source)
    def _of_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #574 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #574 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #574 (line in Coconut source)
        if not _coconut_match_check_8:  #576 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #576 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #576 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #576 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Step):  #576 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_70, Step, 'Step', 1)  #576 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #576 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_71[0]  #576 (line in Coconut source)
                        if not _coconut_match_kwargs:  #576 (line in Coconut source)
                            _coconut_match_check_8 = True  #576 (line in Coconut source)
            if _coconut_match_check_8:  #576 (line in Coconut source)
                side = _coconut_match_set_name_side  #576 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #576 (line in Coconut source)
                if (isinstance)(layer, side):  #578 (line in Coconut source)

                    return Step(fmap(_coconut_partial(_only, side), layer.x))  #579 (line in Coconut source)
                else:  #578 (line in Coconut source)
                    _coconut_match_check_8 = False  #576 (line in Coconut source)

        if not _coconut_match_check_8:  #580 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #580 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #580 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #580 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect):  #580 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  #580 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #580 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #580 (line in Coconut source)
                        if not _coconut_match_kwargs:  #580 (line in Coconut source)
                            _coconut_match_check_8 = True  #580 (line in Coconut source)
            if _coconut_match_check_8:  #580 (line in Coconut source)
                side = _coconut_match_set_name_side  #580 (line in Coconut source)
                m = _coconut_match_set_name_m  #580 (line in Coconut source)

                return Effect(fmap(_coconut_partial(_only, side), m))  #580 (line in Coconut source)

        if not _coconut_match_check_8:  #581 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #581 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #581 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_74  #581 (line in Coconut source)
                if not _coconut_match_kwargs:  #581 (line in Coconut source)
                    _coconut_match_check_8 = True  #581 (line in Coconut source)
            if _coconut_match_check_8:  #581 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #581 (line in Coconut source)

                return Return(rest)  #581 (line in Coconut source)






        if _coconut_match_check_8 is False:  #574 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_side:', _coconut_match_args, _coconut_match_kwargs)  #574 (line in Coconut source)




def zipsWith_(phi: T.Any, first: T.Any, second: T.Any) -> _Any:  #587 (line in Coconut source)
    """
    zipsWith' :: Monad m => (forall x y p. (x -> y -> p) -> f x -> g y -> h p) -> Stream f m r -> Stream g m r -> Stream h m r
    -- phi combines two steps, given a function that combines what comes after them
    """  #591 (line in Coconut source)
    return Delay(lambda: _zips_first(phi, expose(first), second))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith_)  #587 (line in Coconut source)


if TYPE_CHECKING:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    def _zips_first(phi: T.Any, first: _Any, second: _Any) -> _Any:  #595 (line in Coconut source)

        if _coconut.isinstance(first, Step):  #597 (line in Coconut source)
            _coconut_case_first_0 = first  #597 (line in Coconut source)
            return _zips_second(phi, _coconut_case_first_0, expose(second))  #597 (line in Coconut source)
        if _coconut.isinstance(first, Effect):  #598 (line in Coconut source)
            m = first.action  #598 (line in Coconut source)
            return Effect(fmap(_coconut_complex_partial(zipsWith_, {0: phi, 2: second}, 3, ()), m))  #598 (line in Coconut source)
        done = first  #599 (line in Coconut source)
        return done  #599 (line in Coconut source)


else:  #595 (line in Coconut source)
    @_coconut_tco  #595 (line in Coconut source)
    @_coconut_match_params('0 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #596 (line in Coconut source)
    def _zips_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #595 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #595 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #595 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #595 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #595 (line in Coconut source)
        if not _coconut_match_check_9:  #597 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #597 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("phi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #597 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("phi")  #597 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #597 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #597 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Step):  #597 (line in Coconut source)
                    _coconut_match_set_name_phi = _coconut_match_temp_75  #597 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76  #597 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_data_fields(_coconut_match_temp_76, Step, 'Step', 1)  #597 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_77  #597 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #597 (line in Coconut source)
                        if not _coconut_match_kwargs:  #597 (line in Coconut source)
                            _coconut_match_check_9 = True  #597 (line in Coconut source)
            if _coconut_match_check_9:  #597 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #597 (line in Coconut source)
                first = _coconut_match_set_name_first  #597 (line in Coconut source)
                second = _coconut_match_set_name_second  #597 (line in Coconut source)

                return _coconut_tail_call_of(_zips_second)(phi, first, expose(second))  #597 (line in Coconut source)

        if not _coconut_match_check_9:  #598 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #598 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("phi" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #598 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #598 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #598 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #598 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Effect):  #598 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_79, Effect, 'Effect', 1)  #598 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_80  #598 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #598 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_81[0]  #598 (line in Coconut source)
                        if not _coconut_match_kwargs:  #598 (line in Coconut source)
                            _coconut_match_check_9 = True  #598 (line in Coconut source)
            if _coconut_match_check_9:  #598 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #598 (line in Coconut source)
                m = _coconut_match_set_name_m  #598 (line in Coconut source)
                second = _coconut_match_set_name_second  #598 (line in Coconut source)

                return Effect(fmap(_coconut_complex_partial(zipsWith_, {0: phi, 2: second}, 3, ()), m))  #598 (line in Coconut source)

        if not _coconut_match_check_9:  #599 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #599 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #599 (line in Coconut source)
                if not _coconut_match_kwargs:  #599 (line in Coconut source)
                    _coconut_match_check_9 = True  #599 (line in Coconut source)
            if _coconut_match_check_9:  #599 (line in Coconut source)
                done = _coconut_match_set_name_done  #599 (line in Coconut source)

                return done  #599 (line in Coconut source)



        if _coconut_match_check_9 is False:  #595 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_first:', _coconut_match_args, _coconut_match_kwargs)  #595 (line in Coconut source)




if TYPE_CHECKING:  #602 (line in Coconut source)
    def _zips_second(phi: T.Any, first: _Any, second: _Any) -> _Any:  #602 (line in Coconut source)

        if _coconut.isinstance(first, Step) and _coconut.isinstance(second, Step):  #604 (line in Coconut source)
            f = first.layer  #604 (line in Coconut source)
            g = second.layer  #604 (line in Coconut source)
            return Step(phi(_coconut_partial(zipsWith_, phi), f, g))  #604 (line in Coconut source)
        if _coconut.isinstance(second, Effect):  #605 (line in Coconut source)
            m = second.action  #605 (line in Coconut source)
            return Effect(fmap(_coconut_partial(zipsWith_, phi, first), m))  #605 (line in Coconut source)
        done = second  #606 (line in Coconut source)
        return done  #606 (line in Coconut source)


else:  #602 (line in Coconut source)
    @_coconut_match_params('3 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #602 (line in Coconut source)
    def _zips_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        if not _coconut_match_check_10:  #604 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs):  #604 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #604 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1]  #604 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2]  #604 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_82, Step)) and (_coconut.isinstance(_coconut_match_temp_83, Step)):  #604 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_data_fields(_coconut_match_temp_82, Step, 'Step', 1)  #604 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_83, Step, 'Step', 1)  #604 (line in Coconut source)
                    if (_coconut_match_temp_84 is not None) and (_coconut_match_temp_85 is not None):  #604 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_84[0]  #604 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_85[0]  #604 (line in Coconut source)
                        if not _coconut_match_kwargs:  #604 (line in Coconut source)
                            _coconut_match_check_10 = True  #604 (line in Coconut source)
            if _coconut_match_check_10:  #604 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #604 (line in Coconut source)
                f = _coconut_match_set_name_f  #604 (line in Coconut source)
                g = _coconut_match_set_name_g  #604 (line in Coconut source)

                return Step(phi(_coconut_partial(zipsWith_, phi), f, g))  #604 (line in Coconut source)

        if not _coconut_match_check_10:  #605 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs) and ("first" not in _coconut_match_kwargs):  #605 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #605 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[1]  #605 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[2]  #605 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Effect):  #605 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, Effect, 'Effect', 1)  #605 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #605 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_87[0]  #605 (line in Coconut source)
                        if not _coconut_match_kwargs:  #605 (line in Coconut source)
                            _coconut_match_check_10 = True  #605 (line in Coconut source)
            if _coconut_match_check_10:  #605 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #605 (line in Coconut source)
                first = _coconut_match_set_name_first  #605 (line in Coconut source)
                m = _coconut_match_set_name_m  #605 (line in Coconut source)

                return Effect(fmap(_coconut_partial(zipsWith_, phi, first), m))  #605 (line in Coconut source)

        if not _coconut_match_check_10:  #606 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #606 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #606 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_88  #606 (line in Coconut source)
                if not _coconut_match_kwargs:  #606 (line in Coconut source)
                    _coconut_match_check_10 = True  #606 (line in Coconut source)
            if _coconut_match_check_10:  #606 (line in Coconut source)
                done = _coconut_match_set_name_done  #606 (line in Coconut source)

                return done  #606 (line in Coconut source)



        if _coconut_match_check_10 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_second:', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




@_coconut_tco  #609 (line in Coconut source)
def zipsWith(phi: _coconut.typing.Callable[[T.Any, T.Any], T.Any], first: T.Any, second: T.Any) -> _Any:  #609 (line in Coconut source)
    """
    zipsWith :: (Monad m, Functor h) => (forall x y. f x -> g y -> h (x, y)) -> Stream f m r -> Stream g m r -> Stream h m r
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, f, g: fmap(lambda both: after(*both), phi(f, g)), first, second)  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith)  #609 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def zips(first: T.Any, second: T.Any) -> _Any:  #616 (line in Coconut source)
    """
    zips :: (Monad m, Functor f, Functor g) => Stream f m r -> Stream g m r -> Stream (Compose f g) m r
    """  #619 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(  #620 (line in Coconut source)
        lambda after, f, g: Compose(fmap(lambda x: fmap(_coconut_partial(after, x), g), f)), first, second)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zips)  #616 (line in Coconut source)


@_coconut_tco  #625 (line in Coconut source)
def interleaves(first: T.Any, second: T.Any) -> _Any:  #625 (line in Coconut source)
    """
    interleaves :: (Monad m, Applicative h) => Stream h m r -> Stream h m r -> Stream h m r
    -- combines the steps with liftA2, which is what alt does
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(liftA2, first, second)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleaves)  #625 (line in Coconut source)


if TYPE_CHECKING:  #633 (line in Coconut source)
    @_coconut_tco  #633 (line in Coconut source)
    def switch(side: Sum) -> Sum:  #633 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #633 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #633 (line in Coconut source)
            if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #633 (line in Coconut source)
                pass  #633 (line in Coconut source)
            else:  #633 (line in Coconut source)
                _coconut.match_must_be_total(side)  #633 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #639 (line in Coconut source)
        if _coconut.isinstance(side, InL):  #638 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(InL)(side)[0]  #638 (line in Coconut source)
            return InR(_coconut_case_x_0)  #638 (line in Coconut source)
        if _coconut.isinstance(side, InR):  #639 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(InR)(side)[0]  #639 (line in Coconut source)
            return InL(_coconut_case_x_1)  #639 (line in Coconut source)


# (a stream over another stream gives the outer one's steps as steps, and
# the inner one's as actions, which is what lift makes them)
        raise _coconut.NotImplementedError  #633 (line in Coconut source)
else:  #633 (line in Coconut source)
    @_coconut_tco  #633 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Sum'})  #636 (line in Coconut source)
    def switch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #633 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #633 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #633 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #633 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #633 (line in Coconut source)
        if not _coconut_match_check_11:  #638 (line in Coconut source)
            if _coconut_match_args_len == 1:  #638 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #638 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, InL):  #638 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, InL, 'InL', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #638 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_90[0]  #638 (line in Coconut source)
                        if not _coconut_match_kwargs:  #638 (line in Coconut source)
                            _coconut_match_check_11 = True  #638 (line in Coconut source)
            if _coconut_match_check_11:  #638 (line in Coconut source)
                x = _coconut_match_set_name_x  #638 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #638 (line in Coconut source)

        if not _coconut_match_check_11:  #639 (line in Coconut source)
            if _coconut_match_args_len == 1:  #639 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #639 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, InR):  #639 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_91, InR, 'InR', 1)  # type: _coconut_matched_fields  #639 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #639 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_92[0]  #639 (line in Coconut source)
                        if not _coconut_match_kwargs:  #639 (line in Coconut source)
                            _coconut_match_check_11 = True  #639 (line in Coconut source)
            if _coconut_match_check_11:  #639 (line in Coconut source)
                x = _coconut_match_set_name_x  #639 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #639 (line in Coconut source)





        if _coconut_match_check_11 is False:  #633 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def switch:', _coconut_match_args, _coconut_match_kwargs)  #633 (line in Coconut source)




@_coconut_tco  #644 (line in Coconut source)
def _split_layers(on_step: _coconut.typing.Callable[[T.Any], _Any], stream: T.Any) -> _Any:  #644 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(  #644 (line in Coconut source)
        _split_layers, on_step),  #645 (line in Coconut source)
        on_step,  #646 (line in Coconut source)
        stream,  #647 (line in Coconut source)
        lambda m: Effect(fmap(_coconut_partial(_split_layers, on_step), Effect(fmap(Return, m)))))  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_layers)  #644 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def separate(stream: T.Any) -> _Any:  #652 (line in Coconut source)
    """
    separate :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream f (Stream g m) r
    -- one kind of step over a stream of the other, like partitionEithers
    """  #656 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(  #657 (line in Coconut source)
        lambda side: Step(side.x) if (isinstance)(side, InL) else Effect(yields(side.x)), stream)  #658 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separate)  #652 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def unseparate(stream: T.Any) -> _Any:  #662 (line in Coconut source)
    """
    unseparate :: (Monad m, Functor f, Functor g) => Stream f (Stream g) m r -> Stream (Sum f g) m r
    """  #665 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #666 (line in Coconut source)
        unseparate, _coconut_base_compose(InL, (Step, 0, False)), stream, lambda inner: (bind)(maps(InR, inner), unseparate))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unseparate)  #662 (line in Coconut source)


@_coconut_tco  #671 (line in Coconut source)
def unzips(stream: T.Any) -> _Any:  #671 (line in Coconut source)
    """
    unzips :: (Monad m, Functor f, Functor g) => Stream (Compose f g) m r -> Stream f (Stream g m) r
    """  #674 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda both: Step(fmap(_coconut_base_compose(yields, (Effect, 0, False)), both.getCompose)), stream)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzips)  #671 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def expand(ext: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], stream: T.Any) -> _Any:  #678 (line in Coconut source)
    """
    expand :: (Monad m, Functor f) => (forall a b. (g a -> b) -> f a -> h b) -> Stream f m r -> Stream g (Stream h m) r
    -- divides each step between an outer and an inner stream: Streaming.Prelude's
    --  copy is expand((p, f) => Of(f.elem, p(Of(f.elem, f.rest))))
    """  #683 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(Step(ext(_coconut_base_compose(Step, (Return, 0, False)), layer))), stream)  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #678 (line in Coconut source)


expandPost = expand  #687 (line in Coconut source)


__all__ = [  #690 (line in Coconut source)
    "Stream",  #691 (line in Coconut source)
    "asStream",  #692 (line in Coconut source)
    "expose",  #693 (line in Coconut source)
    "through",  #694 (line in Coconut source)
    "onwards",  #695 (line in Coconut source)
    "effect",  #696 (line in Coconut source)
    "wrap",  #697 (line in Coconut source)
    "yields",  #698 (line in Coconut source)
    "unfold",  #699 (line in Coconut source)
    "repeats",  #700 (line in Coconut source)
    "repeatsM",  #701 (line in Coconut source)
    "replicates",  #702 (line in Coconut source)
    "cycles",  #703 (line in Coconut source)
    "never",  #704 (line in Coconut source)
    "delays",  #705 (line in Coconut source)
    "untilJust",  #706 (line in Coconut source)
    "streamBuild",  #707 (line in Coconut source)
    "inspect",  #708 (line in Coconut source)
    "destroy",  #709 (line in Coconut source)
    "streamFold",  #710 (line in Coconut source)
    "iterT",  #711 (line in Coconut source)
    "iterTM",  #712 (line in Coconut source)
    "run",  #713 (line in Coconut source)
    "mapsM_",  #714 (line in Coconut source)
    "concats",  #715 (line in Coconut source)
    "intercalates",  #716 (line in Coconut source)
    "maps",  #717 (line in Coconut source)
    "mapsM",  #718 (line in Coconut source)
    "mapped",  #719 (line in Coconut source)
    "mapsPost",  #720 (line in Coconut source)
    "mapsMPost",  #721 (line in Coconut source)
    "mappedPost",  #722 (line in Coconut source)
    "hoistUnexposed",  #723 (line in Coconut source)
    "decompose",  #724 (line in Coconut source)
    "distribute",  #725 (line in Coconut source)
    "splitsAt",  #726 (line in Coconut source)
    "takes",  #727 (line in Coconut source)
    "chunksOf",  #728 (line in Coconut source)
    "cutoff",  #729 (line in Coconut source)
    "groups",  #730 (line in Coconut source)
    "zipsWith_",  #731 (line in Coconut source)
    "zipsWith",  #732 (line in Coconut source)
    "zips",  #733 (line in Coconut source)
    "interleaves",  #734 (line in Coconut source)
    "switch",  #735 (line in Coconut source)
    "separate",  #736 (line in Coconut source)
    "unseparate",  #737 (line in Coconut source)
    "unzips",  #738 (line in Coconut source)
    "expand",  #739 (line in Coconut source)
    "expandPost",  #740 (line in Coconut source)
    "Step",  #741 (line in Coconut source)
    "Effect",  #742 (line in Coconut source)
    "Return",  #743 (line in Coconut source)
    "Delay"]  #744 (line in Coconut source)
