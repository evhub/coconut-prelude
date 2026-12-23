#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe7d8ce80

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #16 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #17 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local as _local  #18 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #19 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #20 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #20 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #20 (line in Coconut source)


_coconut_typevar_F_0 = _coconut.typing.TypeVar("_coconut_typevar_F_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #23 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #43 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Stream: 'Stream[_coconut.typing.Any, _coconut.typing.Any]'  #23 (line in Coconut source)
class _coconut_union_Stream(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #23 (line in Coconut source)
    """
    data Stream f m r = Step !(f (Stream f m r)) | Effect (m (Stream f m r)) | Return r
    -- steps, each an f of the rest of the stream, with actions in between, and
    --  a result at the end. A stream of ints is a Stream[Of[int, T.Any], R].
    --  (The type here doesn't say which monad the actions are in.)
    """  #29 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    if TYPE_CHECKING:  #23 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #23 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stream[_coconut.typing.Any, _coconut.typing.Any]]]'  #23 (line in Coconut source)
    else:  #23 (line in Coconut source)
        _coconut_union_variants = ('Step', 'Effect', 'Return', 'Delay', '_After')  #23 (line in Coconut source)
    """What every kind of stream can do."""  #36 (line in Coconut source)

    @staticmethod  #38 (line in Coconut source)
    def __pure__(x: T.Any) -> Stream[T.Any, T.Any]:  #39 (line in Coconut source)
        return Return(x)  #39 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_S_0]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_0]:  # pyright: ignore[reportGeneralTypeIssues]  #41 (line in Coconut source)
        return _After(self, lambda x: Return(func(x)))  #41 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_S_1]:  # pyright: ignore[reportGeneralTypeIssues]  #43 (line in Coconut source)
        return _After(self, func)  #43 (line in Coconut source)


    @staticmethod  #45 (line in Coconut source)
    def __lift__(m: T.Any) -> Stream[T.Any, T.Any]:  #46 (line in Coconut source)
        return Effect(fmap(Return, m))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Stream[T.Any, T.Any]:  #49 (line in Coconut source)
        return Effect(fmap(Return, liftIO(io)))  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __fail__(msg: str) -> Stream[T.Any, T.Any]:  #52 (line in Coconut source)
        from prelude.base.classes import fail  #53 (line in Coconut source)
        return Effect(fail(msg))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __empty__() -> Stream[T.Any, T.Any]:  #57 (line in Coconut source)
        return never  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __alt__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #59 (line in Coconut source)
        return _coconut_tail_call_of(zipsWith_)(liftA2, self, other)  #59 (line in Coconut source)


    @staticmethod  #61 (line in Coconut source)
    def __mempty__() -> Stream[T.Any, T.Any]:  #62 (line in Coconut source)
        return Return(mempty)  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], other: T.Any) -> Stream[T.Any, T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #64 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #66 (line in Coconut source)
        return _coconut_tail_call_of(through)(  #66 (line in Coconut source)
            _coconut_partial(hoist, nat), Step, self, lambda m: Effect(nat(fmap(_coconut_partial(hoist, nat), m))))  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __embed__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #70 (line in Coconut source)
        return _coconut_tail_call_of(_embed)(func, self)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __local__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[T.Any], T.Any]) -> Stream[_coconut_typevar_F_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #72 (line in Coconut source)
        return _coconut_tail_call_of(hoist)(_coconut_partial(_local, func), self)  #72 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #74 (line in Coconut source)
        return "<Stream>"  #74 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #23 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Stream'))(_coconut_union_Stream)  #23 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.typing.Tuple['_coconut_typevar_F_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #30 (line in Coconut source)
        __match_args__ = ('layer',)  #30 (line in Coconut source)
        def __new__(cls, layer: '_coconut_typevar_F_0') -> 'Step[_coconut_typevar_F_0, _coconut.typing.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def layer(self) -> '_coconut_typevar_F_0':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Step(_coconut.typing.NamedTuple("Step", [("layer", '_coconut_typevar_F_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Step(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Step[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('layer',)  #30 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        layer: _coconut_typevar_F_0  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (layer,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('layer',))  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #31 (line in Coconut source)
        __match_args__ = ('action',)  #31 (line in Coconut source)
        def __new__(cls, action: 'T.Any') -> 'Effect[_coconut.typing.Any, _coconut.typing.Any]':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
        @_coconut.property  #31 (line in Coconut source)
        def action(self) -> 'T.Any':  #31 (line in Coconut source)
            raise _coconut.NotImplementedError()  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    class _coconut_data_fields_Effect(_coconut.typing.NamedTuple("Effect", [("action", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #31 (line in Coconut source)
        __slots__ = ()  #31 (line in Coconut source)
class Effect(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('action',)  #31 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        action: T.Any  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.Tuple['_coconut_typevar_R_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #32 (line in Coconut source)
        __match_args__ = ('result',)  #32 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_0') -> 'Return[_coconut.typing.Any, _coconut_typevar_R_0]':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
        @_coconut.property  #32 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_0':  #32 (line in Coconut source)
            raise _coconut.NotImplementedError()  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    class _coconut_data_fields_Return(_coconut.typing.NamedTuple("Return", [("result", '_coconut_typevar_R_0')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #32 (line in Coconut source)
        __slots__ = ()  #32 (line in Coconut source)
class Return(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Return[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ('result',)  #32 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        result: _coconut_typevar_R_0  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #32 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #33 (line in Coconut source)
        __match_args__ = ('thunk',)  #33 (line in Coconut source)
        def __new__(cls, thunk: '_coconut.typing.Callable[[], T.Any]') -> 'Delay[_coconut.typing.Any, _coconut.typing.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
        @_coconut.property  #33 (line in Coconut source)
        def thunk(self) -> '_coconut.typing.Callable[[], T.Any]':  #33 (line in Coconut source)
            raise _coconut.NotImplementedError()  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    class _coconut_data_fields_Delay(_coconut.typing.NamedTuple("Delay", [("thunk", '_coconut.typing.Callable[[], T.Any]')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #33 (line in Coconut source)
        __slots__ = ()  #33 (line in Coconut source)
class Delay(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields_Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('thunk',)  #33 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        thunk: _coconut.typing.Callable[[], T.Any]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thunk,) = _coconut.data_field_getters(1)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thunk',))  #33 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #34 (line in Coconut source)
        __match_args__ = ('stream', 'conts')  #34 (line in Coconut source)
        def __new__(cls, stream: 'T.Any', conts: 'T.Any') -> '_After[_coconut.typing.Any, _coconut.typing.Any]':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def stream(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
        @_coconut.property  #34 (line in Coconut source)
        def conts(self) -> 'T.Any':  #34 (line in Coconut source)
            raise _coconut.NotImplementedError()  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    class _coconut_data_fields__After(_coconut.typing.NamedTuple("_After", [("stream", 'T.Any'), ("conts", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_F_0, _coconut_typevar_R_0]):  #34 (line in Coconut source)
        __slots__ = ()  #34 (line in Coconut source)
class _After(_coconut_union_Stream[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut_data_fields__After[_coconut_typevar_F_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('stream', 'conts')  #34 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        stream: T.Any  #34 (line in Coconut source)
        conts: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (stream, conts,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('stream', 'conts'))  #34 (line in Coconut source)
if TYPE_CHECKING:  #23 (line in Coconut source)
    Stream = _coconut.typing.Union[Step[_coconut_typevar_F_0, _coconut_typevar_R_0], Effect[_coconut_typevar_F_0, _coconut_typevar_R_0], Return[_coconut_typevar_F_0, _coconut_typevar_R_0], Delay[_coconut_typevar_F_0, _coconut_typevar_R_0], _After[_coconut_typevar_F_0, _coconut_typevar_R_0]]  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    _coconut_union_Stream.__union_variants__ = (Step, Effect, Return, Delay, _After)  #23 (line in Coconut source)
    _coconut_union_Stream.__union__ = _coconut_union_Stream  #23 (line in Coconut source)
    Stream = _coconut_union_Stream  #23 (line in Coconut source)

if TYPE_CHECKING:  #77 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Stream[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Stream[T.Any, T.Any]', _coconut.globals())  #77 (line in Coconut source)



def asStream(m: T.Any) -> _Any:  #80 (line in Coconut source)
    """A stream, resolving placeholders like pure(x) and lift(m)."""  #81 (line in Coconut source)
    stream = (asTypeOf)(m, _done)  #82 (line in Coconut source)
    if not (isinstance)(stream, (Step, Effect, Return, Delay, _After)):  #83 (line in Coconut source)
        raise TypeError(f"expected a Stream, but got {stream!r} (use lift to run an action in a stream)")  #84 (line in Coconut source)
    return stream  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asStream)  #80 (line in Coconut source)


_done: _Any = Return(())  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def expose(stream: T.Any, conts: T.Any=()) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #91 (line in Coconut source)
    """
    The first step, action, or result of a stream. conts are what comes after
    it, as a stack: () or (cont, conts), where a cont can be a stack itself.
    """  #95 (line in Coconut source)
    while True:  #91 (line in Coconut source)
        _coconut_case_match_to_0 = asStream(stream)  #95 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #97 (line in Coconut source)
            _coconut_match_set_name_thunk = _coconut_sentinel  #97 (line in Coconut source)
            thunk = _coconut_sentinel  #97 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Delay):  #97 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, Delay, 'Delay', 1)  #97 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #97 (line in Coconut source)
                _coconut_match_set_name_thunk = _coconut_match_temp_0[0]  #97 (line in Coconut source)
                _coconut_case_match_check_0 = True  #97 (line in Coconut source)
        if _coconut_case_match_check_0:  #97 (line in Coconut source)
            thunk = _coconut_match_set_name_thunk  #97 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
            try:  #98 (line in Coconut source)
                _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #98 (line in Coconut source)
            except _coconut.NameError:  #98 (line in Coconut source)
                _coconut_tre_check_0 = False  #98 (line in Coconut source)
            if _coconut_tre_check_0:  #98 (line in Coconut source)
                (stream, conts,) = (thunk(), conts,)  #98 (line in Coconut source)
                continue  #98 (line in Coconut source)
            else:  #98 (line in Coconut source)
                return _coconut_tail_call_of(expose)(thunk(), conts)  #98 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
                _coconut_match_set_name_before = _coconut_sentinel  #99 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #99 (line in Coconut source)
                before = _coconut_sentinel  #99 (line in Coconut source)
                after = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _After):  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _After, '_After', 2)  #99 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                    _coconut_match_set_name_before = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[1]  #99 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_case_match_check_0:  #99 (line in Coconut source)
                before = _coconut_match_set_name_before  #99 (line in Coconut source)
                after = _coconut_match_set_name_after  #99 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
                try:  #100 (line in Coconut source)
                    _coconut_tre_check_0 = expose is _coconut_recursive_func_0  #100 (line in Coconut source)
                except _coconut.NameError:  #100 (line in Coconut source)
                    _coconut_tre_check_0 = False  #100 (line in Coconut source)
                if _coconut_tre_check_0:  #100 (line in Coconut source)
                    (stream, conts,) = (before, (after, conts),)  #100 (line in Coconut source)
                    continue  #100 (line in Coconut source)
                else:  #100 (line in Coconut source)
                    return _coconut_tail_call_of(expose)(before, (after, conts))  #100 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #101 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #101 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #101 (line in Coconut source)
                done = _coconut_sentinel  #101 (line in Coconut source)
                result = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Return):  #101 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_case_match_to_0  #101 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, Return, 'Return', 1)  #101 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #101 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_2[0]  #101 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_case_match_check_0:  #101 (line in Coconut source)
                done = _coconut_match_set_name_done  #101 (line in Coconut source)
                result = _coconut_match_set_name_result  #101 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #101 (line in Coconut source)
                return _coconut_tail_call_of(_continue)(done, result, conts)  #102 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #103 (line in Coconut source)
            if TYPE_CHECKING:  #103 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #103 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_sentinel  #103 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #103 (line in Coconut source)
                step = _coconut_sentinel  #103 (line in Coconut source)
                layer = _coconut_sentinel  #103 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Step):  #103 (line in Coconut source)
                _coconut_match_set_name_step = _coconut_case_match_to_0  #103 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Step, 'Step', 1)  #103 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #103 (line in Coconut source)
                    _coconut_match_set_name_layer = _coconut_match_temp_3[0]  #103 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #103 (line in Coconut source)
            if _coconut_case_match_check_0:  #103 (line in Coconut source)
                step = _coconut_match_set_name_step  #103 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #103 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #103 (line in Coconut source)
                return step if conts == () else Step(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), layer))  #104 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
            if TYPE_CHECKING:  #105 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_sentinel  #105 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #105 (line in Coconut source)
                effect_ = _coconut_sentinel  #105 (line in Coconut source)
                action = _coconut_sentinel  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Effect):  #105 (line in Coconut source)
                _coconut_match_set_name_effect_ = _coconut_case_match_to_0  #105 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Effect, 'Effect', 1)  #105 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #105 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_4[0]  #105 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #105 (line in Coconut source)
            if _coconut_case_match_check_0:  #105 (line in Coconut source)
                effect_ = _coconut_match_set_name_effect_  #105 (line in Coconut source)
                action = _coconut_match_set_name_action  #105 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #105 (line in Coconut source)
                return effect_ if conts == () else Effect(fmap(_coconut_complex_partial(_After, {1: conts}, 2, ()), action))  #106 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Delay) or _coconut.isinstance(_coconut_case_match_to_0, _After) or _coconut.isinstance(_coconut_case_match_to_0, Return) or _coconut.isinstance(_coconut_case_match_to_0, Step) or _coconut.isinstance(_coconut_case_match_to_0, Effect):  #96 (line in Coconut source)
                    _coconut.match_already_handled()  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #96 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #96 (line in Coconut source)
        return None  #91 (line in Coconut source)
_coconut_recursive_func_0 = expose  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(expose)  #91 (line in Coconut source)


if TYPE_CHECKING:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def _continue(done: Return[T.Any, T.Any], result: T.Any, conts: T.Any) -> _coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]:  #109 (line in Coconut source)
        """A stream that begins when another is done."""  #109 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #109 (line in Coconut source)
else:  #109 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    @_coconut_match_params('3 done, result, conts', {"done": 'Return[T.Any, T.Any]', "result": 'T.Any', "conts": 'T.Any', "return": '_coconut.typing.Union[Step[T.Any, T.Any], Effect[T.Any, T.Any], Return[T.Any, T.Any]]'})  #110 (line in Coconut source)
    def _continue(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #109 (line in Coconut source)
        """A stream that begins when another is done."""  #109 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #109 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #109 (line in Coconut source)
        while True:  #109 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #109 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #109 (line in Coconut source)

            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #109 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #109 (line in Coconut source)
            if not _coconut_match_check_0:  #114 (line in Coconut source)
                if TYPE_CHECKING:  #114 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #114 (line in Coconut source)
                    done = _coconut_sentinel  #114 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #114 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2]  #114 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 0):  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    done = _coconut_match_set_name_done  #114 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                    return done  #114 (line in Coconut source)

            if not _coconut_match_check_0:  #115 (line in Coconut source)
                if TYPE_CHECKING:  #115 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #115 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #115 (line in Coconut source)
                    done = _coconut_sentinel  #115 (line in Coconut source)
                    result = _coconut_sentinel  #115 (line in Coconut source)
                    cont = _coconut_sentinel  #115 (line in Coconut source)
                    rest = _coconut_sentinel  #115 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #115 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #115 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[2]  #115 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((isinstance)(_coconut_match_temp_6[0], tuple)):  #115 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #115 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_6[1]  #115 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_7) == 2):  #115 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_7[0]  #115 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_7[1]  #115 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #115 (line in Coconut source)
                                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                                    _coconut_match_check_0 = True  #115 (line in Coconut source)
                if _coconut_match_check_0:  #115 (line in Coconut source)
                    done = _coconut_match_set_name_done  #115 (line in Coconut source)
                    result = _coconut_match_set_name_result  #115 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #115 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #115 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    try:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #115 (line in Coconut source)
                    except _coconut.NameError:  #115 (line in Coconut source)
                        _coconut_tre_check_0 = False  #115 (line in Coconut source)
                    if _coconut_tre_check_0:  #115 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, rest))  #115 (line in Coconut source)
                        continue  #115 (line in Coconut source)
                    else:  #115 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, rest))  #115 (line in Coconut source)


            if not _coconut_match_check_0:  #116 (line in Coconut source)
                if TYPE_CHECKING:  #116 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_more = _coconut_sentinel  #116 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #116 (line in Coconut source)
                    done = _coconut_sentinel  #116 (line in Coconut source)
                    result = _coconut_sentinel  #116 (line in Coconut source)
                    cont = _coconut_sentinel  #116 (line in Coconut source)
                    more = _coconut_sentinel  #116 (line in Coconut source)
                    rest = _coconut_sentinel  #116 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                    _coconut_match_set_name_done = _coconut_match_args[0]  #116 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #116 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[2]  #116 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and ((isinstance)(_coconut_match_temp_9[0], tuple)):  #116 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #116 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_9[1]  #116 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_10) == 2):  #116 (line in Coconut source)
                            _coconut_match_set_name_cont = _coconut_match_temp_10[0]  #116 (line in Coconut source)
                            _coconut_match_set_name_more = _coconut_match_temp_10[1]  #116 (line in Coconut source)
                            if not _coconut_match_kwargs:  #116 (line in Coconut source)
                                _coconut_match_check_0 = True  #116 (line in Coconut source)
                if _coconut_match_check_0:  #116 (line in Coconut source)
                    done = _coconut_match_set_name_done  #116 (line in Coconut source)
                    result = _coconut_match_set_name_result  #116 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #116 (line in Coconut source)
                    more = _coconut_match_set_name_more  #116 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #116 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #116 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #116 (line in Coconut source)

                    try:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = _continue is _coconut_recursive_func_1  #116 (line in Coconut source)
                    except _coconut.NameError:  #116 (line in Coconut source)
                        _coconut_tre_check_0 = False  #116 (line in Coconut source)
                    if _coconut_tre_check_0:  #116 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(done, result, (cont, (more, rest)))  #116 (line in Coconut source)
                        continue  #116 (line in Coconut source)
                    else:  #116 (line in Coconut source)
                        return _coconut_tail_call_of(_continue)(done, result, (cont, (more, rest)))  #116 (line in Coconut source)


            if not _coconut_match_check_0:  #117 (line in Coconut source)
                if TYPE_CHECKING:  #117 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #117 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_cont = _coconut_sentinel  #117 (line in Coconut source)
                    _coconut_match_set_name_rest = _coconut_sentinel  #117 (line in Coconut source)
                    result = _coconut_sentinel  #117 (line in Coconut source)
                    cont = _coconut_sentinel  #117 (line in Coconut source)
                    rest = _coconut_sentinel  #117 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("result" not in _coconut_match_kwargs):  #117 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[1]  #117 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[2]  #117 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #117 (line in Coconut source)
                        _coconut_match_set_name_cont = _coconut_match_temp_11[0]  #117 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_11[1]  #117 (line in Coconut source)
                        if not _coconut_match_kwargs:  #117 (line in Coconut source)
                            _coconut_match_check_0 = True  #117 (line in Coconut source)
                if _coconut_match_check_0:  #117 (line in Coconut source)
                    result = _coconut_match_set_name_result  #117 (line in Coconut source)
                    cont = _coconut_match_set_name_cont  #117 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #117 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #117 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _continue:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #117 (line in Coconut source)

                    return _coconut_tail_call_of(expose)(cont(result), rest)  #117 (line in Coconut source)



            if _coconut_match_check_0 is False:  #109 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _continue:', _coconut_match_args, _coconut_match_kwargs)  #109 (line in Coconut source)
            return None  #109 (line in Coconut source)

    _coconut_recursive_func_1 = _continue  #109 (line in Coconut source)



if TYPE_CHECKING:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    def _changed(rec: _coconut.typing.Callable[[T.Any], _Any], on_step: _coconut.typing.Callable[[T.Any], _Any], on_effect: _coconut.typing.Callable[[T.Any], _Any], stream: _Any) -> _Any:  #120 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    @_coconut_tco  #120 (line in Coconut source)
    @_coconut_match_params('0 rec, on_step, on_effect, stream', {"rec": '_coconut.typing.Callable[[T.Any], _Any]', "on_step": '_coconut.typing.Callable[[T.Any], _Any]', "on_effect": '_coconut.typing.Callable[[T.Any], _Any]', "stream": '_Any', "return": '_Any'})  #121 (line in Coconut source)
    def _changed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #120 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_1:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #124 (line in Coconut source)
                rec = _coconut_sentinel  #124 (line in Coconut source)
                on_step = _coconut_sentinel  #124 (line in Coconut source)
                layer = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("rec" not in _coconut_match_kwargs) and ("on_step" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_rec = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_set_name_on_step = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[3]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Step):  #124 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Step, 'Step', 1)  #124 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_13[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                rec = _coconut_match_set_name_rec  #124 (line in Coconut source)
                on_step = _coconut_match_set_name_on_step  #124 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #124 (line in Coconut source)

                return _coconut_tail_call_of(on_step)(fmap(rec, layer))  #124 (line in Coconut source)

        if not _coconut_match_check_1:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                _coconut_match_set_name_on_effect = _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_action = _coconut_sentinel  #125 (line in Coconut source)
                on_effect = _coconut_sentinel  #125 (line in Coconut source)
                action = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_effect" not in _coconut_match_kwargs):  #125 (line in Coconut source)
                _coconut_match_set_name_on_effect = _coconut_match_args[2]  #125 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[3]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Effect):  #125 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Effect, 'Effect', 1)  #125 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #125 (line in Coconut source)
                        _coconut_match_set_name_action = _coconut_match_temp_15[0]  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_1 = True  #125 (line in Coconut source)
            if _coconut_match_check_1:  #125 (line in Coconut source)
                on_effect = _coconut_match_set_name_on_effect  #125 (line in Coconut source)
                action = _coconut_match_set_name_action  #125 (line in Coconut source)

                return _coconut_tail_call_of(on_effect)(action)  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_sentinel  #126 (line in Coconut source)
                stream = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("stream" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("stream")  #126 (line in Coconut source)
                _coconut_match_set_name_stream = _coconut_match_temp_16  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_1 = True  #126 (line in Coconut source)
            if _coconut_match_check_1:  #126 (line in Coconut source)
                stream = _coconut_match_set_name_stream  #126 (line in Coconut source)

                return stream  #126 (line in Coconut source)



        if _coconut_match_check_1 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _changed:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




def through(  #129 (line in Coconut source)
    rec: _coconut.typing.Callable[[T.Any], T.Any], on_step: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any, on_effect: _coconut.typing.Optional[(_coconut.typing.Callable[[T.Any], T.Any])]=None  #130 (line in Coconut source)
    ) -> _Any:  #131 (line in Coconut source)
    """
    A stream made from the first part of another, and rec (usually the
    function that's calling this) of the rest: on_step gets a step whose rest
    has already been through rec, and on_effect an action whose rest hasn't.
    """  #136 (line in Coconut source)
    return Delay(lambda: _changed(rec, on_step, ((lambda m: Effect(fmap(rec, m))) if on_effect is None else on_effect), expose(stream)))  #137 (line in Coconut source)


# Constructing streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #129 (line in Coconut source)


def effect(m: T.Any) -> _Any:  #143 (line in Coconut source)
    """
    effect :: (Monad m, Functor f) => m (Stream f m r) -> Stream f m r
    -- a stream that an action results in
    """  #147 (line in Coconut source)
    return Effect(m)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(effect)  #143 (line in Coconut source)


def wrap(layer: T.Any) -> _Any:  #151 (line in Coconut source)
    """
    wrap :: (Monad m, Functor f) => f (Stream f m r) -> Stream f m r
    -- a step, given with the stream that comes after it
    """  #155 (line in Coconut source)
    return Step(layer)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrap)  #151 (line in Coconut source)


def yields(layer: T.Any) -> _Any:  #159 (line in Coconut source)
    """
    yields :: (Monad m, Functor f) => f r -> Stream f m r
    -- one step
    """  #163 (line in Coconut source)
    return Step(fmap(Return, layer))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yields)  #159 (line in Coconut source)


def unfold(func: _coconut.typing.Callable[[T.Any], T.Any], seed: T.Any) -> _Any:  #167 (line in Coconut source)
    """
    unfold :: (Monad m, Functor f) => (s -> m (Either r (f s))) -> s -> Stream f m r
    """  #170 (line in Coconut source)
    return Delay(lambda: Effect(fmap(_coconut_partial(_unfolded, func), func(seed))))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfold)  #167 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    def _unfolded(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> _Any:  #174 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #174 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(func: _coconut.typing.Callable[[T.Any], T.Any], result: Either[T.Any, T.Any]) -> None:  #174 (line in Coconut source)
        if _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #174 (line in Coconut source)
            pass  #174 (line in Coconut source)
        else:  #174 (line in Coconut source)
            _coconut.match_must_be_total(result)  #174 (line in Coconut source)

else:  #174 (line in Coconut source)
    @_coconut_match_params('2 func, result', {"func": '_coconut.typing.Callable[[T.Any], T.Any]', "result": 'Either[T.Any, T.Any]', "return": '_Any'})  #174 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #174 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_2:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_set_name_r = _coconut_sentinel  #176 (line in Coconut source)
                r = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 2:  #176 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Left):  #176 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, Left, 'Left', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_r = _coconut_match_temp_18[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_2 = True  #176 (line in Coconut source)
            if _coconut_match_check_2:  #176 (line in Coconut source)
                r = _coconut_match_set_name_r  #176 (line in Coconut source)

                return Return(r)  #176 (line in Coconut source)

        if not _coconut_match_check_2:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #177 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #177 (line in Coconut source)
                func = _coconut_sentinel  #177 (line in Coconut source)
                layer = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #177 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #177 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Right):  #177 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Right, 'Right', 1)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_20[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_2 = True  #177 (line in Coconut source)
            if _coconut_match_check_2:  #177 (line in Coconut source)
                func = _coconut_match_set_name_func  #177 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #177 (line in Coconut source)

                return Step(fmap(_coconut_partial(unfold, func), layer))  #177 (line in Coconut source)



        if _coconut_match_check_2 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded:', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




def repeats(layer: T.Any) -> _Any:  #180 (line in Coconut source)
    """
    repeats :: (Monad m, Functor f) => f () -> Stream f m r
    -- the same step forever
    """  #184 (line in Coconut source)
    return Delay(lambda: Step(fmap(lambda _: repeats(layer), layer)))  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeats)  #180 (line in Coconut source)


def repeatsM(m: T.Any) -> _Any:  #188 (line in Coconut source)
    """
    repeatsM :: (Monad m, Functor f) => m (f ()) -> Stream f m r
    -- the steps that an action results in, running it again and again
    """  #192 (line in Coconut source)
    return Delay(lambda: Effect(fmap(lambda layer: Step(fmap(lambda _: repeatsM(m), layer)), m)))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeatsM)  #188 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def replicates(n: int, layer: T.Any) -> _Any:  #196 (line in Coconut source)
    """
    replicates :: (Monad m, Functor f) => Int -> f () -> Stream f m ()
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(takes)(n, repeats(layer))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicates)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def cycles(stream: T.Any) -> _Any:  #203 (line in Coconut source)
    """
    cycles :: (Monad m, Functor f) => Stream f m () -> Stream f m r
    -- a stream, again and again
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of((bind))(asStream(stream), (lambda _: cycles(stream)))  #208 (line in Coconut source)


#: never :: (Monad m, Applicative f) => Stream f m r
#: -- empty steps, forever
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycles)  #203 (line in Coconut source)


never: _Any = Delay(lambda: Step(pure(never)))  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)


def delays(seconds: float) -> _Any:  #216 (line in Coconut source)
    """
    delays :: (MonadIO m, Applicative f) => Double -> Stream f m r
    -- empty steps, a while apart
    """  #220 (line in Coconut source)
    return Delay(lambda: Effect(fmap(lambda _: Step(pure(delays(seconds))), liftIO(threadDelay(int(seconds * 10**6))))))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delays)  #216 (line in Coconut source)


def untilJust(m: T.Any) -> _Any:  #224 (line in Coconut source)
    """
    untilJust :: (Monad m, Applicative f) => m (Maybe r) -> Stream f m r
    -- runs an action until it results in a Just, with an empty step after
    --  each time that it doesn't
    """  #229 (line in Coconut source)
    return Delay(lambda: Effect(fmap(lambda found: Return(found.x) if (isinstance)(found, Just) else Step(pure(untilJust(m))), m)))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(untilJust)  #224 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def streamBuild(phi: _coconut.typing.Callable[[T.Any, T.Any, T.Any], _Any]) -> _Any:  #233 (line in Coconut source)
    """
    streamBuild :: (forall b. (r -> b) -> (m b -> b) -> (f b -> b) -> b) -> Stream f m r
    -- phi is given Return, Effect, and Step
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(phi)(Return, Effect, Step)  #238 (line in Coconut source)


# Eliminating them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamBuild)  #233 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def inspect(stream: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    inspect :: Monad m => Stream f m r -> m (Either r (f (Stream f m r)))
    -- runs a stream until its first step, or its result
    """  #248 (line in Coconut source)
    _coconut_case_match_to_1 = expose(stream)  #249 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #250 (line in Coconut source)
    if TYPE_CHECKING:  #250 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #250 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #250 (line in Coconut source)
        r = _coconut_sentinel  #250 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Return):  #250 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_case_match_to_1, Return, 'Return', 1)  #250 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #250 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_21[0]  #250 (line in Coconut source)
            _coconut_case_match_check_1 = True  #250 (line in Coconut source)
    if _coconut_case_match_check_1:  #250 (line in Coconut source)
        r = _coconut_match_set_name_r  #250 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #250 (line in Coconut source)
        return _coconut_tail_call_of(pure)(Left(r))  #251 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #252 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #252 (line in Coconut source)
            layer = _coconut_sentinel  #252 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Step):  #252 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_data_fields(_coconut_case_match_to_1, Step, 'Step', 1)  #252 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #252 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_22[0]  #252 (line in Coconut source)
                _coconut_case_match_check_1 = True  #252 (line in Coconut source)
        if _coconut_case_match_check_1:  #252 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #252 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #252 (line in Coconut source)
            return _coconut_tail_call_of(pure)(Right(layer))  #253 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        if TYPE_CHECKING:  #254 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #254 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #254 (line in Coconut source)
            m = _coconut_sentinel  #254 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Effect):  #254 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_data_fields(_coconut_case_match_to_1, Effect, 'Effect', 1)  #254 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #254 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23[0]  #254 (line in Coconut source)
                _coconut_case_match_check_1 = True  #254 (line in Coconut source)
        if _coconut_case_match_check_1:  #254 (line in Coconut source)
            m = _coconut_match_set_name_m  #254 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #254 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, inspect)  #255 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #249 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Return) or _coconut.isinstance(_coconut_case_match_to_1, Step) or _coconut.isinstance(_coconut_case_match_to_1, Effect):  #249 (line in Coconut source)
                _coconut.match_already_handled()  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #249 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inspect)  #244 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def destroy(  #258 (line in Coconut source)
    stream: T.Any, construct: _coconut.typing.Callable[[T.Any], T.Any], the_effect: _coconut.typing.Callable[[T.Any], T.Any], done: _coconut.typing.Callable[[T.Any], T.Any]  #259 (line in Coconut source)
    ) -> T.Any:  #260 (line in Coconut source)
    """
    destroy :: (Functor f, Monad m) => Stream f m r -> (f b -> b) -> (m b -> b) -> (r -> b) -> b
    -- replaces a stream's constructors
    """  #264 (line in Coconut source)
    rec = _coconut_complex_partial(destroy, {1: construct, 2: the_effect, 3: done}, 4, ())  #265 (line in Coconut source)
    _coconut_case_match_to_2 = expose(stream)  #266 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #267 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #267 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #267 (line in Coconut source)
        r = _coconut_sentinel  #267 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Return):  #267 (line in Coconut source)
        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_case_match_to_2, Return, 'Return', 1)  #267 (line in Coconut source)
        if _coconut_match_temp_24 is not None:  #267 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_24[0]  #267 (line in Coconut source)
            _coconut_case_match_check_2 = True  #267 (line in Coconut source)
    if _coconut_case_match_check_2:  #267 (line in Coconut source)
        r = _coconut_match_set_name_r  #267 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #267 (line in Coconut source)
        return _coconut_tail_call_of(done)(r)  #268 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #269 (line in Coconut source)
        if TYPE_CHECKING:  #269 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #269 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #269 (line in Coconut source)
            layer = _coconut_sentinel  #269 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Step):  #269 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_data_fields(_coconut_case_match_to_2, Step, 'Step', 1)  #269 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #269 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_25[0]  #269 (line in Coconut source)
                _coconut_case_match_check_2 = True  #269 (line in Coconut source)
        if _coconut_case_match_check_2:  #269 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #269 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #269 (line in Coconut source)
            return _coconut_tail_call_of(construct)(fmap(rec, layer))  #270 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #271 (line in Coconut source)
        if TYPE_CHECKING:  #271 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #271 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #271 (line in Coconut source)
            m = _coconut_sentinel  #271 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Effect):  #271 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_case_match_to_2, Effect, 'Effect', 1)  #271 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #271 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_26[0]  #271 (line in Coconut source)
                _coconut_case_match_check_2 = True  #271 (line in Coconut source)
        if _coconut_case_match_check_2:  #271 (line in Coconut source)
            m = _coconut_match_set_name_m  #271 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #271 (line in Coconut source)
            return _coconut_tail_call_of(the_effect)(fmap(rec, m))  #272 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #266 (line in Coconut source)
        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #266 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, Return) or _coconut.isinstance(_coconut_case_match_to_2, Step) or _coconut.isinstance(_coconut_case_match_to_2, Effect):  #266 (line in Coconut source)
                _coconut.match_already_handled()  #266 (line in Coconut source)
            else:  #266 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #266 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #266 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroy)  #258 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def streamFold(done: _coconut.typing.Callable[[T.Any], T.Any], the_effect: _coconut.typing.Callable[[T.Any], T.Any], construct: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #275 (line in Coconut source)
    """
    streamFold :: (Functor f, Monad m) => (r -> b) -> (m b -> b) -> (f b -> b) -> Stream f m r -> b
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(destroy)(stream, construct, the_effect, done)  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(streamFold)  #275 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def iterT(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    iterT :: (Functor f, Monad m) => (f (m a) -> m a) -> Stream f m a -> m a
    """  #285 (line in Coconut source)
    _coconut_case_match_to_3 = expose(stream)  #286 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #287 (line in Coconut source)
    if TYPE_CHECKING:  #287 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #287 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #287 (line in Coconut source)
        r = _coconut_sentinel  #287 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Return):  #287 (line in Coconut source)
        _coconut_match_temp_27 = _coconut_match_data_fields(_coconut_case_match_to_3, Return, 'Return', 1)  #287 (line in Coconut source)
        if _coconut_match_temp_27 is not None:  #287 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_27[0]  #287 (line in Coconut source)
            _coconut_case_match_check_3 = True  #287 (line in Coconut source)
    if _coconut_case_match_check_3:  #287 (line in Coconut source)
        r = _coconut_match_set_name_r  #287 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #287 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #288 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #289 (line in Coconut source)
        if TYPE_CHECKING:  #289 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #289 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #289 (line in Coconut source)
            layer = _coconut_sentinel  #289 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Step):  #289 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_case_match_to_3, Step, 'Step', 1)  #289 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #289 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_28[0]  #289 (line in Coconut source)
                _coconut_case_match_check_3 = True  #289 (line in Coconut source)
        if _coconut_case_match_check_3:  #289 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #289 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #289 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterT, func), layer))  #290 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #291 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #291 (line in Coconut source)
            m = _coconut_sentinel  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, Effect):  #291 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_data_fields(_coconut_case_match_to_3, Effect, 'Effect', 1)  #291 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #291 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_29[0]  #291 (line in Coconut source)
                _coconut_case_match_check_3 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_3:  #291 (line in Coconut source)
            m = _coconut_match_set_name_m  #291 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #291 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, _coconut_partial(iterT, func))  #292 (line in Coconut source)


    if _coconut_case_match_check_3 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #286 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, Return) or _coconut.isinstance(_coconut_case_match_to_3, Step) or _coconut.isinstance(_coconut_case_match_to_3, Effect):  #286 (line in Coconut source)
                _coconut.match_already_handled()  #286 (line in Coconut source)
            else:  #286 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_3)  #286 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_3)  #286 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterT)  #282 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def iterTM(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #295 (line in Coconut source)
    """
    iterTM :: (Functor f, Monad m, MonadTrans t, Monad (t m)) => (f (t m a) -> t m a) -> Stream f m a -> t m a
    """  #298 (line in Coconut source)
    _coconut_case_match_to_4 = expose(stream)  #299 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #300 (line in Coconut source)
    if TYPE_CHECKING:  #300 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #300 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #300 (line in Coconut source)
        r = _coconut_sentinel  #300 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, Return):  #300 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_4, Return, 'Return', 1)  #300 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #300 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_30[0]  #300 (line in Coconut source)
            _coconut_case_match_check_4 = True  #300 (line in Coconut source)
    if _coconut_case_match_check_4:  #300 (line in Coconut source)
        r = _coconut_match_set_name_r  #300 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #300 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #301 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #302 (line in Coconut source)
        if TYPE_CHECKING:  #302 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #302 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #302 (line in Coconut source)
            layer = _coconut_sentinel  #302 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Step):  #302 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_4, Step, 'Step', 1)  #302 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #302 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_31[0]  #302 (line in Coconut source)
                _coconut_case_match_check_4 = True  #302 (line in Coconut source)
        if _coconut_case_match_check_4:  #302 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #302 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #302 (line in Coconut source)
            return _coconut_tail_call_of(func)(fmap(_coconut_partial(iterTM, func), layer))  #303 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #304 (line in Coconut source)
        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #304 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #304 (line in Coconut source)
            m = _coconut_sentinel  #304 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, Effect):  #304 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_data_fields(_coconut_case_match_to_4, Effect, 'Effect', 1)  #304 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #304 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_32[0]  #304 (line in Coconut source)
                _coconut_case_match_check_4 = True  #304 (line in Coconut source)
        if _coconut_case_match_check_4:  #304 (line in Coconut source)
            m = _coconut_match_set_name_m  #304 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #304 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(lift(m), _coconut_partial(iterTM, func))  #305 (line in Coconut source)


    if _coconut_case_match_check_4 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #299 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Return) or _coconut.isinstance(_coconut_case_match_to_4, Step) or _coconut.isinstance(_coconut_case_match_to_4, Effect):  #299 (line in Coconut source)
                _coconut.match_already_handled()  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_4)  #299 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_4)  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterTM)  #295 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def run(stream: T.Any) -> T.Any:  #308 (line in Coconut source)
    """
    run :: Monad m => Stream m m r -> m r
    -- runs a stream whose steps are actions too
    """  #312 (line in Coconut source)
    _coconut_case_match_to_5 = expose(stream)  #313 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #314 (line in Coconut source)
    if TYPE_CHECKING:  #314 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #314 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #314 (line in Coconut source)
        r = _coconut_sentinel  #314 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Return):  #314 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_5, Return, 'Return', 1)  #314 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #314 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_33[0]  #314 (line in Coconut source)
            _coconut_case_match_check_5 = True  #314 (line in Coconut source)
    if _coconut_case_match_check_5:  #314 (line in Coconut source)
        r = _coconut_match_set_name_r  #314 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #314 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #315 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #316 (line in Coconut source)
        if TYPE_CHECKING:  #316 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #316 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #316 (line in Coconut source)
            m = _coconut_sentinel  #316 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Step):  #316 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_data_fields(_coconut_case_match_to_5, Step, 'Step', 1)  #316 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #316 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_34[0]  #316 (line in Coconut source)
                _coconut_case_match_check_5 = True  #316 (line in Coconut source)
        if _coconut_case_match_check_5:  #316 (line in Coconut source)
            m = _coconut_match_set_name_m  #316 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #316 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #317 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #318 (line in Coconut source)
        if TYPE_CHECKING:  #318 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #318 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #318 (line in Coconut source)
            m = _coconut_sentinel  #318 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Effect):  #318 (line in Coconut source)
            _coconut_match_temp_35 = _coconut_match_data_fields(_coconut_case_match_to_5, Effect, 'Effect', 1)  #318 (line in Coconut source)
            if _coconut_match_temp_35 is not None:  #318 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_35[0]  #318 (line in Coconut source)
                _coconut_case_match_check_5 = True  #318 (line in Coconut source)
        if _coconut_case_match_check_5:  #318 (line in Coconut source)
            m = _coconut_match_set_name_m  #318 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #318 (line in Coconut source)
            return _coconut_tail_call_of(onwards)(m, run)  #319 (line in Coconut source)


    if _coconut_case_match_check_5 is False:  #313 (line in Coconut source)
        if TYPE_CHECKING:  #313 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #313 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_5, Return) or _coconut.isinstance(_coconut_case_match_to_5, Step) or _coconut.isinstance(_coconut_case_match_to_5, Effect):  #313 (line in Coconut source)
                _coconut.match_already_handled()  #313 (line in Coconut source)
            else:  #313 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_5)  #313 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_5)  #313 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #308 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def mapsM_(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> T.Any:  #322 (line in Coconut source)
    """
    mapsM_ :: (Functor f, Monad m) => (forall x. f x -> m x) -> Stream f m r -> m r
    -- runs an action for each step
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(run)(maps(func, stream))  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM_)  #322 (line in Coconut source)


def concats(stream: T.Any) -> _Any:  #330 (line in Coconut source)
    """
    concats :: (Monad m, Functor f) => Stream (Stream f m) m r -> Stream f m r
    -- joins a stream of streams
    """  #334 (line in Coconut source)
    return Delay(lambda: _concats(expose(stream)))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concats)  #330 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    def _concats(stream: _Any) -> _Any:  #338 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #339 (line in Coconut source)
    def _concats(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #338 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #338 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #338 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #338 (line in Coconut source)
        if not _coconut_match_check_3:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #340 (line in Coconut source)
                inner = _coconut_sentinel  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, Step):  #340 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_36, Step, 'Step', 1)  #340 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_inner = _coconut_match_temp_37[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_3 = True  #340 (line in Coconut source)
            if _coconut_match_check_3:  #340 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #340 (line in Coconut source)

                return _coconut_tail_call_of((bind))(asStream(inner), concats)  #340 (line in Coconut source)

        if not _coconut_match_check_3:  #341 (line in Coconut source)
            if TYPE_CHECKING:  #341 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #341 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #341 (line in Coconut source)
                m = _coconut_sentinel  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Effect):  #341 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_data_fields(_coconut_match_temp_38, Effect, 'Effect', 1)  #341 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_39[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_3 = True  #341 (line in Coconut source)
            if _coconut_match_check_3:  #341 (line in Coconut source)
                m = _coconut_match_set_name_m  #341 (line in Coconut source)

                return Effect(fmap(concats, m))  #341 (line in Coconut source)

        if not _coconut_match_check_3:  #342 (line in Coconut source)
            if TYPE_CHECKING:  #342 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #342 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #342 (line in Coconut source)
                done = _coconut_sentinel  #342 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #342 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #342 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_40  #342 (line in Coconut source)
                if not _coconut_match_kwargs:  #342 (line in Coconut source)
                    _coconut_match_check_3 = True  #342 (line in Coconut source)
            if _coconut_match_check_3:  #342 (line in Coconut source)
                done = _coconut_match_set_name_done  #342 (line in Coconut source)

                return done  #342 (line in Coconut source)



        if _coconut_match_check_3 is False:  #338 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _concats:', _coconut_match_args, _coconut_match_kwargs)  #338 (line in Coconut source)




@_coconut_tco  #345 (line in Coconut source)
def intercalates(sep: T.Any, stream: T.Any) -> T.Any:  #345 (line in Coconut source)
    """
    intercalates :: (Monad m, Monad (t m), MonadTrans t) => t m x -> Stream (t m) m r -> t m r
    -- concats, with a stream (or an action of another transformer) between
    --  each and the next
    """  #350 (line in Coconut source)
    _coconut_case_match_to_6 = expose(stream)  #351 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #352 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #352 (line in Coconut source)
        r = _coconut_sentinel  #352 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, Return):  #352 (line in Coconut source)
        _coconut_match_temp_41 = _coconut_match_data_fields(_coconut_case_match_to_6, Return, 'Return', 1)  #352 (line in Coconut source)
        if _coconut_match_temp_41 is not None:  #352 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_41[0]  #352 (line in Coconut source)
            _coconut_case_match_check_6 = True  #352 (line in Coconut source)
    if _coconut_case_match_check_6:  #352 (line in Coconut source)
        r = _coconut_match_set_name_r  #352 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #352 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #353 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #354 (line in Coconut source)
        if TYPE_CHECKING:  #354 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #354 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #354 (line in Coconut source)
            inner = _coconut_sentinel  #354 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Step):  #354 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_case_match_to_6, Step, 'Step', 1)  #354 (line in Coconut source)
            if _coconut_match_temp_42 is not None:  #354 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_42[0]  #354 (line in Coconut source)
                _coconut_case_match_check_6 = True  #354 (line in Coconut source)
        if _coconut_case_match_check_6:  #354 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #354 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #354 (line in Coconut source)
            return _coconut_tail_call_of((bind))(inner, _coconut_partial(_intercalate_rest, sep))  #355 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #356 (line in Coconut source)
        if TYPE_CHECKING:  #356 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #356 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #356 (line in Coconut source)
            m = _coconut_sentinel  #356 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, Effect):  #356 (line in Coconut source)
            _coconut_match_temp_43 = _coconut_match_data_fields(_coconut_case_match_to_6, Effect, 'Effect', 1)  #356 (line in Coconut source)
            if _coconut_match_temp_43 is not None:  #356 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_43[0]  #356 (line in Coconut source)
                _coconut_case_match_check_6 = True  #356 (line in Coconut source)
        if _coconut_case_match_check_6:  #356 (line in Coconut source)
            m = _coconut_match_set_name_m  #356 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #356 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(intercalates, sep))  #357 (line in Coconut source)


    if _coconut_case_match_check_6 is False:  #351 (line in Coconut source)
        if TYPE_CHECKING:  #351 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #351 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, Return) or _coconut.isinstance(_coconut_case_match_to_6, Step) or _coconut.isinstance(_coconut_case_match_to_6, Effect):  #351 (line in Coconut source)
                _coconut.match_already_handled()  #351 (line in Coconut source)
            else:  #351 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_6)  #351 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_6)  #351 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalates)  #345 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _intercalate_rest(sep: T.Any, stream: T.Any) -> T.Any:  #360 (line in Coconut source)
    _coconut_case_match_to_7 = expose(stream)  #361 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #362 (line in Coconut source)
    if TYPE_CHECKING:  #362 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #362 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #362 (line in Coconut source)
        r = _coconut_sentinel  #362 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Return):  #362 (line in Coconut source)
        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_case_match_to_7, Return, 'Return', 1)  #362 (line in Coconut source)
        if _coconut_match_temp_44 is not None:  #362 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_44[0]  #362 (line in Coconut source)
            _coconut_case_match_check_7 = True  #362 (line in Coconut source)
    if _coconut_case_match_check_7:  #362 (line in Coconut source)
        r = _coconut_match_set_name_r  #362 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #362 (line in Coconut source)
        return _coconut_tail_call_of(pure)(r)  #363 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #364 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #364 (line in Coconut source)
            inner = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Step):  #364 (line in Coconut source)
            _coconut_match_temp_45 = _coconut_match_data_fields(_coconut_case_match_to_7, Step, 'Step', 1)  #364 (line in Coconut source)
            if _coconut_match_temp_45 is not None:  #364 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_45[0]  #364 (line in Coconut source)
                _coconut_case_match_check_7 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_7:  #364 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #364 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #364 (line in Coconut source)
            return _coconut_tail_call_of((bind))(((bind)(sep, (lambda _: inner))), _coconut_partial(_intercalate_rest, sep))  #365 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #366 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #366 (line in Coconut source)
            m = _coconut_sentinel  #366 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, Effect):  #366 (line in Coconut source)
            _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_case_match_to_7, Effect, 'Effect', 1)  #366 (line in Coconut source)
            if _coconut_match_temp_46 is not None:  #366 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_46[0]  #366 (line in Coconut source)
                _coconut_case_match_check_7 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_7:  #366 (line in Coconut source)
            m = _coconut_match_set_name_m  #366 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #366 (line in Coconut source)
            return _coconut_tail_call_of((bind))(lift(m), _coconut_partial(_intercalate_rest, sep))  #367 (line in Coconut source)


# Transforming them:


    if _coconut_case_match_check_7 is False:  #361 (line in Coconut source)
        if TYPE_CHECKING:  #361 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #361 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_7, Return) or _coconut.isinstance(_coconut_case_match_to_7, Step) or _coconut.isinstance(_coconut_case_match_to_7, Effect):  #361 (line in Coconut source)
                _coconut.match_already_handled()  #361 (line in Coconut source)
            else:  #361 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_7)  #361 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_7)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_intercalate_rest)  #360 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def maps(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #373 (line in Coconut source)
    """
    maps :: (Monad m, Functor f) => (forall x. f x -> g x) -> Stream f m r -> Stream g m r
    -- changes each step
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(maps, phi), _coconut_base_compose(phi, (Step, 0, False)), stream)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maps)  #373 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def mapsM(phi: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #381 (line in Coconut source)
    """
    mapsM :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
    -- changes each step with an action
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(mapsM, phi), lambda layer: Effect(fmap(Step, phi(layer))), stream)  #386 (line in Coconut source)


#: mapped :: (Monad m, Functor f) => (forall x. f x -> m (g x)) -> Stream f m r -> Stream g m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapsM)  #381 (line in Coconut source)


mapped = mapsM  #390 (line in Coconut source)

# (these only differ from the ones above in which functor they need to be able to map over)
mapsPost = maps  #393 (line in Coconut source)
mapsMPost = mapsM  #394 (line in Coconut source)
mappedPost = mapsM  #395 (line in Coconut source)
hoistUnexposed = hoist  #396 (line in Coconut source)


@_coconut_tco  #399 (line in Coconut source)
def _embed(func: _coconut.typing.Callable[[T.Any], T.Any], stream: T.Any) -> _Any:  #399 (line in Coconut source)
    return _coconut_tail_call_of(through)(_coconut_partial(_embed, func), Step, stream, lambda m: (bind)(func(m), _coconut_partial(_embed, func)))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_embed)  #399 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def decompose(stream: T.Any) -> _Any:  #403 (line in Coconut source)
    """
    decompose :: (Monad m, Functor f) => Stream (Compose m f) m r -> Stream f m r
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(mapsM)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), stream)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompose)  #403 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def distribute(stream: T.Any) -> T.Any:  #410 (line in Coconut source)
    """
    distribute :: (Monad m, Functor f, MonadTrans t, MFunctor t, Monad (t (Stream f m))) => Stream f (t m) r -> t (Stream f m) r
    -- moves the stream inside of the transformer that its actions are in
    """  #414 (line in Coconut source)
    _coconut_case_match_to_8 = expose(stream)  #415 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #416 (line in Coconut source)
    if TYPE_CHECKING:  #416 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #416 (line in Coconut source)
        _coconut_match_set_name_r = _coconut_sentinel  #416 (line in Coconut source)
        r = _coconut_sentinel  #416 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Return):  #416 (line in Coconut source)
        _coconut_match_temp_47 = _coconut_match_data_fields(_coconut_case_match_to_8, Return, 'Return', 1)  #416 (line in Coconut source)
        if _coconut_match_temp_47 is not None:  #416 (line in Coconut source)
            _coconut_match_set_name_r = _coconut_match_temp_47[0]  #416 (line in Coconut source)
            _coconut_case_match_check_8 = True  #416 (line in Coconut source)
    if _coconut_case_match_check_8:  #416 (line in Coconut source)
        r = _coconut_match_set_name_r  #416 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #416 (line in Coconut source)
        return _coconut_tail_call_of(lift)(Return(r))  #417 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #418 (line in Coconut source)
        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #418 (line in Coconut source)
            _coconut_match_set_name_layer = _coconut_sentinel  #418 (line in Coconut source)
            layer = _coconut_sentinel  #418 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Step):  #418 (line in Coconut source)
            _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_case_match_to_8, Step, 'Step', 1)  #418 (line in Coconut source)
            if _coconut_match_temp_48 is not None:  #418 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_match_temp_48[0]  #418 (line in Coconut source)
                _coconut_case_match_check_8 = True  #418 (line in Coconut source)
        if _coconut_case_match_check_8:  #418 (line in Coconut source)
            layer = _coconut_match_set_name_layer  #418 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #418 (line in Coconut source)
            return _coconut_tail_call_of(join)(lift(Step(fmap(_coconut_base_compose(distribute, (Return, 0, False)), layer))))  #419 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #420 (line in Coconut source)
        if TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #420 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #420 (line in Coconut source)
            m = _coconut_sentinel  #420 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, Effect):  #420 (line in Coconut source)
            _coconut_match_temp_49 = _coconut_match_data_fields(_coconut_case_match_to_8, Effect, 'Effect', 1)  #420 (line in Coconut source)
            if _coconut_match_temp_49 is not None:  #420 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_49[0]  #420 (line in Coconut source)
                _coconut_case_match_check_8 = True  #420 (line in Coconut source)
        if _coconut_case_match_check_8:  #420 (line in Coconut source)
            m = _coconut_match_set_name_m  #420 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #420 (line in Coconut source)
            return _coconut_tail_call_of((bind))(hoist(lift, m), distribute)  #421 (line in Coconut source)


