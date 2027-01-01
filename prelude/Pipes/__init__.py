#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd022a3ce

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/Pipes/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Pipes: composable, effectful streams (Haskell's pipes package).

A Producer yields values, a Consumer awaits them, and a Pipe does both, all
while running the effects of an inner monad with lift. >-> connects them,
and runEffect runs the result once nothing is left to await or yield:

    from prelude.Pipes import operator >->
    import prelude.Pipes.Prelude as P

    @do
    async def pairs() -> Pipe[int, (int; int), T.Never]:
        x = await await_
        y = await await_
        await yield_((x, y))
        return pairs()

    runEffect(each(count()) >-> pairs() >-> P.take(2) >-> P.print)
    # an IO action that prints (0,1) and then (2,3)

Streams are pull-based: nothing upstream runs until something downstream
awaits, and everything stops as soon as any stage finishes, so infinite
producers are fine. Memory use is constant, as is stack use when the inner
monad is stack-safe itself (like IO, State, or pure).

Haskell's Proxy type is bidirectional, and so is this one: request, respond,
+>> and >>~ also send a value upstream with each request. The type
parameters only cover the ordinary, downstream direction: a Proxy[A, B, R]
awaits As, yields Bs, and returns an R. Since a pipe that never awaits fits
wherever some As are on offer, a Producer is a Pipe, as in Haskell:
Producer[B, R] is Proxy[object, B, R], and Consumer[A, R] is
Proxy[A, T.Never, R]. The inner monad isn't part of the type.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #35 (line in Coconut source)
    import typing as T  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    try:  #35 (line in Coconut source)
        T = _coconut.typing  #35 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #35 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #35 (line in Coconut source)
from copy import copy as _copy  #36 (line in Coconut source)
from itertools import tee as _tee  #37 (line in Coconut source)

from prelude.base.types import Unit  #39 (line in Coconut source)
from prelude.base.types import Just  #39 (line in Coconut source)
from prelude.base.types import Either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.classes import Monadic  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.base.classes import asTypeOf  #40 (line in Coconut source)
from prelude.base.classes import Pure  #40 (line in Coconut source)
from prelude.base.classes import lift  #40 (line in Coconut source)
from prelude.base.classes import liftIO  #40 (line in Coconut source)
from prelude.base.foldable import toList  #41 (line in Coconut source)
from prelude.Control.Monad import forever  #42 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #44 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #84 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Proxy: 'Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #47 (line in Coconut source)
class _coconut_union_Proxy(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #47 (line in Coconut source)
    """
    data Proxy a' a b' b m r
    -- a Monad, MonadTrans, MonadIO, and MonadFail (in the inner monad);
    --  build one from yield_, await_, each, lift, and the functions below
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Request', '_Respond', '_Under', '_Resume')  #47 (line in Coconut source)

    @staticmethod  #61 (line in Coconut source)
    def __pure__(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #62 (line in Coconut source)
        return _Return(x)  #62 (line in Coconut source)


    @staticmethod  #64 (line in Coconut source)
    def __lift__(m: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #65 (line in Coconut source)
        return _Action(m)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #68 (line in Coconut source)
        return _Action(liftIO(io))  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __fail__(msg: str) -> Proxy[T.Any, T.Any, T.Any]:  #71 (line in Coconut source)
        from prelude.base.classes import fail  #72 (line in Coconut source)
        return _Action(fail(msg))  #73 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_C_0]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #75 (line in Coconut source)
        return _Under(  #75 (line in Coconut source)
            self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #76 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Proxy[T.Any, T.Any, _coconut_typevar_C_1]]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_1]:  # pyright: ignore[reportGeneralTypeIssues]  #79 (line in Coconut source)
        return _Under(self, _Then(func))  #82 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], source: Proxy[_coconut_typevar_X_0, _coconut_typevar_A_0, _coconut_typevar_S_0]) -> Proxy[_coconut_typevar_X_0, _coconut_typevar_B_0, _coconut.Union[_coconut_typevar_R_0, _coconut_typevar_S_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #84 (line in Coconut source)
        """p.after(source) = source >-> p"""  #85 (line in Coconut source)
        return _Under(self, _Upstream(const(source)))  #86 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #88 (line in Coconut source)
        return _coconut_tail_call_of(through)(nat, _coconut_lambda_partial(proceed, ident, lambda p: p.__hoist__(nat)), self)  #89 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
        return "<Proxy>"  #91 (line in Coconut source)


    # The context that a proxy runs in is a cons list of frames, innermost first.
    #  A request or a respond looks outwards for the first frame that handles it,
    #  capturing the frames it passes, and _Resume reinstates those when the
    #  handler gives back a value. So connecting pipes, and replacing their yields
    #  or awaits (for_ and feed), are all just frames.

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Proxy = _coconut.class_named(_coconut_py_str('Proxy'))(_coconut_union_Proxy)  #47 (line in Coconut source)
if TYPE_CHECKING:  #53 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __match_args__ = ('x',)  #53 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
        @_coconut.property  #53 (line in Coconut source)
        def x(self) -> 'T.Any':  #53 (line in Coconut source)
            raise _coconut.NotImplementedError()  #53 (line in Coconut source)
else:  #53 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #53 (line in Coconut source)
        __slots__ = ()  #53 (line in Coconut source)
class _Return(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('x',)  #53 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        x: T.Any  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #53 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #53 (line in Coconut source)
        __iter_getitem__ = None  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #53 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __match_args__ = ('m',)  #54 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def m(self) -> 'T.Any':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class _Action(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('m',)  #54 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        m: T.Any  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #54 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #54 (line in Coconut source)
        __iter_getitem__ = None  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #54 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __match_args__ = ('x',)  #55 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Request[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def x(self) -> 'T.Any':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.NamedTuple("_Request", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class _Request(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('x',)  #55 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        x: T.Any  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #55 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #55 (line in Coconut source)
        __iter_getitem__ = None  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #55 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __match_args__ = ('x',)  #56 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Respond[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def x(self) -> 'T.Any':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.NamedTuple("_Respond", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Respond(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('x',)  #56 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        x: T.Any  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #56 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #56 (line in Coconut source)
        __iter_getitem__ = None  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #57 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def p(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def frame(self) -> '_Frame':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class _Under(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        p: T.Any  #57 (line in Coconut source)
        frame: _Frame  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #57 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #58 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def captured(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def x(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class _Resume(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        captured: T.Any  #58 (line in Coconut source)
        x: T.Any  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #58 (line in Coconut source)

if TYPE_CHECKING:  #47 (line in Coconut source)
    Proxy: _coconut.typing.TypeAlias = _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_Proxy.__union_variants__ = (_Return, _Action, _Request, _Respond, _Under, _Resume)  #47 (line in Coconut source)
    _coconut_union_Proxy.__union__ = _coconut_union_Proxy  #47 (line in Coconut source)
    Proxy = _coconut_union_Proxy  #47 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #99 (line in Coconut source)
    """What to do with the result, the requests, or the responds of a proxy."""  #100 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Upstream], _coconut.typing.Type[_Downstream], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step], _coconut.typing.Type[_Fold], _coconut.typing.Type[_FoldM]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Upstream', '_Downstream', '_For', '_Feed', '_Step', '_Fold', '_FoldM')  #99 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #99 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #101 (line in Coconut source)
    __slots__ = ()  #101 (line in Coconut source)
    _coconut_is_data = True  #101 (line in Coconut source)
    __match_args__ = ('func',)  #101 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #101 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #101 (line in Coconut source)
    def __eq__(self, other):  #101 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #101 (line in Coconut source)
    def __hash__(self):  #101 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #101 (line in Coconut source)
    if not TYPE_CHECKING:  #101 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #101 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #101 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #101 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #101 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #101 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #101 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #101 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #101 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #101 (line in Coconut source)
class _Upstream(_coconut_union__Frame, _coconut.NamedTuple("_Upstream", [("serve", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #102 (line in Coconut source)
    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('serve',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        serve: _coconut.typing.Callable[[T.Any], T.Any]  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serve,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serve',))  #102 (line in Coconut source)
class _Downstream(_coconut_union__Frame, _coconut.NamedTuple("_Downstream", [("receive", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #103 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('receive',)  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        receive: _coconut.typing.Callable[[T.Any], T.Any]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receive,) = _coconut.data_field_getters(1)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receive',))  #103 (line in Coconut source)
class _For(_coconut_union__Frame, _coconut.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    _coconut_is_data = True  #104 (line in Coconut source)
    __match_args__ = ('body',)  #104 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #104 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #104 (line in Coconut source)
    def __eq__(self, other):  #104 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #104 (line in Coconut source)
    def __hash__(self):  #104 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #104 (line in Coconut source)
    if not TYPE_CHECKING:  #104 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #104 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #104 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #104 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #104 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #104 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #104 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #104 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #104 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.NamedTuple("_Feed", [("source", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('source',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        source: _coconut.typing.Callable[[T.Any], T.Any]  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #105 (line in Coconut source)
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ()  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)

class _Fold(_coconut_union__Frame, _coconut.NamedTuple("_Fold", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #107 (line in Coconut source)
        acc: T.Any  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #107 (line in Coconut source)
class _FoldM(_coconut_union__Frame, _coconut.NamedTuple("_FoldM", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #108 (line in Coconut source)
        acc: T.Any  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #108 (line in Coconut source)


if TYPE_CHECKING:  #99 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _Then | _Upstream | _Downstream | _For | _Feed | _Step | _Fold | _FoldM  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Upstream, _Downstream, _For, _Feed, _Step, _Fold, _FoldM)  #99 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #99 (line in Coconut source)
    _Frame = _coconut_union__Frame  #99 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #111 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #111 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #111 (line in Coconut source)
    """
    How far a proxy got before it did something (what step returns):
    finished with a result, awaited (or requested) with x, or yielded x; the
    last two come with how to go on from there.
    """  #116 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    if TYPE_CHECKING:  #111 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #111 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #111 (line in Coconut source)
    else:  #111 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded')  #111 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Stepped = _coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #111 (line in Coconut source)
if TYPE_CHECKING:  #117 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #117 (line in Coconut source)
        __match_args__ = ('result',)  #117 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
        @_coconut.property  #117 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #117 (line in Coconut source)
            raise _coconut.NotImplementedError()  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #117 (line in Coconut source)
        __slots__ = ()  #117 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('result',)  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        result: _coconut_typevar_R_1  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #117 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #118 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #118 (line in Coconut source)
        def __new__(cls, x: 'T.Any', resume: '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #118 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def x(self) -> 'T.Any':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
        @_coconut.property  #118 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #118 (line in Coconut source)
            raise _coconut.NotImplementedError()  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.NamedTuple("Awaited", [("x", 'T.Any'), ("resume", '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #118 (line in Coconut source)
        __slots__ = ()  #118 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        x: T.Any  #118 (line in Coconut source)
        resume: _coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #118 (line in Coconut source)
if TYPE_CHECKING:  #119 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.typing.Tuple['_coconut_typevar_B_1', '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #119 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #119 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_B_1', resume: '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #119 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def x(self) -> '_coconut_typevar_B_1':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
        @_coconut.property  #119 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #119 (line in Coconut source)
            raise _coconut.NotImplementedError()  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.NamedTuple("Yielded", [("x", '_coconut_typevar_B_1'), ("resume", '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #119 (line in Coconut source)
        __slots__ = ()  #119 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        x: _coconut_typevar_B_1  #119 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #119 (line in Coconut source)


#: Effect m r: neither awaits nor yields, so runEffect can run it
if TYPE_CHECKING:  #111 (line in Coconut source)
    Stepped: _coconut.typing.TypeAlias = _coconut.typing.Union[Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded)  #111 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #111 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #111 (line in Coconut source)

_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #123 (line in Coconut source)
if TYPE_CHECKING:  #123 (line in Coconut source)
    Effect = _coconut.TypeAliasType("Effect", 'Proxy[object, T.Never, _coconut_typevar_R_2]', type_params=(_coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #123 (line in Coconut source)
else:  #123 (line in Coconut source)
    Effect = _coconut_type_alias('Effect', 'Proxy[object, T.Never, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_R_2,))  #123 (line in Coconut source)

#: Producer b m r: yields Bs
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #125 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #125 (line in Coconut source)
if TYPE_CHECKING:  #125 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', type_params=(_coconut_typevar_B_2, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_B_2, _coconut_typevar_R_3,))  #125 (line in Coconut source)

#: Consumer a m r: awaits As
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #127 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #127 (line in Coconut source)
if TYPE_CHECKING:  #127 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', type_params=(_coconut_typevar_A_2, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_R_4,))  #127 (line in Coconut source)

#: Pipe a b m r: awaits As and yields Bs
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #129 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #129 (line in Coconut source)
if TYPE_CHECKING:  #129 (line in Coconut source)
    Pipe = _coconut.TypeAliasType("Pipe", 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', type_params=(_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  # type: _coconut.typing.TypeAlias  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    Pipe = _coconut_type_alias('Pipe', 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  #129 (line in Coconut source)



@_coconut_tco  #132 (line in Coconut source)
def asProxy(p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #132 (line in Coconut source)
    """
    asProxy :: Proxy a' a b' b m r -> Proxy a' a b' b m r
    -- resolves placeholders like pure(x) and lift(m) to Proxy
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _Return(None))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProxy)  #132 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _run(p: Proxy[T.Any, T.Any, T.Any], frames: T.Any) -> T.Any:  #140 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #141 (line in Coconut source)
    while True:  #140 (line in Coconut source)
        _coconut_case_match_to_0 = p  #141 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #143 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #143 (line in Coconut source)
            x = _coconut_sentinel  #143 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #143 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #143 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #143 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #143 (line in Coconut source)
                _coconut_case_match_check_0 = True  #143 (line in Coconut source)
        if _coconut_case_match_check_0:  #143 (line in Coconut source)
            x = _coconut_match_set_name_x  #143 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #143 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_sentinel  #145 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut_sentinel  #145 (line in Coconut source)
                inner = _coconut_sentinel  #145 (line in Coconut source)
                frame = _coconut_sentinel  #145 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #145 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #145 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #145 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #145 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #145 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_case_match_check_0:  #145 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #145 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #145 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
                try:  #146 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #146 (line in Coconut source)
                except _coconut.NameError:  #146 (line in Coconut source)
                    _coconut_tre_check_0 = False  #146 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #146 (line in Coconut source)
                    (p, frames,) = (asProxy(inner), (frame, frames),)  #146 (line in Coconut source)
                    continue  #146 (line in Coconut source)
                else:  #146 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asProxy(inner), (frame, frames))  #146 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut_sentinel  #147 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #147 (line in Coconut source)
                captured = _coconut_sentinel  #147 (line in Coconut source)
                value = _coconut_sentinel  #147 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #147 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #147 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #147 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #147 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #147 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0:  #147 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #147 (line in Coconut source)
                value = _coconut_match_set_name_value  #147 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #148 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
            if TYPE_CHECKING:  #149 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_sentinel  #149 (line in Coconut source)
                result = _coconut_sentinel  #149 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #149 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #149 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #149 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3[0]  #149 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #149 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #149 (line in Coconut source)
                            _coconut_match_set_name_result = _coconut_match_temp_5[0]  #149 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #149 (line in Coconut source)
            if _coconut_case_match_check_0:  #149 (line in Coconut source)
                result = _coconut_match_set_name_result  #149 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #151 (line in Coconut source)
                m = _coconut_sentinel  #151 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Action):  #151 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #151 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #151 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_6[0]  #151 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0:  #151 (line in Coconut source)
                m = _coconut_match_set_name_m  #151 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #152 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #154 (line in Coconut source)
                sent = _coconut_sentinel  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Request):  #154 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Request, '_Request', 1)  #154 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #154 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_7[0]  #154 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0:  #154 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #154 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
                return _coconut_tail_call_of(_request)(sent, frames, ())  #155 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #156 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_sentinel  #156 (line in Coconut source)
                sent = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Respond):  #156 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Respond, '_Respond', 1)  #156 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #156 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_8[0]  #156 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_0:  #156 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #156 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(sent, frames, ())  #157 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Action, _Request, _Respond))  #159 (line in Coconut source)
            raise TypeError(  #160 (line in Coconut source)
                f"not a proxy (use lift(m) for an action of the inner monad): {p!r}")  #161 (line in Coconut source)
        return None  #140 (line in Coconut source)

_coconut_recursive_func_0 = _run  #140 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #140 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #165 (line in Coconut source)
    """Run the frames after the proxy inside them has returned x."""  #166 (line in Coconut source)
    while True:  #165 (line in Coconut source)
        if not frames:  #167 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #168 (line in Coconut source)
        frame, rest = frames  #169 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #170 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #171 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #171 (line in Coconut source)
            func = _coconut_sentinel  #171 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #171 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #171 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #171 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9[0]  #171 (line in Coconut source)
                _coconut_case_match_check_1 = True  #171 (line in Coconut source)
        if _coconut_case_match_check_1:  #171 (line in Coconut source)
            func = _coconut_match_set_name_func  #171 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #171 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asProxy(func(x)), rest)  #172 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #173 (line in Coconut source)
            if TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #173 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #173 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #173 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #173 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #173 (line in Coconut source)
                try:  #174 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #174 (line in Coconut source)
                except _coconut.NameError:  #174 (line in Coconut source)
                    _coconut_tre_check_0 = False  #174 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #174 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #174 (line in Coconut source)
                    continue  #174 (line in Coconut source)
                else:  #174 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #174 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #175 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #175 (line in Coconut source)
                acc = _coconut_sentinel  #175 (line in Coconut source)
            _coconut_case_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_case_match_check_1:  #175 (line in Coconut source)
                _coconut_case_match_check_1 = False  #175 (line in Coconut source)
                if not _coconut_case_match_check_1:  #175 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _Fold):  #175 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fold and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fold, '_Fold', 2)  #175 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #175 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_11[1]  #175 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #175 (line in Coconut source)
                    if _coconut_case_match_check_1:  #175 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #175 (line in Coconut source)

                if not _coconut_case_match_check_1:  #175 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _FoldM):  #175 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _FoldM and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _FoldM, '_FoldM', 2)  #175 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #175 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_12[1]  #175 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #175 (line in Coconut source)
                    if _coconut_case_match_check_1:  #175 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #175 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #175 (line in Coconut source)
                try:  #176 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #176 (line in Coconut source)
                except _coconut.NameError:  #176 (line in Coconut source)
                    _coconut_tre_check_0 = False  #176 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #176 (line in Coconut source)
                    (x, frames,) = ((acc, x), rest,)  #176 (line in Coconut source)
                    continue  #176 (line in Coconut source)
                else:  #176 (line in Coconut source)
                    return _coconut_tail_call_of(_return)((acc, x), rest)  #176 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #177 (line in Coconut source)
            try:  #178 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #178 (line in Coconut source)
            except _coconut.NameError:  #178 (line in Coconut source)
                _coconut_tre_check_0 = False  #178 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #178 (line in Coconut source)
                (x, frames,) = (x, rest,)  #178 (line in Coconut source)
                continue  #178 (line in Coconut source)
            else:  #178 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #178 (line in Coconut source)

        return None  #165 (line in Coconut source)