# Splitting them:


    if _coconut_case_match_check_8 is False:  #415 (line in Coconut source)
        if TYPE_CHECKING:  #415 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #415 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_8, Return) or _coconut.isinstance(_coconut_case_match_to_8, Step) or _coconut.isinstance(_coconut_case_match_to_8, Effect):  #415 (line in Coconut source)
                _coconut.match_already_handled()  #415 (line in Coconut source)
            else:  #415 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_8)  #415 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_8)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(distribute)  #410 (line in Coconut source)


def splitsAt(n: int, stream: T.Any) -> _Any:  #427 (line in Coconut source)
    """
    splitsAt :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Stream f m r)
    -- the first n steps, resulting in the rest
    """  #431 (line in Coconut source)
    return Return(asStream(stream)) if n <= 0 else Delay(lambda: _splits_at(n, expose(stream)))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitsAt)  #427 (line in Coconut source)


if TYPE_CHECKING:  #435 (line in Coconut source)
    def _splits_at(n: int, stream: _Any) -> _Any:  #435 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #435 (line in Coconut source)
else:  #435 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #435 (line in Coconut source)
    def _splits_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #435 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #435 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #435 (line in Coconut source)

        if TYPE_CHECKING:  #435 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #435 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #435 (line in Coconut source)
        if not _coconut_match_check_4:  #437 (line in Coconut source)
            if TYPE_CHECKING:  #437 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #437 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #437 (line in Coconut source)
                n = _coconut_sentinel  #437 (line in Coconut source)
                layer = _coconut_sentinel  #437 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #437 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, Step):  #437 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_data_fields(_coconut_match_temp_50, Step, 'Step', 1)  #437 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_51[0]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_4 = True  #437 (line in Coconut source)
            if _coconut_match_check_4:  #437 (line in Coconut source)
                n = _coconut_match_set_name_n  #437 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #437 (line in Coconut source)

                return Step(fmap(_coconut_partial(splitsAt, n - 1), layer))  #437 (line in Coconut source)

        if not _coconut_match_check_4:  #438 (line in Coconut source)
            if TYPE_CHECKING:  #438 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #438 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #438 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #438 (line in Coconut source)
                n = _coconut_sentinel  #438 (line in Coconut source)
                m = _coconut_sentinel  #438 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #438 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, Effect):  #438 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_data_fields(_coconut_match_temp_52, Effect, 'Effect', 1)  #438 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #438 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_53[0]  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_4 = True  #438 (line in Coconut source)
            if _coconut_match_check_4:  #438 (line in Coconut source)
                n = _coconut_match_set_name_n  #438 (line in Coconut source)
                m = _coconut_match_set_name_m  #438 (line in Coconut source)

                return Effect(fmap(_coconut_partial(splitsAt, n), m))  #438 (line in Coconut source)

        if not _coconut_match_check_4:  #439 (line in Coconut source)
            if TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #439 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #439 (line in Coconut source)
                done = _coconut_sentinel  #439 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #439 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #439 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_54  #439 (line in Coconut source)
                if not _coconut_match_kwargs:  #439 (line in Coconut source)
                    _coconut_match_check_4 = True  #439 (line in Coconut source)
            if _coconut_match_check_4:  #439 (line in Coconut source)
                done = _coconut_match_set_name_done  #439 (line in Coconut source)

                return Return(done)  #439 (line in Coconut source)



        if _coconut_match_check_4 is False:  #435 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _splits_at:', _coconut_match_args, _coconut_match_kwargs)  #435 (line in Coconut source)