_coconut_recursive_func_1 = _return  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #165 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #181 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #182 (line in Coconut source)
    while True:  #181 (line in Coconut source)
        if not captured:  #183 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #184 (line in Coconut source)
        frame, rest = captured  #185 (line in Coconut source)
        try:  #186 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #186 (line in Coconut source)
        except _coconut.NameError:  #186 (line in Coconut source)
            _coconut_tre_check_0 = False  #186 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #186 (line in Coconut source)
            continue  #186 (line in Coconut source)
        else:  #186 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #186 (line in Coconut source)
        return None  #181 (line in Coconut source)






_coconut_recursive_func_2 = _reinstate  #181 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #181 (line in Coconut source)


# These two find the frame that handles a request or a respond. The frames in
#  between are nearly always _Then, so that comes first.
@_coconut_tco  #193 (line in Coconut source)
def _request(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #193 (line in Coconut source)
    while True:  #193 (line in Coconut source)
        if not frames:  #194 (line in Coconut source)
            raise TypeError("runEffect: the proxy still awaits")  #195 (line in Coconut source)
        frame, rest = frames  #196 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #197 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #198 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #198 (line in Coconut source)
            _coconut_case_match_check_2 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #198 (line in Coconut source)
            try:  #199 (line in Coconut source)
                _coconut_tre_check_0 = _request is _coconut_recursive_func_3  #199 (line in Coconut source)
            except _coconut.NameError:  #199 (line in Coconut source)
                _coconut_tre_check_0 = False  #199 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #199 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #199 (line in Coconut source)
                continue  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #199 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #201 (line in Coconut source)
                _coconut_match_set_name_serve = _coconut_sentinel  #201 (line in Coconut source)
                serve = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Upstream):  #201 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Upstream and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Upstream, '_Upstream', 1)  #201 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #201 (line in Coconut source)
                    _coconut_match_set_name_serve = _coconut_match_temp_13[0]  #201 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_2:  #201 (line in Coconut source)
                serve = _coconut_match_set_name_serve  #201 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #201 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(serve(x)), (_Downstream(_coconut_partial(_Resume, captured)), rest))  #202 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #203 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Upstream))  #203 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #203 (line in Coconut source)
                source = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #203 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 1)  #203 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #203 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #203 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_case_match_check_2:  #203 (line in Coconut source)
                source = _coconut_match_set_name_source  #203 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #203 (line in Coconut source)
                if TYPE_CHECKING:  #203 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Feed)  #203 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #204 (line in Coconut source)
                    asProxy(source(x)),  #205 (line in Coconut source)
                    (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #206 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #209 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #209 (line in Coconut source)
                _coconut_case_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #209 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(x, _coconut_partial(_Resume, captured)), rest)  #210 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #212 (line in Coconut source)
            if TYPE_CHECKING:  #212 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Feed, _Step))  #212 (line in Coconut source)
            return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #213 (line in Coconut source)
        return None  #193 (line in Coconut source)

_coconut_recursive_func_3 = _request  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #193 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _respond(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #216 (line in Coconut source)
    while True:  #216 (line in Coconut source)
        if not frames:  #217 (line in Coconut source)
            raise TypeError("runEffect: the proxy still yields")  #218 (line in Coconut source)
        frame, rest = frames  #219 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #220 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #221 (line in Coconut source)
        if TYPE_CHECKING:  #221 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #221 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #221 (line in Coconut source)
            _coconut_case_match_check_3 = True  #221 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #221 (line in Coconut source)
            try:  #222 (line in Coconut source)
                _coconut_tre_check_0 = _respond is _coconut_recursive_func_4  #222 (line in Coconut source)
            except _coconut.NameError:  #222 (line in Coconut source)
                _coconut_tre_check_0 = False  #222 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #222 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #222 (line in Coconut source)
                continue  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #222 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #224 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut_sentinel  #224 (line in Coconut source)
                receive = _coconut_sentinel  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Downstream):  #224 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Downstream and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Downstream, '_Downstream', 1)  #224 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #224 (line in Coconut source)
                    _coconut_match_set_name_receive = _coconut_match_temp_15[0]  #224 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #224 (line in Coconut source)
            if _coconut_case_match_check_3:  #224 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #224 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #224 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(receive(x)), (_Upstream(_coconut_partial(_Resume, captured)), rest))  #225 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #226 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Downstream))  #226 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #226 (line in Coconut source)
                body = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #226 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #226 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #226 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_16[0]  #226 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_case_match_check_3:  #226 (line in Coconut source)
                body = _coconut_match_set_name_body  #226 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    assert _coconut.isinstance(frame, _For)  #226 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #227 (line in Coconut source)
                    asProxy(body(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #228 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #230 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #230 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut_sentinel  #230 (line in Coconut source)
                func = _coconut_sentinel  #230 (line in Coconut source)
                acc = _coconut_sentinel  #230 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Fold):  #230 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Fold and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Fold, '_Fold', 2)  #230 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #230 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17[0]  #230 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #230 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #230 (line in Coconut source)
            if _coconut_case_match_check_3:  #230 (line in Coconut source)
                func = _coconut_match_set_name_func  #230 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #230 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #230 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)((), captured, (_Fold(func, func(acc, x)), rest))  #231 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #232 (line in Coconut source)
                _coconut_match_set_name_funcM = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_accM = _coconut_sentinel  #232 (line in Coconut source)
                funcM = _coconut_sentinel  #232 (line in Coconut source)
                accM = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _FoldM):  #232 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _FoldM and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _FoldM, '_FoldM', 2)  #232 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #232 (line in Coconut source)
                    _coconut_match_set_name_funcM = _coconut_match_temp_18[0]  #232 (line in Coconut source)
                    _coconut_match_set_name_accM = _coconut_match_temp_18[1]  #232 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #232 (line in Coconut source)
            if _coconut_case_match_check_3:  #232 (line in Coconut source)
                funcM = _coconut_match_set_name_funcM  #232 (line in Coconut source)
                accM = _coconut_match_set_name_accM  #232 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #232 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #233 (line in Coconut source)
                    _Action(funcM(accM, x)), (  #234 (line in Coconut source)
                        _Then(  #236 (line in Coconut source)
                            lambda new_acc: _Under(_Resume(captured, ()), _FoldM(funcM, new_acc))),  #237 (line in Coconut source)
                        rest))  #239 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #243 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #243 (line in Coconut source)
                _coconut_case_match_check_3 = True  #243 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #243 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _coconut_partial(_Resume, captured)), rest)  #244 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #246 (line in Coconut source)
            if TYPE_CHECKING:  #246 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_For, _Fold, _FoldM, _Step))  #246 (line in Coconut source)
            return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #247 (line in Coconut source)
        return None  #216 (line in Coconut source)

_coconut_recursive_func_4 = _respond  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #216 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def runEffect(effect: Effect[T.Any]) -> T.Any:  #250 (line in Coconut source)
    """
    runEffect :: Monad m => Effect m r -> m r
    -- a TypeError if anything is still awaited or yielded
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asProxy(effect), ())  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect)  #250 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #258 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #258 (line in Coconut source)

def step(p: Proxy[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]) -> Proxy[T.Any, T.Any, Stepped[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]]:  #258 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, or yields. It's what to write a
    stage with when that stage has to look inside of another one, as
    Pipes.Prelude's tee and zip do.
    """  #263 (line in Coconut source)
    return _Under(p, _Step())  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #258 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def through(  #267 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any], T.Any],  #268 (line in Coconut source)
    go_on: _coconut.typing.Callable[[T.Any], T.Any],  #269 (line in Coconut source)
    p: T.Any  #270 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #271 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to its
    next await or yield as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the proxy from that
    action's result. It's what hoist and Pipes.Lift are made of.
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(run(runEffect(step(p)))), go_on)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #267 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], stepped: Stepped[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #281 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #281 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #281 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #281 (line in Coconut source)
                pass  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #281 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #292 (line in Coconut source)
            result = stepped.result  #292 (line in Coconut source)
            return _Return(done(result))  #292 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #293 (line in Coconut source)
            _coconut_case_x_0 = stepped.x  #293 (line in Coconut source)
            _coconut_case_resume_0 = stepped.resume  #293 (line in Coconut source)
            return (bind)(_Request(_coconut_case_x_0), (lambda y: again(_coconut_case_resume_0(y))))  #293 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #294 (line in Coconut source)
            _coconut_case_x_1 = stepped.x  #294 (line in Coconut source)
            _coconut_case_resume_1 = stepped.resume  #294 (line in Coconut source)
            return (bind)(_Respond(_coconut_case_x_1), (lambda y: again(_coconut_case_resume_1(y))))  #294 (line in Coconut source)


        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #281 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #281 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_0:  #292 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Finished):  #292 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Finished and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Finished, 'Finished', 1)  #292 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_20[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_0 = True  #292 (line in Coconut source)
            if _coconut_match_check_0:  #292 (line in Coconut source)
                done = _coconut_match_set_name_done  #292 (line in Coconut source)
                result = _coconut_match_set_name_result  #292 (line in Coconut source)

                return _Return(done(result))  #292 (line in Coconut source)

        if not _coconut_match_check_0:  #293 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #293 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Awaited):  #293 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Awaited and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Awaited, 'Awaited', 2)  #293 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #293 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_22[1]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_match_check_0:  #293 (line in Coconut source)
                again = _coconut_match_set_name_again  #293 (line in Coconut source)
                x = _coconut_match_set_name_x  #293 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #293 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Request(x), (lambda y: again(resume(y))))  #293 (line in Coconut source)

        if not _coconut_match_check_0:  #294 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #294 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Yielded):  #294 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Yielded and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Yielded, 'Yielded', 2)  #294 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #294 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_24[1]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_0 = True  #294 (line in Coconut source)
            if _coconut_match_check_0:  #294 (line in Coconut source)
                again = _coconut_match_set_name_again  #294 (line in Coconut source)
                x = _coconut_match_set_name_x  #294 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #294 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Respond(x), (lambda y: again(resume(y))))  #294 (line in Coconut source)



        if _coconut_match_check_0 is False:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)