@_coconut_tco  #442 (line in Coconut source)
def takes(n: int, stream: T.Any) -> _Any:  #442 (line in Coconut source)
    """
    takes :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m ()
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(const(()), splitsAt(n, stream))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takes)  #442 (line in Coconut source)


def chunksOf(n: int, stream: T.Any) -> _Any:  #449 (line in Coconut source)
    """
    chunksOf :: (Monad m, Functor f) => Int -> Stream f m r -> Stream (Stream f m) m r
    -- a stream of streams, each of n steps
    """  #453 (line in Coconut source)
    return Delay(lambda: _chunks_of(n, expose(stream)))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(chunksOf)  #449 (line in Coconut source)


if TYPE_CHECKING:  #457 (line in Coconut source)
    def _chunks_of(n: int, stream: _Any) -> _Any:  #457 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #457 (line in Coconut source)
else:  #457 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #457 (line in Coconut source)
    def _chunks_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #457 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #457 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #457 (line in Coconut source)

        if TYPE_CHECKING:  #457 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #457 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #457 (line in Coconut source)
        if not _coconut_match_check_5:  #459 (line in Coconut source)
            if TYPE_CHECKING:  #459 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #459 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #459 (line in Coconut source)
                n = _coconut_sentinel  #459 (line in Coconut source)
                layer = _coconut_sentinel  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #459 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #459 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[1]  #459 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Step):  #459 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_data_fields(_coconut_match_temp_55, Step, 'Step', 1)  #459 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #459 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_56[0]  #459 (line in Coconut source)
                        if not _coconut_match_kwargs:  #459 (line in Coconut source)
                            _coconut_match_check_5 = True  #459 (line in Coconut source)
            if _coconut_match_check_5:  #459 (line in Coconut source)
                n = _coconut_match_set_name_n  #459 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #459 (line in Coconut source)

                return Step(fmap(_coconut_partial(chunksOf, n), Step(fmap(_coconut_partial(splitsAt, n - 1), layer))))  #459 (line in Coconut source)

        if not _coconut_match_check_5:  #460 (line in Coconut source)
            if TYPE_CHECKING:  #460 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #460 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #460 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #460 (line in Coconut source)
                n = _coconut_sentinel  #460 (line in Coconut source)
                m = _coconut_sentinel  #460 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #460 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #460 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1]  #460 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_57, Effect):  #460 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_data_fields(_coconut_match_temp_57, Effect, 'Effect', 1)  #460 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #460 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_58[0]  #460 (line in Coconut source)
                        if not _coconut_match_kwargs:  #460 (line in Coconut source)
                            _coconut_match_check_5 = True  #460 (line in Coconut source)
            if _coconut_match_check_5:  #460 (line in Coconut source)
                n = _coconut_match_set_name_n  #460 (line in Coconut source)
                m = _coconut_match_set_name_m  #460 (line in Coconut source)

                return Effect(fmap(_coconut_partial(chunksOf, n), m))  #460 (line in Coconut source)

        if not _coconut_match_check_5:  #461 (line in Coconut source)
            if TYPE_CHECKING:  #461 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #461 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #461 (line in Coconut source)
                done = _coconut_sentinel  #461 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #461 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #461 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_59  #461 (line in Coconut source)
                if not _coconut_match_kwargs:  #461 (line in Coconut source)
                    _coconut_match_check_5 = True  #461 (line in Coconut source)
            if _coconut_match_check_5:  #461 (line in Coconut source)
                done = _coconut_match_set_name_done  #461 (line in Coconut source)

                return done  #461 (line in Coconut source)



        if _coconut_match_check_5 is False:  #457 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _chunks_of:', _coconut_match_args, _coconut_match_kwargs)  #457 (line in Coconut source)




def cutoff(n: int, stream: T.Any) -> _Any:  #464 (line in Coconut source)
    """
    cutoff :: (Monad m, Functor f) => Int -> Stream f m r -> Stream f m (Maybe r)
    -- at most n steps, resulting in Nothing if there were more
    """  #468 (line in Coconut source)
    return Return(nothing) if n == 0 else Delay(lambda: _cutoff(n, expose(stream)))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cutoff)  #464 (line in Coconut source)


if TYPE_CHECKING:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    def _cutoff(n: int, stream: _Any) -> _Any:  #472 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #472 (line in Coconut source)
else:  #472 (line in Coconut source)
    @_coconut_tco  #472 (line in Coconut source)
    @_coconut_match_params('2 n, stream', {"n": 'int', "stream": '_Any', "return": '_Any'})  #473 (line in Coconut source)
    def _cutoff(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #472 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #472 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #472 (line in Coconut source)

        if TYPE_CHECKING:  #472 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #472 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #472 (line in Coconut source)
        if not _coconut_match_check_6:  #474 (line in Coconut source)
            if TYPE_CHECKING:  #474 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #474 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #474 (line in Coconut source)
                n = _coconut_sentinel  #474 (line in Coconut source)
                layer = _coconut_sentinel  #474 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #474 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #474 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, Step):  #474 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_data_fields(_coconut_match_temp_60, Step, 'Step', 1)  #474 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #474 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_61[0]  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_6 = True  #474 (line in Coconut source)
            if _coconut_match_check_6:  #474 (line in Coconut source)
                n = _coconut_match_set_name_n  #474 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #474 (line in Coconut source)

                return Step(fmap(_coconut_partial(cutoff, n - 1), layer))  #474 (line in Coconut source)

        if not _coconut_match_check_6:  #475 (line in Coconut source)
            if TYPE_CHECKING:  #475 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #475 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #475 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #475 (line in Coconut source)
                n = _coconut_sentinel  #475 (line in Coconut source)
                m = _coconut_sentinel  #475 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("n" not in _coconut_match_kwargs):  #475 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_args[0]  #475 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #475 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, Effect):  #475 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_data_fields(_coconut_match_temp_62, Effect, 'Effect', 1)  #475 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #475 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_63[0]  #475 (line in Coconut source)
                        if not _coconut_match_kwargs:  #475 (line in Coconut source)
                            _coconut_match_check_6 = True  #475 (line in Coconut source)
            if _coconut_match_check_6:  #475 (line in Coconut source)
                n = _coconut_match_set_name_n  #475 (line in Coconut source)
                m = _coconut_match_set_name_m  #475 (line in Coconut source)

                return Effect(fmap(_coconut_partial(cutoff, n), m))  #475 (line in Coconut source)

        if not _coconut_match_check_6:  #476 (line in Coconut source)
            if TYPE_CHECKING:  #476 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #476 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #476 (line in Coconut source)
                done = _coconut_sentinel  #476 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("done" in _coconut_match_kwargs)):  #476 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("done")  #476 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_64  #476 (line in Coconut source)
                if not _coconut_match_kwargs:  #476 (line in Coconut source)
                    _coconut_match_check_6 = True  #476 (line in Coconut source)
            if _coconut_match_check_6:  #476 (line in Coconut source)
                done = _coconut_match_set_name_done  #476 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(Just, done)  #476 (line in Coconut source)



        if _coconut_match_check_6 is False:  #472 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cutoff:', _coconut_match_args, _coconut_match_kwargs)  #472 (line in Coconut source)




def groups(stream: T.Any) -> _Any:  #479 (line in Coconut source)
    """
    groups :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream (Sum (Stream f m) (Stream g m)) m r
    -- puts consecutive steps of the same kind together
    """  #483 (line in Coconut source)
    return Delay(lambda: _groups(expose(stream)))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groups)  #479 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    def _groups(stream: _Any) -> _Any:  #487 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #487 (line in Coconut source)
else:  #487 (line in Coconut source)
    @_coconut_match_params('1 stream', {"stream": '_Any', "return": '_Any'})  #487 (line in Coconut source)
    def _groups(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        if TYPE_CHECKING:  #487 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #487 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #487 (line in Coconut source)
        if not _coconut_match_check_7:  #489 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #489 (line in Coconut source)
            if TYPE_CHECKING:  #489 (line in Coconut source)
                _coconut_match_set_name_whole = _coconut_sentinel  #489 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_sentinel  #489 (line in Coconut source)
                whole = _coconut_sentinel  #489 (line in Coconut source)
                side = _coconut_sentinel  #489 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("whole" in _coconut_match_kwargs)):  #489 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("whole")  #489 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_65, Step):  #489 (line in Coconut source)
                    _coconut_match_set_name_whole = _coconut_match_temp_65  #489 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_data_fields(_coconut_match_temp_65, Step, 'Step', 1)  #489 (line in Coconut source)
                    if (_coconut_match_temp_66 is not None) and ((isinstance)(_coconut_match_temp_66[0], (InL, InR))):  #489 (line in Coconut source)
                        _coconut_match_set_name_side = _coconut_match_temp_66[0]  #489 (line in Coconut source)
                        if not _coconut_match_kwargs:  #489 (line in Coconut source)
                            _coconut_match_check_7 = True  #489 (line in Coconut source)
            if _coconut_match_check_7:  #489 (line in Coconut source)
                whole = _coconut_match_set_name_whole  #489 (line in Coconut source)
                side = _coconut_match_set_name_side  #489 (line in Coconut source)

                return Step(type(side)(fmap(groups, _only(type(side), whole))))  #489 (line in Coconut source)

        if not _coconut_match_check_7:  #490 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #490 (line in Coconut source)
            if TYPE_CHECKING:  #490 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #490 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #490 (line in Coconut source)
                m = _coconut_sentinel  #490 (line in Coconut source)
            if _coconut_match_args_len == 1:  #490 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #490 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, Effect):  #490 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_data_fields(_coconut_match_temp_67, Effect, 'Effect', 1)  #490 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #490 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_68[0]  #490 (line in Coconut source)
                        if not _coconut_match_kwargs:  #490 (line in Coconut source)
                            _coconut_match_check_7 = True  #490 (line in Coconut source)
            if _coconut_match_check_7:  #490 (line in Coconut source)
                m = _coconut_match_set_name_m  #490 (line in Coconut source)

                return Effect(fmap(groups, m))  #490 (line in Coconut source)

        if not _coconut_match_check_7:  #491 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #491 (line in Coconut source)
            if TYPE_CHECKING:  #491 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #491 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #491 (line in Coconut source)
                done = _coconut_sentinel  #491 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("done" in _coconut_match_kwargs)):  #491 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("done")  #491 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_69  #491 (line in Coconut source)
                if not _coconut_match_kwargs:  #491 (line in Coconut source)
                    _coconut_match_check_7 = True  #491 (line in Coconut source)
            if _coconut_match_check_7:  #491 (line in Coconut source)
                done = _coconut_match_set_name_done  #491 (line in Coconut source)

                return done  #491 (line in Coconut source)



        if _coconut_match_check_7 is False:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _groups:', _coconut_match_args, _coconut_match_kwargs)  #487 (line in Coconut source)




def _only(side: type, stream: T.Any) -> _Any:  #494 (line in Coconut source)
    """The steps of a stream up to the first that's of the other kind, resulting in the rest."""  #495 (line in Coconut source)
    return Delay(lambda: _of_side(side, expose(stream)))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #494 (line in Coconut source)


if TYPE_CHECKING:  #499 (line in Coconut source)
    def _of_side(side: type, stream: _Any) -> _Any:  #499 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #499 (line in Coconut source)
else:  #499 (line in Coconut source)
    @_coconut_match_params('2 side, stream', {"side": 'type', "stream": '_Any', "return": '_Any'})  #499 (line in Coconut source)
    def _of_side(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #499 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #499 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #499 (line in Coconut source)

        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #499 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #499 (line in Coconut source)
        if not _coconut_match_check_8:  #501 (line in Coconut source)
            if TYPE_CHECKING:  #501 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_sentinel  #501 (line in Coconut source)
                _coconut_match_set_name_layer = _coconut_sentinel  #501 (line in Coconut source)
                side = _coconut_sentinel  #501 (line in Coconut source)
                layer = _coconut_sentinel  #501 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #501 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #501 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, Step):  #501 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_data_fields(_coconut_match_temp_70, Step, 'Step', 1)  #501 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #501 (line in Coconut source)
                        _coconut_match_set_name_layer = _coconut_match_temp_71[0]  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_8 = True  #501 (line in Coconut source)
            if _coconut_match_check_8:  #501 (line in Coconut source)
                side = _coconut_match_set_name_side  #501 (line in Coconut source)
                layer = _coconut_match_set_name_layer  #501 (line in Coconut source)
                if (isinstance)(layer, side):  #501 (line in Coconut source)

                    return Step(fmap(_coconut_partial(_only, side), layer.x))  #501 (line in Coconut source)
                else:  #501 (line in Coconut source)
                    _coconut_match_check_8 = False  #501 (line in Coconut source)

        if not _coconut_match_check_8:  #502 (line in Coconut source)
            if TYPE_CHECKING:  #502 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #502 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_sentinel  #502 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #502 (line in Coconut source)
                side = _coconut_sentinel  #502 (line in Coconut source)
                m = _coconut_sentinel  #502 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("side" not in _coconut_match_kwargs):  #502 (line in Coconut source)
                _coconut_match_set_name_side = _coconut_match_args[0]  #502 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #502 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Effect):  #502 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_data_fields(_coconut_match_temp_72, Effect, 'Effect', 1)  #502 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #502 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_73[0]  #502 (line in Coconut source)
                        if not _coconut_match_kwargs:  #502 (line in Coconut source)
                            _coconut_match_check_8 = True  #502 (line in Coconut source)
            if _coconut_match_check_8:  #502 (line in Coconut source)
                side = _coconut_match_set_name_side  #502 (line in Coconut source)
                m = _coconut_match_set_name_m  #502 (line in Coconut source)

                return Effect(fmap(_coconut_partial(_only, side), m))  #502 (line in Coconut source)

        if not _coconut_match_check_8:  #503 (line in Coconut source)
            if TYPE_CHECKING:  #503 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #503 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_sentinel  #503 (line in Coconut source)
                rest = _coconut_sentinel  #503 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #503 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_74  #503 (line in Coconut source)
                if not _coconut_match_kwargs:  #503 (line in Coconut source)
                    _coconut_match_check_8 = True  #503 (line in Coconut source)
            if _coconut_match_check_8:  #503 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #503 (line in Coconut source)

                return Return(rest)  #503 (line in Coconut source)


# Zipping and unzipping them:



        if _coconut_match_check_8 is False:  #499 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _of_side:', _coconut_match_args, _coconut_match_kwargs)  #499 (line in Coconut source)




def zipsWith_(phi: T.Any, first: T.Any, second: T.Any) -> _Any:  #509 (line in Coconut source)
    """
    zipsWith' :: Monad m => (forall x y p. (x -> y -> p) -> f x -> g y -> h p) -> Stream f m r -> Stream g m r -> Stream h m r
    -- phi combines two steps, given a function that combines what comes after them
    """  #513 (line in Coconut source)
    return Delay(lambda: _zips_first(phi, expose(first), second))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith_)  #509 (line in Coconut source)