_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #297 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #297 (line in Coconut source)

@_coconut_tco  #301 (line in Coconut source)
def next(p: Producer[_coconut_typevar_B_5, _coconut_typevar_R_7]) -> T.Any:  #297 (line in Coconut source)
    """
    next :: Monad m => Producer a m r -> m (Either r (a, Producer a m r))
    -- the first value and the rest of the producer, or its result
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(_next(p))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #297 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #305 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #305 (line in Coconut source)

def _next(  #305 (line in Coconut source)
    p: Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]  #306 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, Either[_coconut_typevar_R_8, (_coconut.typing.Tuple[_coconut_typevar_B_6, Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]])]]:  #307 (line in Coconut source)
    return _Under(step(p), _Then(_coconut_base_compose(_as_either, (_Return, 0, False))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #305 (line in Coconut source)


if TYPE_CHECKING:  #311 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #311 (line in Coconut source)
    _coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def _as_either(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> Either[_coconut_typevar_R_9, (_coconut.typing.Tuple[_coconut_typevar_B_7, Producer[_coconut_typevar_B_7, _coconut_typevar_R_9]])]:  #311 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #311 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, Awaited):  #311 (line in Coconut source)
                pass  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #311 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #313 (line in Coconut source)
            result = stepped.result  #313 (line in Coconut source)
            return Left(result)  #313 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #314 (line in Coconut source)
            x = stepped.x  #314 (line in Coconut source)
            resume = stepped.resume  #314 (line in Coconut source)
            return Right((x, resume(())))  #314 (line in Coconut source)
        _coconut_case_item_0 = stepped  #315 (line in Coconut source)
        if _coconut.bool():  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Awaited)  #315 (line in Coconut source)
            raise TypeError("next: the producer awaits")  #316 (line in Coconut source)


        # Making proxies:


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('1 stepped')  #311 (line in Coconut source)
    def _as_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        if not _coconut_match_check_1:  #313 (line in Coconut source)
            if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Finished):  #313 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Finished and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Finished, 'Finished', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_26[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_1 = True  #313 (line in Coconut source)
            if _coconut_match_check_1:  #313 (line in Coconut source)
                result = _coconut_match_set_name_result  #313 (line in Coconut source)

                return _coconut_tail_call_of(Left)(result)  #313 (line in Coconut source)

        if not _coconut_match_check_1:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Yielded):  #314 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Yielded and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, Yielded, 'Yielded', 2)  #314 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #314 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_28[1]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_1 = True  #314 (line in Coconut source)
            if _coconut_match_check_1:  #314 (line in Coconut source)
                x = _coconut_match_set_name_x  #314 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #314 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, resume(())))  #314 (line in Coconut source)

        if not _coconut_match_check_1:  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Awaited):  #315 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Awaited, 'Awaited', 0, star=True)  #315 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_1 = True  #315 (line in Coconut source)
            if _coconut_match_check_1:  #315 (line in Coconut source)

                raise TypeError("next: the producer awaits")  #316 (line in Coconut source)






        if _coconut_match_check_1 is False:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_either[B, R]', _coconut_match_args, _coconut_match_kwargs)  #311 (line in Coconut source)




def request(x: T.Any) -> Proxy[T.Any, T.Never, T.Any]:  #322 (line in Coconut source)
    """
    request :: Monad m => a' -> Proxy a' a y' y m a
    -- sends x upstream and awaits the reply
    """  #326 (line in Coconut source)
    return _Request(x)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #322 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #330 (line in Coconut source)

def respond(x: _coconut_typevar_B_8) -> Producer[_coconut_typevar_B_8, T.Any]:  #330 (line in Coconut source)
    """
    respond :: Monad m => b -> Proxy x' x b' b m b'
    -- sends x downstream and awaits the next request
    """  #334 (line in Coconut source)
    return _Respond(x)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #330 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #338 (line in Coconut source)

def yield_(x: _coconut_typevar_B_9) -> Producer[_coconut_typevar_B_9, Unit]:  #338 (line in Coconut source)
    """
    yield :: Monad m => b -> Producer b m ()
    """  #341 (line in Coconut source)
    return _Respond(x)  #342 (line in Coconut source)


#: await :: Monad m => Consumer a m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #338 (line in Coconut source)


await_: Consumer[T.Any, T.Any] = _Request(())  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #346 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _each(it: T.Any) -> Producer[T.Any, Unit]:  #349 (line in Coconut source)
    # it is a tee object, which is never advanced itself, so that
    #  every run of the producer starts from its beginning
    _coconut_match_to_0 = _copy(it)  #352 (line in Coconut source)
    _coconut_match_check_2 = False  #352 (line in Coconut source)
    if TYPE_CHECKING:  #352 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #352 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #352 (line in Coconut source)
        x = _coconut_sentinel  #352 (line in Coconut source)
        rest = _coconut_sentinel  #352 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #352 (line in Coconut source)
        _coconut_match_temp_31 = _coconut.iter(_coconut_match_to_0)  #352 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_temp_31, 1))  #352 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_32) >= 1:  #352 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #352 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_31  #352 (line in Coconut source)
            _coconut_match_check_2 = True  #352 (line in Coconut source)
    if _coconut_match_check_2:  #352 (line in Coconut source)
        x = _coconut_match_set_name_x  #352 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #352 (line in Coconut source)
    if _coconut_match_check_2:  #352 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Respond(x), (lambda _: _each(_tee(rest, 1)[0])))  #353 (line in Coconut source)
    return _Return(())  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #349 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #357 (line in Coconut source)

@_coconut_tco  #361 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_B_10]) -> Producer[_coconut_typevar_B_10, Unit]:  #357 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Producer' a m ()
    -- yields each element of any iterable, which can be infinite
    """  #361 (line in Coconut source)
    items = toList(xs)  #362 (line in Coconut source)
    # (an iterator has to be kept from its beginning, for the next run)
    shared = _tee(items, 1)[0] if iter(items) is items else items  #364 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Return(()), (lambda _: _each(_tee(shared, 1)[0])))  #365 (line in Coconut source)