if TYPE_CHECKING:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    def _zips_first(phi: T.Any, first: _Any, second: _Any) -> _Any:  #517 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #517 (line in Coconut source)
else:  #517 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    @_coconut_match_params('0 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #518 (line in Coconut source)
    def _zips_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #517 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #517 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #517 (line in Coconut source)

        if TYPE_CHECKING:  #517 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #517 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #517 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #517 (line in Coconut source)
        if not _coconut_match_check_9:  #519 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #519 (line in Coconut source)
            if TYPE_CHECKING:  #519 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_sentinel  #519 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #519 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #519 (line in Coconut source)
                phi = _coconut_sentinel  #519 (line in Coconut source)
                first = _coconut_sentinel  #519 (line in Coconut source)
                second = _coconut_sentinel  #519 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("phi" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("first" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #519 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("phi")  #519 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("first")  #519 (line in Coconut source)
                _coconut_match_temp_77 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #519 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Step):  #519 (line in Coconut source)
                    _coconut_match_set_name_phi = _coconut_match_temp_75  #519 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_76  #519 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_data_fields(_coconut_match_temp_76, Step, 'Step', 1)  #519 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_77  #519 (line in Coconut source)
                    if _coconut_match_temp_78 is not None:  #519 (line in Coconut source)
                        if not _coconut_match_kwargs:  #519 (line in Coconut source)
                            _coconut_match_check_9 = True  #519 (line in Coconut source)
            if _coconut_match_check_9:  #519 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #519 (line in Coconut source)
                first = _coconut_match_set_name_first  #519 (line in Coconut source)
                second = _coconut_match_set_name_second  #519 (line in Coconut source)

                return _coconut_tail_call_of(_zips_second)(phi, first, expose(second))  #519 (line in Coconut source)

        if not _coconut_match_check_9:  #520 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #520 (line in Coconut source)
            if TYPE_CHECKING:  #520 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #520 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_sentinel  #520 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #520 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_sentinel  #520 (line in Coconut source)
                phi = _coconut_sentinel  #520 (line in Coconut source)
                m = _coconut_sentinel  #520 (line in Coconut source)
                second = _coconut_sentinel  #520 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("phi" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("second" in _coconut_match_kwargs)):  #520 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #520 (line in Coconut source)
                _coconut_match_temp_79 = _coconut_match_args[1]  #520 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("second")  #520 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_79, Effect):  #520 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_data_fields(_coconut_match_temp_79, Effect, 'Effect', 1)  #520 (line in Coconut source)
                    _coconut_match_set_name_second = _coconut_match_temp_80  #520 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #520 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_81[0]  #520 (line in Coconut source)
                        if not _coconut_match_kwargs:  #520 (line in Coconut source)
                            _coconut_match_check_9 = True  #520 (line in Coconut source)
            if _coconut_match_check_9:  #520 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #520 (line in Coconut source)
                m = _coconut_match_set_name_m  #520 (line in Coconut source)
                second = _coconut_match_set_name_second  #520 (line in Coconut source)

                return Effect(fmap(_coconut_complex_partial(zipsWith_, {0: phi, 2: second}, 3, ()), m))  #520 (line in Coconut source)

        if not _coconut_match_check_9:  #521 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #521 (line in Coconut source)
            if TYPE_CHECKING:  #521 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #521 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #521 (line in Coconut source)
                done = _coconut_sentinel  #521 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #521 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[1]  #521 (line in Coconut source)
                if not _coconut_match_kwargs:  #521 (line in Coconut source)
                    _coconut_match_check_9 = True  #521 (line in Coconut source)
            if _coconut_match_check_9:  #521 (line in Coconut source)
                done = _coconut_match_set_name_done  #521 (line in Coconut source)

                return done  #521 (line in Coconut source)



        if _coconut_match_check_9 is False:  #517 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_first:', _coconut_match_args, _coconut_match_kwargs)  #517 (line in Coconut source)




if TYPE_CHECKING:  #524 (line in Coconut source)
    def _zips_second(phi: T.Any, first: _Any, second: _Any) -> _Any:  #524 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    @_coconut_match_params('3 phi, first, second', {"phi": 'T.Any', "first": '_Any', "second": '_Any', "return": '_Any'})  #524 (line in Coconut source)
    def _zips_second(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #524 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        if TYPE_CHECKING:  #524 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #524 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
        if not _coconut_match_check_10:  #526 (line in Coconut source)
            if TYPE_CHECKING:  #526 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_sentinel  #526 (line in Coconut source)
                _coconut_match_set_name_g = _coconut_sentinel  #526 (line in Coconut source)
                phi = _coconut_sentinel  #526 (line in Coconut source)
                f = _coconut_sentinel  #526 (line in Coconut source)
                g = _coconut_sentinel  #526 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs):  #526 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #526 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1]  #526 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[2]  #526 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_82, Step)) and (_coconut.isinstance(_coconut_match_temp_83, Step)):  #526 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_data_fields(_coconut_match_temp_82, Step, 'Step', 1)  #526 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_data_fields(_coconut_match_temp_83, Step, 'Step', 1)  #526 (line in Coconut source)
                    if (_coconut_match_temp_84 is not None) and (_coconut_match_temp_85 is not None):  #526 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_84[0]  #526 (line in Coconut source)
                        _coconut_match_set_name_g = _coconut_match_temp_85[0]  #526 (line in Coconut source)
                        if not _coconut_match_kwargs:  #526 (line in Coconut source)
                            _coconut_match_check_10 = True  #526 (line in Coconut source)
            if _coconut_match_check_10:  #526 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #526 (line in Coconut source)
                f = _coconut_match_set_name_f  #526 (line in Coconut source)
                g = _coconut_match_set_name_g  #526 (line in Coconut source)

                return Step(phi(_coconut_partial(zipsWith_, phi), f, g))  #526 (line in Coconut source)

        if not _coconut_match_check_10:  #527 (line in Coconut source)
            if TYPE_CHECKING:  #527 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #527 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_sentinel  #527 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_sentinel  #527 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #527 (line in Coconut source)
                phi = _coconut_sentinel  #527 (line in Coconut source)
                first = _coconut_sentinel  #527 (line in Coconut source)
                m = _coconut_sentinel  #527 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("phi" not in _coconut_match_kwargs) and ("first" not in _coconut_match_kwargs):  #527 (line in Coconut source)
                _coconut_match_set_name_phi = _coconut_match_args[0]  #527 (line in Coconut source)
                _coconut_match_set_name_first = _coconut_match_args[1]  #527 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[2]  #527 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, Effect):  #527 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_data_fields(_coconut_match_temp_86, Effect, 'Effect', 1)  #527 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #527 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_87[0]  #527 (line in Coconut source)
                        if not _coconut_match_kwargs:  #527 (line in Coconut source)
                            _coconut_match_check_10 = True  #527 (line in Coconut source)
            if _coconut_match_check_10:  #527 (line in Coconut source)
                phi = _coconut_match_set_name_phi  #527 (line in Coconut source)
                first = _coconut_match_set_name_first  #527 (line in Coconut source)
                m = _coconut_match_set_name_m  #527 (line in Coconut source)

                return Effect(fmap(_coconut_partial(zipsWith_, phi, first), m))  #527 (line in Coconut source)

        if not _coconut_match_check_10:  #528 (line in Coconut source)
            if TYPE_CHECKING:  #528 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #528 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_sentinel  #528 (line in Coconut source)
                done = _coconut_sentinel  #528 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("done" in _coconut_match_kwargs)):  #528 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("done")  #528 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_temp_88  #528 (line in Coconut source)
                if not _coconut_match_kwargs:  #528 (line in Coconut source)
                    _coconut_match_check_10 = True  #528 (line in Coconut source)
            if _coconut_match_check_10:  #528 (line in Coconut source)
                done = _coconut_match_set_name_done  #528 (line in Coconut source)

                return done  #528 (line in Coconut source)



        if _coconut_match_check_10 is False:  #524 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _zips_second:', _coconut_match_args, _coconut_match_kwargs)  #524 (line in Coconut source)




@_coconut_tco  #531 (line in Coconut source)
def zipsWith(phi: _coconut.typing.Callable[[T.Any, T.Any], T.Any], first: T.Any, second: T.Any) -> _Any:  #531 (line in Coconut source)
    """
    zipsWith :: (Monad m, Functor h) => (forall x y. f x -> g y -> h (x, y)) -> Stream f m r -> Stream g m r -> Stream h m r
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, f, g: fmap(lambda both: after(*both), phi(f, g)), first, second)  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipsWith)  #531 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def zips(first: T.Any, second: T.Any) -> _Any:  #538 (line in Coconut source)
    """
    zips :: (Monad m, Functor f, Functor g) => Stream f m r -> Stream g m r -> Stream (Compose f g) m r
    """  #541 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(lambda after, f, g: Compose(fmap(lambda x: fmap(_coconut_partial(after, x), g), f)), first, second)  #542 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zips)  #538 (line in Coconut source)


@_coconut_tco  #545 (line in Coconut source)
def interleaves(first: T.Any, second: T.Any) -> _Any:  #545 (line in Coconut source)
    """
    interleaves :: (Monad m, Applicative h) => Stream h m r -> Stream h m r -> Stream h m r
    -- combines the steps with liftA2, which is what alt does
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(zipsWith_)(liftA2, first, second)  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(interleaves)  #545 (line in Coconut source)


if TYPE_CHECKING:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    def switch(side: Sum) -> Sum:  #553 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #553 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #553 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(side: Sum) -> None:  #553 (line in Coconut source)
        if _coconut.isinstance(side, _coconut.unhandled_data_type(InL, 1)[0] or InL) or _coconut.isinstance(side, _coconut.unhandled_data_type(InR, 1)[0] or InR):  #553 (line in Coconut source)
            pass  #553 (line in Coconut source)
        else:  #553 (line in Coconut source)
            _coconut.match_must_be_total(side)  #553 (line in Coconut source)

else:  #553 (line in Coconut source)
    @_coconut_tco  #553 (line in Coconut source)
    @_coconut_match_params('1 side', {"side": 'Sum', "return": 'Sum'})  #556 (line in Coconut source)
    def switch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #553 (line in Coconut source)
        """
    switch :: Sum f g r -> Sum g f r
    """  #553 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #553 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #553 (line in Coconut source)

        if TYPE_CHECKING:  #553 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #553 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #553 (line in Coconut source)
        if not _coconut_match_check_11:  #558 (line in Coconut source)
            if TYPE_CHECKING:  #558 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #558 (line in Coconut source)
                x = _coconut_sentinel  #558 (line in Coconut source)
            if _coconut_match_args_len == 1:  #558 (line in Coconut source)
                _coconut_match_temp_89 = _coconut_match_args[0]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_89, InL):  #558 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_89, InL, 'InL', 1)  # type: _coconut_matched_fields  #558 (line in Coconut source)
                    if _coconut_match_temp_90 is not None:  #558 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_90[0]  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_11 = True  #558 (line in Coconut source)
            if _coconut_match_check_11:  #558 (line in Coconut source)
                x = _coconut_match_set_name_x  #558 (line in Coconut source)

                return _coconut_tail_call_of(InR)(x)  #558 (line in Coconut source)

        if not _coconut_match_check_11:  #559 (line in Coconut source)
            if TYPE_CHECKING:  #559 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #559 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #559 (line in Coconut source)
                x = _coconut_sentinel  #559 (line in Coconut source)
            if _coconut_match_args_len == 1:  #559 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0]  #559 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_91, InR):  #559 (line in Coconut source)
                    _coconut_match_temp_92 = _coconut_match_fields(_coconut_match_temp_91, InR, 'InR', 1)  # type: _coconut_matched_fields  #559 (line in Coconut source)
                    if _coconut_match_temp_92 is not None:  #559 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_92[0]  #559 (line in Coconut source)
                        if not _coconut_match_kwargs:  #559 (line in Coconut source)
                            _coconut_match_check_11 = True  #559 (line in Coconut source)
            if _coconut_match_check_11:  #559 (line in Coconut source)
                x = _coconut_match_set_name_x  #559 (line in Coconut source)

                return _coconut_tail_call_of(InL)(x)  #559 (line in Coconut source)