#: cat :: Monad m => Pipe a a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #357 (line in Coconut source)


cat: Pipe[T.Any, T.Any, T.Never] = forever((bind)(await_, yield_))  #369 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #369 (line in Coconut source)


# Connecting proxies:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #384 (line in Coconut source)
def connect(  #375 (line in Coconut source)
    source: Proxy[_coconut_typevar_A_5, _coconut_typevar_B_11, _coconut_typevar_R_10],  #376 (line in Coconut source)
    sink: Proxy[_coconut_typevar_B_11, _coconut_typevar_C_2, _coconut_typevar_S_1]  #377 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_5, _coconut_typevar_C_2, _coconut.Union[_coconut_typevar_R_10, _coconut_typevar_S_1]]:  #378 (line in Coconut source)
    """
    (>->) :: Monad m => Proxy a' a () b m r -> Proxy () b c' c m r -> Proxy a' a c' c m r
    connect = (>->)
    -- everything that source yields is what sink awaits. Whichever finishes
    --  first decides the result, so here they can return different types
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(asProxy(sink).after)(source)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #375 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #388 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #388 (line in Coconut source)

@_coconut_tco  #395 (line in Coconut source)
def connectFrom(  #388 (line in Coconut source)
    sink: Proxy[_coconut_typevar_B_12, _coconut_typevar_C_3, _coconut_typevar_R_11],  #389 (line in Coconut source)
    source: Proxy[_coconut_typevar_A_6, _coconut_typevar_B_12, _coconut_typevar_S_2]  #390 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_6, _coconut_typevar_C_3, _coconut.Union[_coconut_typevar_R_11, _coconut_typevar_S_2]]:  #391 (line in Coconut source)
    """
    (<-<) :: Monad m => Proxy () b c' c m r -> Proxy a' a () b m r -> Proxy a' a c' c m r
    connectFrom = (<-<)
    """  #395 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source, sink)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectFrom)  #388 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #399 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #399 (line in Coconut source)

def for_(  #399 (line in Coconut source)
    p: Proxy[_coconut_typevar_A_7, _coconut_typevar_B_13, _coconut_typevar_R_12],  #400 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_13], Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, T.Any]]  #401 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, _coconut_typevar_R_12]:  #402 (line in Coconut source)
    """
    for :: Monad m => Proxy x' x b' b m a' -> (b -> Proxy x' x c' c m b') -> Proxy x' x c' c m a'
    for_ = (//>)
    -- replaces each yield_(x) in p with body(x)
    """  #407 (line in Coconut source)
    return _Under(p, _For(body))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #399 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #411 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #411 (line in Coconut source)

def yielding(  #411 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_B_14, T.Any]],  #412 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_14], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_8],  #413 (line in Coconut source)
    Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]:  #414 (line in Coconut source)
    """
    (~>) :: Monad m => (a -> Producer b m r) -> (b -> Producer c m ()) -> a -> Producer c m r
    yielding = (~>)
    -- for_ as the composition of functions that yield (yield_ is its identity)
    """  #419 (line in Coconut source)
    return lambda x: for_(func(x), body)  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yielding)  #411 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #423 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #423 (line in Coconut source)

def feed(source: Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_B_15], p: Proxy[_coconut_typevar_B_15, _coconut_typevar_C_6, _coconut_typevar_R_13]) -> Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_R_13]:  #423 (line in Coconut source)
    """
    (>~) :: Monad m => Proxy a' a y' y m b -> Proxy () b y' y m c -> Proxy a' a y' y m c
    feed = (>~)
    -- replaces each await_ in p with source, whose result is the value
    """  #428 (line in Coconut source)
    return _Under(p, _Feed(const(source)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed)  #423 (line in Coconut source)


def pull(  #432 (line in Coconut source)
    serve: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]],  #433 (line in Coconut source)
    client: T.Any  #434 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #435 (line in Coconut source)
    """
    (+>>) :: Monad m => (b' -> Proxy a' a b' b m r) -> Proxy b' b c' c m r -> Proxy a' a c' c m r
    pull = (+>>)
    -- runs client, sending its first request to serve, which responds and is
    --  given each later request as the result of its last respond
    """  #441 (line in Coconut source)
    return _Under(client, _Upstream(serve))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #432 (line in Coconut source)


def push(  #445 (line in Coconut source)
    server: T.Any,  #446 (line in Coconut source)
    receive: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]  #447 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #448 (line in Coconut source)
    """
    (>>~) :: Monad m => Proxy a' a b' b m r -> (b -> Proxy b' b c' c m r) -> Proxy a' a c' c m r
    push = (>>~)
    -- like pull, but starting with server, whose first respond goes to receive
    """  #453 (line in Coconut source)
    return _Under(server, _Downstream(receive))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #445 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #457 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #457 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #457 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #464 (line in Coconut source)
def yieldingFrom(  #457 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_16], Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]],  #458 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_10], Proxy[_coconut_typevar_D_1, _coconut_typevar_B_16, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_10],  #459 (line in Coconut source)
    Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]]:  #460 (line in Coconut source)
    """
    (<~) :: Monad m => (b -> Producer c m ()) -> (a -> Producer b m r) -> a -> Producer c m r
    yieldingFrom = (<~)
    """  #464 (line in Coconut source)
    return _coconut_tail_call_of(yielding)(func, body)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldingFrom)  #457 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #468 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #468 (line in Coconut source)

@_coconut_tco  #472 (line in Coconut source)
def feedFrom(p: Proxy[_coconut_typevar_B_17, _coconut_typevar_C_8, _coconut_typevar_R_14], source: Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_B_17]) -> Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_R_14]:  #468 (line in Coconut source)
    """
    (~<) :: Monad m => Proxy () b y' y m c -> Proxy a' a y' y m b -> Proxy a' a y' y m c
    feedFrom = (~<)
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of(feed)(source, p)  #473 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedFrom)  #468 (line in Coconut source)


_coconut_op_U3e_U2d_U3e = connect  #485 (line in Coconut source)
_coconut_op_U3c_U2d_U3c = connectFrom  #486 (line in Coconut source)
_coconut_op_U7e_U3e = yielding  #487 (line in Coconut source)
_coconut_op_U3e_U7e = feed  #488 (line in Coconut source)
_coconut_op_U3c_U7e = yieldingFrom  #489 (line in Coconut source)
_coconut_op_U7e_U3c = feedFrom  #490 (line in Coconut source)
_coconut_op_U2b_U3e_U3e = pull  #491 (line in Coconut source)
_coconut_op_U3e_U3e_U7e = push  #492 (line in Coconut source)


# ListT:


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #498 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #524 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #528 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #531 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #534 (line in Coconut source)
if TYPE_CHECKING:  #498 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['Producer[_coconut_typevar_A_12, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #498 (line in Coconut source)
        __match_args__ = ('enumerate',)  #498 (line in Coconut source)
        def __new__(cls, enumerate: 'Producer[_coconut_typevar_A_12, T.Any]'):  #498 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #498 (line in Coconut source)
        @_coconut.property  #498 (line in Coconut source)
        def enumerate(self) -> 'Producer[_coconut_typevar_A_12, T.Any]':  #498 (line in Coconut source)
            raise _coconut.NotImplementedError()  #498 (line in Coconut source)
else:  #498 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.NamedTuple("ListT", [("enumerate", 'Producer[_coconut_typevar_A_12, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #498 (line in Coconut source)
        __slots__ = ()  #498 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_A_12], Monadic[_coconut_typevar_A_12], _coconut.typing.Generic[_coconut_typevar_A_12]):  #498 (line in Coconut source)
    """
    newtype ListT m a = Select {enumerate :: Producer a m ()}
    -- the list monad with effects: a stream of the results of a search,
    --  where bind runs the rest of the block for every element. Build one
    --  from a producer (ListT(each(xs))), and get back to a producer with
    --  its enumerate field
    """  #505 (line in Coconut source)
    __slots__ = ()  #498 (line in Coconut source)
    _coconut_is_data = True  #498 (line in Coconut source)
    __match_args__ = ('enumerate',)  #498 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #498 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #498 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #498 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #498 (line in Coconut source)
    def __eq__(self, other):  #498 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #498 (line in Coconut source)
    def __hash__(self):  #498 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #498 (line in Coconut source)
    if not TYPE_CHECKING:  #498 (line in Coconut source)
        enumerate: Producer[_coconut_typevar_A_12, T.Any]  #498 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #498 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #498 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #498 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #498 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumerate,) = _coconut.data_field_getters(1)  #498 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #498 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #498 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #498 (line in Coconut source)
        __iter_getitem__ = None  #498 (line in Coconut source)

    @staticmethod  #506 (line in Coconut source)
    def __pure__(x: T.Any) -> ListT[T.Any]:  #507 (line in Coconut source)
        return ListT(yield_(x))  #507 (line in Coconut source)


    @staticmethod  #509 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any]:  #510 (line in Coconut source)
        return ListT((bind)(_Action(m), yield_))  #510 (line in Coconut source)


    @staticmethod  #512 (line in Coconut source)
    @_coconut_tco  #513 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any]:  #513 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #513 (line in Coconut source)


    @staticmethod  #515 (line in Coconut source)
    def __empty__() -> ListT[T.Any]:  #516 (line in Coconut source)
        return ListT(_Return(()))  #516 (line in Coconut source)


    @staticmethod  #518 (line in Coconut source)
    @_coconut_tco  #519 (line in Coconut source)
    def __mempty__() -> ListT[T.Any]:  #519 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #519 (line in Coconut source)


    @staticmethod  #521 (line in Coconut source)
    @_coconut_tco  #522 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any]:  #522 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #522 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_18]) -> ListT[_coconut_typevar_B_18]:  #524 (line in Coconut source)
        return ListT(  #524 (line in Coconut source)
            for_(self.enumerate, _coconut_base_compose(func, (yield_, 0, False))))  #525 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], ListT[_coconut_typevar_B_19]]) -> ListT[_coconut_typevar_B_19]:  #528 (line in Coconut source)
        return ListT(for_(self.enumerate, lambda x: ((asTypeOf)(func(x), _emptyListT)).enumerate))  #529 (line in Coconut source)


    def __alt__(self, other: ListT[_coconut_typevar_B_20]) -> ListT[_coconut.Union[_coconut_typevar_A_12, _coconut_typevar_B_20]]:  #531 (line in Coconut source)
        return ListT((bind)(self.enumerate, (lambda _: ((asTypeOf)(other, _emptyListT)).enumerate)))  #532 (line in Coconut source)


    @_coconut_tco  #534 (line in Coconut source)
    def __mappend__(self, other: ListT[_coconut_typevar_B_21]) -> ListT[_coconut.Union[_coconut_typevar_A_12, _coconut_typevar_B_21]]:  #534 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #534 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[_coconut_typevar_A_12]:  #536 (line in Coconut source)
        return ListT(  #536 (line in Coconut source)
            hoist(nat, self.enumerate))  #537 (line in Coconut source)


    def __repr__(self) -> str:  #540 (line in Coconut source)
        return "<ListT>"  #540 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumerate',))  #540 (line in Coconut source)

_emptyListT: ListT[T.Any] = ListT.__empty__()  #543 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #543 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def discard(_: T.Any) -> T.Any:  #546 (line in Coconut source)
    """
    discard :: Monad m => a -> m ()
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def toListT(xs: T.Any) -> ListT[T.Any]:  #553 (line in Coconut source)
    """
    toListT :: (Monad m, Enumerable t) => t m a -> ListT m a
    -- a ListT, or a MaybeT as a ListT of at most one element
    """  #557 (line in Coconut source)
    _coconut_case_match_to_4 = xs  #558 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #559 (line in Coconut source)
    if TYPE_CHECKING:  #559 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #559 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, ListT):  #559 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_4, ListT, 'ListT', 1)  #559 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #559 (line in Coconut source)
            _coconut_case_match_check_4 = True  #559 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #559 (line in Coconut source)
        if TYPE_CHECKING:  #559 (line in Coconut source)
            assert _coconut.isinstance(xs, ListT)  #559 (line in Coconut source)
        return xs  #559 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #560 (line in Coconut source)
        if TYPE_CHECKING:  #560 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #561 (line in Coconut source)
            assert not _coconut.isinstance(xs, ListT)  #561 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, MaybeT if TYPE_CHECKING or _coconut_type(MaybeT) is _coconut_type else _coconut_checkable(MaybeT)):  #560 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_4, MaybeT, 'MaybeT', 1)  # type: _coconut_matched_fields  #560 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #560 (line in Coconut source)
                _coconut_case_match_check_4 = True  #560 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #560 (line in Coconut source)
            if TYPE_CHECKING:  #560 (line in Coconut source)
                assert _coconut.isinstance(xs, MaybeT)  #561 (line in Coconut source)
            return ListT(  #560 (line in Coconut source)
                (bind)(  #562 (line in Coconut source)
                _Action(runMaybeT(xs)),  #561 (line in Coconut source)
                (lambda m: yield_(m.x) if (isinstance)(m, Just) else _Return(()))))  #562 (line in Coconut source)
    if TYPE_CHECKING:  #564 (line in Coconut source)
        assert not _coconut.isinstance(xs, _coconut.unhandled_data_type(MaybeT, 1)[0] or MaybeT)  #564 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(xs, _emptyListT)  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListT)  #553 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #567 (line in Coconut source)

@_coconut_tco  #570 (line in Coconut source)
def every(xs: ListT[_coconut_typevar_A_13]) -> Producer[_coconut_typevar_A_13, Unit]:  #567 (line in Coconut source)
    """
    every :: (Monad m, Enumerable t) => t m a -> Producer' a m ()
    """  #570 (line in Coconut source)
    return _coconut_tail_call_of((bind))(for_(toListT(xs).enumerate, yield_), (lambda _: _Return(())))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(every)  #567 (line in Coconut source)


@_coconut_tco  #574 (line in Coconut source)
def runListT(xs: ListT[T.Any]) -> T.Any:  #574 (line in Coconut source)
    """
    runListT :: Monad m => ListT m a -> m ()
    -- runs all of the effects, ignoring the results
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(for_(every(xs), lambda _: _Return(())))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runListT)  #574 (line in Coconut source)


__all__ = [  #582 (line in Coconut source)
    "Proxy",  #583 (line in Coconut source)
    "Effect",  #584 (line in Coconut source)
    "Producer",  #585 (line in Coconut source)
    "Consumer",  #586 (line in Coconut source)
    "Pipe",  #587 (line in Coconut source)
    "asProxy",  #588 (line in Coconut source)
    "runEffect",  #589 (line in Coconut source)
    "Stepped",  #590 (line in Coconut source)
    "Finished",  #591 (line in Coconut source)
    "Awaited",  #592 (line in Coconut source)
    "Yielded",  #593 (line in Coconut source)
    "step",  #594 (line in Coconut source)
    "next",  #595 (line in Coconut source)
    "request",  #596 (line in Coconut source)
    "respond",  #597 (line in Coconut source)
    "yield_",  #598 (line in Coconut source)
    "await_",  #599 (line in Coconut source)
    "each",  #600 (line in Coconut source)
    "cat",  #601 (line in Coconut source)
    "connect",  #602 (line in Coconut source)
    "connectFrom",  #603 (line in Coconut source)
    "for_",  #604 (line in Coconut source)
    "yielding",  #605 (line in Coconut source)
    "feed",  #606 (line in Coconut source)
    "pull",  #607 (line in Coconut source)
    "push", "_coconut_op_U3e_U2d_U3e", "_coconut_op_U3c_U2d_U3c", "_coconut_op_U7e_U3e", "_coconut_op_U3e_U7e", "_coconut_op_U2b_U3e_U3e", "_coconut_op_U3e_U3e_U7e",  #608 (line in Coconut source)
    "ListT",  #615 (line in Coconut source)
    "every",  #616 (line in Coconut source)
    "runListT",  #617 (line in Coconut source)
    "lift",  #618 (line in Coconut source)
    "liftIO",  #619 (line in Coconut source)
    "discard",  #620 (line in Coconut source)
    "toListT",  #621 (line in Coconut source)
    "yieldingFrom",  #622 (line in Coconut source)
    "feedFrom",  #623 (line in Coconut source)
    "through",  #624 (line in Coconut source)
    "proceed",  #625 (line in Coconut source)
    "hoist", "_coconut_op_U3c_U7e", "_coconut_op_U7e_U3c"]  #626 (line in Coconut source)