# (a stream over another stream gives the outer one's steps as steps, and
# the inner one's as actions, which is what lift makes them)

        if _coconut_match_check_11 is False:  #553 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def switch:', _coconut_match_args, _coconut_match_kwargs)  #553 (line in Coconut source)




@_coconut_tco  #564 (line in Coconut source)
def _split_layers(on_step: _coconut.typing.Callable[[T.Any], _Any], stream: T.Any) -> _Any:  #564 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #564 (line in Coconut source)
        _coconut_partial(_split_layers, on_step), on_step, stream, lambda m: Effect(fmap(_coconut_partial(_split_layers, on_step), Effect(fmap(Return, m)))))  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split_layers)  #564 (line in Coconut source)


@_coconut_tco  #569 (line in Coconut source)
def separate(stream: T.Any) -> _Any:  #569 (line in Coconut source)
    """
    separate :: (Monad m, Functor f, Functor g) => Stream (Sum f g) m r -> Stream f (Stream g m) r
    -- one kind of step over a stream of the other, like partitionEithers
    """  #573 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda side: Step(side.x) if (isinstance)(side, InL) else Effect(yields(side.x)), stream)  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(separate)  #569 (line in Coconut source)


@_coconut_tco  #577 (line in Coconut source)
def unseparate(stream: T.Any) -> _Any:  #577 (line in Coconut source)
    """
    unseparate :: (Monad m, Functor f, Functor g) => Stream f (Stream g) m r -> Stream (Sum f g) m r
    """  #580 (line in Coconut source)
    return _coconut_tail_call_of(through)(unseparate, _coconut_base_compose(InL, (Step, 0, False)), stream, lambda inner: (bind)(maps(InR, inner), unseparate))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unseparate)  #577 (line in Coconut source)


@_coconut_tco  #584 (line in Coconut source)
def unzips(stream: T.Any) -> _Any:  #584 (line in Coconut source)
    """
    unzips :: (Monad m, Functor f, Functor g) => Stream (Compose f g) m r -> Stream f (Stream g m) r
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda both: Step(fmap(_coconut_base_compose(yields, (Effect, 0, False)), both.getCompose)), stream)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzips)  #584 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def expand(ext: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], T.Any], T.Any], stream: T.Any) -> _Any:  #591 (line in Coconut source)
    """
    expand :: (Monad m, Functor f) => (forall a b. (g a -> b) -> f a -> h b) -> Stream f m r -> Stream g (Stream h m) r
    -- divides each step between an outer and an inner stream: Streaming.Prelude's
    --  copy is expand((p, f) => Of(f.elem, p(Of(f.elem, f.rest))))
    """  #596 (line in Coconut source)
    return _coconut_tail_call_of(_split_layers)(lambda layer: Effect(Step(ext(_coconut_base_compose(Step, (Return, 0, False)), layer))), stream)  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expand)  #591 (line in Coconut source)


expandPost = expand  #600 (line in Coconut source)


__all__ = [  #603 (line in Coconut source)
    "Stream",  #604 (line in Coconut source)
    "asStream",  #605 (line in Coconut source)
    "expose",  #606 (line in Coconut source)
    "through",  #607 (line in Coconut source)
    "onwards",  #608 (line in Coconut source)
    "effect",  #609 (line in Coconut source)
    "wrap",  #610 (line in Coconut source)
    "yields",  #611 (line in Coconut source)
    "unfold",  #612 (line in Coconut source)
    "repeats",  #613 (line in Coconut source)
    "repeatsM",  #614 (line in Coconut source)
    "replicates",  #615 (line in Coconut source)
    "cycles",  #616 (line in Coconut source)
    "never",  #617 (line in Coconut source)
    "delays",  #618 (line in Coconut source)
    "untilJust",  #619 (line in Coconut source)
    "streamBuild",  #620 (line in Coconut source)
    "inspect",  #621 (line in Coconut source)
    "destroy",  #622 (line in Coconut source)
    "streamFold",  #623 (line in Coconut source)
    "iterT",  #624 (line in Coconut source)
    "iterTM",  #625 (line in Coconut source)
    "run",  #626 (line in Coconut source)
    "mapsM_",  #627 (line in Coconut source)
    "concats",  #628 (line in Coconut source)
    "intercalates",  #629 (line in Coconut source)
    "maps",  #630 (line in Coconut source)
    "mapsM",  #631 (line in Coconut source)
    "mapped",  #632 (line in Coconut source)
    "mapsPost",  #633 (line in Coconut source)
    "mapsMPost",  #634 (line in Coconut source)
    "mappedPost",  #635 (line in Coconut source)
    "hoistUnexposed",  #636 (line in Coconut source)
    "decompose",  #637 (line in Coconut source)
    "distribute",  #638 (line in Coconut source)
    "splitsAt",  #639 (line in Coconut source)
    "takes",  #640 (line in Coconut source)
    "chunksOf",  #641 (line in Coconut source)
    "cutoff",  #642 (line in Coconut source)
    "groups",  #643 (line in Coconut source)
    "zipsWith_",  #644 (line in Coconut source)
    "zipsWith",  #645 (line in Coconut source)
    "zips",  #646 (line in Coconut source)
    "interleaves",  #647 (line in Coconut source)
    "switch",  #648 (line in Coconut source)
    "separate",  #649 (line in Coconut source)
    "unseparate",  #650 (line in Coconut source)
    "unzips",  #651 (line in Coconut source)
    "expand",  #652 (line in Coconut source)
    "expandPost",  #653 (line in Coconut source)
    "Step",  #654 (line in Coconut source)
    "Effect",  #655 (line in Coconut source)
    "Return",  #656 (line in Coconut source)
    "Delay"]  #657 (line in Coconut source)
