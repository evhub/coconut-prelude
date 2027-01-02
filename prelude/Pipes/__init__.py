#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7ada39ba

# Compiled with Coconut version 3.4.0-post_dev144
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
from prelude.base.types import either  #39 (line in Coconut source)
from prelude.base.types import Left  #39 (line in Coconut source)
from prelude.base.types import Right  #39 (line in Coconut source)
from prelude.base.classes import Monadic  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.base.classes import asTypeOf  #40 (line in Coconut source)
from prelude.base.classes import Pure  #40 (line in Coconut source)
from prelude.base.classes import lift  #40 (line in Coconut source)
from prelude.base.classes import liftIO  #40 (line in Coconut source)
from prelude.base.classes import seqM  #40 (line in Coconut source)
from prelude.base.foldable import toList  #43 (line in Coconut source)
from prelude.Control.Monad import forever  #44 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #46 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #46 (line in Coconut source)
from prelude.Data.IORef import IORef  #47 (line in Coconut source)
from prelude.Data.IORef import newIORef  #47 (line in Coconut source)
from prelude.Data.IORef import readIORef  #47 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #47 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #82 (line in Coconut source)
_coconut_typevar_X_0 = _coconut.typing.TypeVar("_coconut_typevar_X_0", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #87 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Proxy: 'Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]'  #50 (line in Coconut source)
class _coconut_union_Proxy(_coconut.union_base, Monadic[_coconut_typevar_R_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #50 (line in Coconut source)
    """
    data Proxy a' a b' b m r
    -- a Monad, MonadTrans, MonadIO, and MonadFail (in the inner monad);
    --  build one from yield_, await_, each, lift, and the functions below
    """  #55 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    if TYPE_CHECKING:  #50 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #50 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Proxy[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #50 (line in Coconut source)
    else:  #50 (line in Coconut source)
        _coconut_union_variants = ('_Return', '_Action', '_Request', '_Respond', '_Under', '_Resume')  #50 (line in Coconut source)

    @staticmethod  #64 (line in Coconut source)
    def __pure__(x: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #65 (line in Coconut source)
        return _Return(x)  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __lift__(m: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #68 (line in Coconut source)
        return _Action(m)  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    def __liftIO__(io: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #71 (line in Coconut source)
        return _Action(liftIO(io))  #71 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __fail__(msg: str) -> Proxy[T.Any, T.Any, T.Any]:  #74 (line in Coconut source)
        from prelude.base.classes import fail  #75 (line in Coconut source)
        return _Action(fail(msg))  #76 (line in Coconut source)


    def __fmap__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], _coconut_typevar_C_0]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_0]:  # pyright: ignore[reportGeneralTypeIssues]  #78 (line in Coconut source)
        return _Under(  #78 (line in Coconut source)
            self, _Then(_coconut_base_compose(func, (_Return, 0, False))))  #79 (line in Coconut source)


    def __bind__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], func: _coconut.typing.Callable[[_coconut_typevar_R_0], Proxy[T.Any, T.Any, _coconut_typevar_C_1]]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_C_1]:  # pyright: ignore[reportGeneralTypeIssues]  #82 (line in Coconut source)
        return _Under(self, _Then(func))  #85 (line in Coconut source)


    def after(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], source: Proxy[_coconut_typevar_X_0, _coconut_typevar_A_0, _coconut_typevar_S_0]) -> Proxy[_coconut_typevar_X_0, _coconut_typevar_B_0, _coconut.Union[_coconut_typevar_R_0, _coconut_typevar_S_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #87 (line in Coconut source)
        """p.after(source) = source >-> p"""  #88 (line in Coconut source)
        return _Under(self, _Upstream(const(source)))  #89 (line in Coconut source)


    @_coconut_tco  #91 (line in Coconut source)
    def __hoist__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], nat: _coconut.typing.Callable[[T.Any], T.Any]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #91 (line in Coconut source)
        return _coconut_tail_call_of(through)(nat, _coconut_lambda_partial(proceed, ident, lambda p: p.__hoist__(nat)), self)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __catch__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]], handler: _coconut.typing.Callable[[BaseException], T.Any]) -> Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        """
            What's thrown by what the proxy does, but not by what it's
            connected to. (Haskell's MonadCatch, and Pipes.Safe's catchP)
            """  #98 (line in Coconut source)
        return _coconut_tail_call_of(through)(  #99 (line in Coconut source)
            _caught,  #100 (line in Coconut source)
            _coconut_lambda_partial(either, _coconut_base_compose(handler, (asProxy, 0, False)), _coconut_lambda_partial(proceed, ident, lambda p: p.__catch__(handler))),  #101 (line in Coconut source)
            self)  #102 (line in Coconut source)


    @staticmethod  #105 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def __mask__(body: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_masked)("mask", body)  #106 (line in Coconut source)


    @staticmethod  #108 (line in Coconut source)
    @_coconut_tco  #109 (line in Coconut source)
    def __uninterruptibleMask__(body: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #109 (line in Coconut source)
        return _coconut_tail_call_of(_masked)("uninterruptibleMask", body)  #110 (line in Coconut source)


    def __repr__(self: _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
        return "<Proxy>"  #112 (line in Coconut source)


    # The context that a proxy runs in is a cons list of frames, innermost first.
    #  A request or a respond looks outwards for the first frame that handles it,
    #  capturing the frames it passes, and _Resume reinstates those when the
    #  handler gives back a value. So connecting pipes, and replacing their yields
    #  or awaits (for_ and feed), are all just frames.

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #50 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Proxy = _coconut.class_named(_coconut_py_str('Proxy'))(_coconut_union_Proxy)  #50 (line in Coconut source)
if TYPE_CHECKING:  #56 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __match_args__ = ('x',)  #56 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Return[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
        @_coconut.property  #56 (line in Coconut source)
        def x(self) -> 'T.Any':  #56 (line in Coconut source)
            raise _coconut.NotImplementedError()  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    class _coconut_data_fields__Return(_coconut.NamedTuple("_Return", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #56 (line in Coconut source)
        __slots__ = ()  #56 (line in Coconut source)
class _Return(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #56 (line in Coconut source)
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
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #56 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #56 (line in Coconut source)
        __iter_getitem__ = None  #56 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #56 (line in Coconut source)
if TYPE_CHECKING:  #57 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __match_args__ = ('m',)  #57 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
        @_coconut.property  #57 (line in Coconut source)
        def m(self) -> 'T.Any':  #57 (line in Coconut source)
            raise _coconut.NotImplementedError()  #57 (line in Coconut source)
else:  #57 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #57 (line in Coconut source)
        __slots__ = ()  #57 (line in Coconut source)
class _Action(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('m',)  #57 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        m: T.Any  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #57 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #57 (line in Coconut source)
        __iter_getitem__ = None  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #57 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __match_args__ = ('x',)  #58 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Request[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def x(self) -> 'T.Any':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields__Request(_coconut.NamedTuple("_Request", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class _Request(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('x',)  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        x: T.Any  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #58 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #59 (line in Coconut source)
        __match_args__ = ('x',)  #59 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Respond[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def x(self) -> 'T.Any':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields__Respond(_coconut.NamedTuple("_Respond", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class _Respond(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('x',)  #59 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        x: T.Any  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #59 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #59 (line in Coconut source)
        __iter_getitem__ = None  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #59 (line in Coconut source)
if TYPE_CHECKING:  #60 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.typing.Tuple['T.Any', '_Frame'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #60 (line in Coconut source)
        __match_args__ = ('p', 'frame')  #60 (line in Coconut source)
        def __new__(cls, p: 'T.Any', frame: '_Frame') -> '_Under[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def p(self) -> 'T.Any':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
        @_coconut.property  #60 (line in Coconut source)
        def frame(self) -> '_Frame':  #60 (line in Coconut source)
            raise _coconut.NotImplementedError()  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    class _coconut_data_fields__Under(_coconut.NamedTuple("_Under", [("p", 'T.Any'), ("frame", '_Frame')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #60 (line in Coconut source)
        __slots__ = ()  #60 (line in Coconut source)
class _Under(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('p', 'frame')  #60 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        p: T.Any  #60 (line in Coconut source)
        frame: _Frame  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (p, frame,) = _coconut.data_field_getters(2)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #60 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #60 (line in Coconut source)
        __iter_getitem__ = None  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('p', 'frame'))  #60 (line in Coconut source)
if TYPE_CHECKING:  #61 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #61 (line in Coconut source)
        __match_args__ = ('captured', 'x')  #61 (line in Coconut source)
        def __new__(cls, captured: 'T.Any', x: 'T.Any') -> '_Resume[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def captured(self) -> 'T.Any':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
        @_coconut.property  #61 (line in Coconut source)
        def x(self) -> 'T.Any':  #61 (line in Coconut source)
            raise _coconut.NotImplementedError()  #61 (line in Coconut source)
else:  #61 (line in Coconut source)
    class _coconut_data_fields__Resume(_coconut.NamedTuple("_Resume", [("captured", 'T.Any'), ("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]):  #61 (line in Coconut source)
        __slots__ = ()  #61 (line in Coconut source)
class _Resume(_coconut_union_Proxy[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut_data_fields__Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _coconut.union_variant, Monadic[_coconut_typevar_R_0]):  #61 (line in Coconut source)
    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('captured', 'x')  #61 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        captured: T.Any  #61 (line in Coconut source)
        x: T.Any  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (captured, x,) = _coconut.data_field_getters(2)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #61 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #61 (line in Coconut source)
        __iter_getitem__ = None  #61 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('captured', 'x'))  #61 (line in Coconut source)

if TYPE_CHECKING:  #50 (line in Coconut source)
    Proxy: _coconut.typing.TypeAlias = _coconut.typing.Union[_Return[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Action[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Request[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Respond[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Under[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0], _Resume[_coconut_typevar_A_0, _coconut_typevar_B_0, _coconut_typevar_R_0]]  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    _coconut_union_Proxy.__union_variants__ = (_Return, _Action, _Request, _Respond, _Under, _Resume)  #50 (line in Coconut source)
    _coconut_union_Proxy.__union__ = _coconut_union_Proxy  #50 (line in Coconut source)
    Proxy = _coconut_union_Proxy  #50 (line in Coconut source)

class _coconut_union__Frame(_coconut.union_base):  #120 (line in Coconut source)
    """What to do with the result, the requests, or the responds of a proxy."""  #121 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    if TYPE_CHECKING:  #120 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Then], _coconut.typing.Type[_Upstream], _coconut.typing.Type[_Downstream], _coconut.typing.Type[_For], _coconut.typing.Type[_Feed], _coconut.typing.Type[_Step], _coconut.typing.Type[_Fold], _coconut.typing.Type[_FoldM]], ...]]'  #120 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Frame]]'  #120 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_union_variants = ('_Then', '_Upstream', '_Downstream', '_For', '_Feed', '_Step', '_Fold', '_FoldM')  #120 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Frame = _coconut.class_named(_coconut_py_str('_Frame'))(_coconut_union__Frame)  #120 (line in Coconut source)
class _Then(_coconut_union__Frame, _coconut.NamedTuple("_Then", [("func", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #122 (line in Coconut source)
    __slots__ = ()  #122 (line in Coconut source)
    _coconut_is_data = True  #122 (line in Coconut source)
    __match_args__ = ('func',)  #122 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #122 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #122 (line in Coconut source)
    def __eq__(self, other):  #122 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #122 (line in Coconut source)
    def __hash__(self):  #122 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #122 (line in Coconut source)
    if not TYPE_CHECKING:  #122 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #122 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #122 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #122 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #122 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #122 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #122 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #122 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #122 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #122 (line in Coconut source)
class _Upstream(_coconut_union__Frame, _coconut.NamedTuple("_Upstream", [("serve", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #123 (line in Coconut source)
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('serve',)  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        serve: _coconut.typing.Callable[[T.Any], T.Any]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serve,) = _coconut.data_field_getters(1)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serve',))  #123 (line in Coconut source)
class _Downstream(_coconut_union__Frame, _coconut.NamedTuple("_Downstream", [("receive", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #124 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('receive',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        receive: _coconut.typing.Callable[[T.Any], T.Any]  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (receive,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('receive',))  #124 (line in Coconut source)
class _For(_coconut_union__Frame, _coconut.NamedTuple("_For", [("body", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #125 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('body',)  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        body: _coconut.typing.Callable[[T.Any], T.Any]  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (body,) = _coconut.data_field_getters(1)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('body',))  #125 (line in Coconut source)
class _Feed(_coconut_union__Frame, _coconut.NamedTuple("_Feed", [("source", '_coconut.typing.Callable[[T.Any], T.Any]')]), _coconut.union_variant):  #126 (line in Coconut source)
    __slots__ = ()  #126 (line in Coconut source)
    _coconut_is_data = True  #126 (line in Coconut source)
    __match_args__ = ('source',)  #126 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #126 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #126 (line in Coconut source)
    def __eq__(self, other):  #126 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #126 (line in Coconut source)
    def __hash__(self):  #126 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #126 (line in Coconut source)
    if not TYPE_CHECKING:  #126 (line in Coconut source)
        source: _coconut.typing.Callable[[T.Any], T.Any]  #126 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #126 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #126 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #126 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #126 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #126 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (source,) = _coconut.data_field_getters(1)  #126 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #126 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('source',))  #126 (line in Coconut source)
class _Step(_coconut_union__Frame, _coconut.collections.namedtuple("_Step", ()), _coconut.union_variant):  #127 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ()  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

class _Fold(_coconut_union__Frame, _coconut.NamedTuple("_Fold", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #128 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #128 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #128 (line in Coconut source)
        acc: T.Any  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #128 (line in Coconut source)
class _FoldM(_coconut_union__Frame, _coconut.NamedTuple("_FoldM", [("step", '_coconut.typing.Callable[[T.Any, T.Any], T.Any]'), ("acc", 'T.Any')]), _coconut.union_variant):  #129 (line in Coconut source)
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('step', 'acc')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #129 (line in Coconut source)
        acc: T.Any  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (step, acc,) = _coconut.data_field_getters(2)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('step', 'acc'))  #129 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    _Frame: _coconut.typing.TypeAlias = _Then | _Upstream | _Downstream | _For | _Feed | _Step | _Fold | _FoldM  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    _coconut_union__Frame.__union_variants__ = (_Then, _Upstream, _Downstream, _For, _Feed, _Step, _Fold, _FoldM)  #120 (line in Coconut source)
    _coconut_union__Frame.__union__ = _coconut_union__Frame  #120 (line in Coconut source)
    _Frame = _coconut_union__Frame  #120 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #132 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #132 (line in Coconut source)
if TYPE_CHECKING:  #132 (line in Coconut source)
    class _coconut_type_first_Stepped(_coconut.type_first['Stepped']): pass  # pyright: ignore[reportMissingTypeArgument]  #132 (line in Coconut source)
class _coconut_union_Stepped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #132 (line in Coconut source)
    """
    How far a proxy got before it did something (what step returns):
    finished with a result, awaited (or requested) with x, or yielded x; the
    last two come with how to go on from there.
    """  #137 (line in Coconut source)
    __slots__ = ()  #132 (line in Coconut source)
    if TYPE_CHECKING:  #132 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]], ...]]'  #132 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Stepped[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]]'  #132 (line in Coconut source)
    else:  #132 (line in Coconut source)
        _coconut_union_variants = ('Finished', 'Awaited', 'Yielded')  #132 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Stepped = _coconut.class_named(_coconut_py_str('Stepped'))(_coconut_union_Stepped)  #132 (line in Coconut source)
if TYPE_CHECKING:  #138 (line in Coconut source)
    class _coconut_data_tuple_Finished(_coconut.typing.Tuple['_coconut_typevar_R_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #138 (line in Coconut source)
        pass  #138 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut_type_first_Stepped, _coconut_data_tuple_Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #138 (line in Coconut source)
        __match_args__ = ('result',)  #138 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_R_1') -> 'Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut_typevar_R_1]':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
        @_coconut.property  #138 (line in Coconut source)
        def result(self) -> '_coconut_typevar_R_1':  #138 (line in Coconut source)
            raise _coconut.NotImplementedError()  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    class _coconut_data_fields_Finished(_coconut.NamedTuple("Finished", [("result", '_coconut_typevar_R_1')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #138 (line in Coconut source)
        __slots__ = ()  #138 (line in Coconut source)
class Finished(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('result',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        result: _coconut_typevar_R_1  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #138 (line in Coconut source)
if TYPE_CHECKING:  #139 (line in Coconut source)
    class _coconut_data_tuple_Awaited(_coconut.typing.Tuple['T.Any', '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #139 (line in Coconut source)
        pass  #139 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut_type_first_Stepped, _coconut_data_tuple_Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #139 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #139 (line in Coconut source)
        def __new__(cls, x: 'T.Any', resume: '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #139 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def x(self) -> 'T.Any':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
        @_coconut.property  #139 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #139 (line in Coconut source)
            raise _coconut.NotImplementedError()  #139 (line in Coconut source)
else:  #139 (line in Coconut source)
    class _coconut_data_fields_Awaited(_coconut.NamedTuple("Awaited", [("x", 'T.Any'), ("resume", '_coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #139 (line in Coconut source)
        __slots__ = ()  #139 (line in Coconut source)
class Awaited(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #139 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        x: T.Any  #139 (line in Coconut source)
        resume: _coconut.typing.Callable[[_coconut_typevar_A_1], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #139 (line in Coconut source)
if TYPE_CHECKING:  #140 (line in Coconut source)
    class _coconut_data_tuple_Yielded(_coconut.typing.Tuple['_coconut_typevar_B_1', '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #140 (line in Coconut source)
        pass  #140 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut_type_first_Stepped, _coconut_data_tuple_Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #140 (line in Coconut source)
        __match_args__ = ('x', 'resume')  #140 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_B_1', resume: '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]'):  #140 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #140 (line in Coconut source)
        @_coconut.property  #140 (line in Coconut source)
        def x(self) -> '_coconut_typevar_B_1':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
        @_coconut.property  #140 (line in Coconut source)
        def resume(self) -> '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]':  #140 (line in Coconut source)
            raise _coconut.NotImplementedError()  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    class _coconut_data_fields_Yielded(_coconut.NamedTuple("Yielded", [("x", '_coconut_typevar_B_1'), ("resume", '_coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]):  #140 (line in Coconut source)
        __slots__ = ()  #140 (line in Coconut source)
class Yielded(_coconut_union_Stepped[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut_data_fields_Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], _coconut.union_variant):  #140 (line in Coconut source)
    __slots__ = ()  #140 (line in Coconut source)
    _coconut_is_data = True  #140 (line in Coconut source)
    __match_args__ = ('x', 'resume')  #140 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #140 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #140 (line in Coconut source)
    def __eq__(self, other):  #140 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #140 (line in Coconut source)
    def __hash__(self):  #140 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        x: _coconut_typevar_B_1  #140 (line in Coconut source)
        resume: _coconut.typing.Callable[[T.Any], Proxy[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #140 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #140 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #140 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #140 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #140 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #140 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #140 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, resume,) = _coconut.data_field_getters(2)  #140 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #140 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'resume'))  #140 (line in Coconut source)


#: Effect m r: neither awaits nor yields, so runEffect can run it
if TYPE_CHECKING:  #132 (line in Coconut source)
    _coconut_never_type_Stepped: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Finished[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Awaited[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any], _coconut_data_tuple_Yielded[_coconut.typing.Any, _coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #132 (line in Coconut source)
    Stepped: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Stepped, Finished[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Awaited[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1], Yielded[_coconut_typevar_A_1, _coconut_typevar_B_1, _coconut_typevar_R_1]]  #132 (line in Coconut source)
else:  #132 (line in Coconut source)
    _coconut_union_Stepped.__union_variants__ = (Finished, Awaited, Yielded)  #132 (line in Coconut source)
    _coconut_union_Stepped.__union__ = _coconut_union_Stepped  #132 (line in Coconut source)
    Stepped = _coconut_union_Stepped  #132 (line in Coconut source)

_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #144 (line in Coconut source)
if TYPE_CHECKING:  #144 (line in Coconut source)
    Effect = _coconut.TypeAliasType("Effect", 'Proxy[object, T.Never, _coconut_typevar_R_2]', type_params=(_coconut_typevar_R_2,))  # type: _coconut.typing.TypeAlias  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    Effect = _coconut_type_alias('Effect', 'Proxy[object, T.Never, _coconut_typevar_R_2]', _coconut.globals(), None, None, (_coconut_typevar_R_2,))  #144 (line in Coconut source)

#: Producer b m r: yields Bs
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #146 (line in Coconut source)
_coconut_typevar_R_3 = _coconut.typing.TypeVar("_coconut_typevar_R_3", infer_variance=True)  #146 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    Producer = _coconut.TypeAliasType("Producer", 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', type_params=(_coconut_typevar_B_2, _coconut_typevar_R_3,))  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    Producer = _coconut_type_alias('Producer', 'Proxy[object, _coconut_typevar_B_2, _coconut_typevar_R_3]', _coconut.globals(), None, None, (_coconut_typevar_B_2, _coconut_typevar_R_3,))  #146 (line in Coconut source)

#: Consumer a m r: awaits As
_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_R_4 = _coconut.typing.TypeVar("_coconut_typevar_R_4", infer_variance=True)  #148 (line in Coconut source)
if TYPE_CHECKING:  #148 (line in Coconut source)
    Consumer = _coconut.TypeAliasType("Consumer", 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', type_params=(_coconut_typevar_A_2, _coconut_typevar_R_4,))  # type: _coconut.typing.TypeAlias  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    Consumer = _coconut_type_alias('Consumer', 'Proxy[_coconut_typevar_A_2, T.Never, _coconut_typevar_R_4]', _coconut.globals(), None, None, (_coconut_typevar_A_2, _coconut_typevar_R_4,))  #148 (line in Coconut source)

#: Pipe a b m r: awaits As and yields Bs
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_R_5 = _coconut.typing.TypeVar("_coconut_typevar_R_5", infer_variance=True)  #150 (line in Coconut source)
if TYPE_CHECKING:  #150 (line in Coconut source)
    Pipe = _coconut.TypeAliasType("Pipe", 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', type_params=(_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  # type: _coconut.typing.TypeAlias  #150 (line in Coconut source)
else:  #150 (line in Coconut source)
    Pipe = _coconut_type_alias('Pipe', 'Proxy[_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5]', _coconut.globals(), None, None, (_coconut_typevar_A_3, _coconut_typevar_B_3, _coconut_typevar_R_5,))  #150 (line in Coconut source)



@_coconut_tco  #153 (line in Coconut source)
def asProxy(p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #153 (line in Coconut source)
    """
    asProxy :: Proxy a' a b' b m r -> Proxy a' a b' b m r
    -- resolves placeholders like pure(x) and lift(m) to Proxy
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(p, _Return(None))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asProxy)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _run(p: Proxy[T.Any, T.Any, T.Any], frames: T.Any) -> T.Any:  #161 (line in Coconut source)
    """Run p in the given frames, as an action of the inner monad."""  #162 (line in Coconut source)
    while True:  #161 (line in Coconut source)
        _coconut_case_match_to_0 = p  #162 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #164 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #164 (line in Coconut source)
            x = _coconut.unmatched  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, _Return):  #164 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_data_fields(_coconut_case_match_to_0, _Return, '_Return', 1)  #164 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_0:  #164 (line in Coconut source)
            x = _coconut_match_set_name_x  #164 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #164 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #165 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut.unmatched  #166 (line in Coconut source)
                _coconut_match_set_name_frame = _coconut.unmatched  #166 (line in Coconut source)
                inner = _coconut.unmatched  #166 (line in Coconut source)
                frame = _coconut.unmatched  #166 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Under):  #166 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_case_match_to_0, _Under, '_Under', 2)  #166 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #166 (line in Coconut source)
                    _coconut_match_set_name_inner = _coconut_match_temp_1[0]  #166 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_1[1]  #166 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0:  #166 (line in Coconut source)
                inner = _coconut_match_set_name_inner  #166 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #166 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
                try:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = _run is _coconut_recursive_func_0  #167 (line in Coconut source)
                except _coconut.NameError:  #167 (line in Coconut source)
                    _coconut_tre_check_0 = False  #167 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #167 (line in Coconut source)
                    (p, frames,) = (asProxy(inner), (frame, frames),)  #167 (line in Coconut source)
                    continue  #167 (line in Coconut source)
                else:  #167 (line in Coconut source)
                    return _coconut_tail_call_of(_run)(asProxy(inner), (frame, frames))  #167 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
            if TYPE_CHECKING:  #168 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
                _coconut_match_set_name_captured = _coconut.unmatched  #168 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #168 (line in Coconut source)
                captured = _coconut.unmatched  #168 (line in Coconut source)
                value = _coconut.unmatched  #168 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Resume):  #168 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_data_fields(_coconut_case_match_to_0, _Resume, '_Resume', 2)  #168 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #168 (line in Coconut source)
                    _coconut_match_set_name_captured = _coconut_match_temp_2[0]  #168 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_2[1]  #168 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #168 (line in Coconut source)
            if _coconut_case_match_check_0:  #168 (line in Coconut source)
                captured = _coconut_match_set_name_captured  #168 (line in Coconut source)
                value = _coconut_match_set_name_value  #168 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)(value, captured, frames)  #169 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #170 (line in Coconut source)
            if not TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, _Action)  #170 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #170 (line in Coconut source)
                if TYPE_CHECKING:  #170 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #170 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut.unmatched  #170 (line in Coconut source)
                    result = _coconut.unmatched  #170 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Action)):  #170 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #170 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #170 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #170 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, Pure if TYPE_CHECKING or _coconut_type(Pure) is _coconut_type else _coconut_checkable(Pure)):  #170 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Pure, 'Pure', 1)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #170 (line in Coconut source)
                                _coconut_match_set_name_result = _coconut_match_temp_5[0]  #170 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #170 (line in Coconut source)
                if _coconut_case_match_check_0:  #170 (line in Coconut source)
                    result = _coconut_match_set_name_result  #170 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
                return _coconut_tail_call_of(_return)(result, frames)  #171 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut.unmatched  #172 (line in Coconut source)
                    m = _coconut.unmatched  #172 (line in Coconut source)
                if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, _Action)):  #172 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_0, _Action, '_Action', 1)  #172 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_6[0]  #172 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #172 (line in Coconut source)
                if _coconut_case_match_check_0:  #172 (line in Coconut source)
                    m = _coconut_match_set_name_m  #172 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #172 (line in Coconut source)
                return _coconut_tail_call_of((bind))(m, (lambda y: _return(y, frames)))  #173 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut.unmatched  #175 (line in Coconut source)
                sent = _coconut.unmatched  #175 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Request):  #175 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_0, _Request, '_Request', 1)  #175 (line in Coconut source)
                if _coconut_match_temp_7 is not None:  #175 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_7[0]  #175 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_case_match_check_0:  #175 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #175 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
                return _coconut_tail_call_of(_request)(sent, frames, ())  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #177 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut.unmatched  #177 (line in Coconut source)
                sent = _coconut.unmatched  #177 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Respond):  #177 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_0, _Respond, '_Respond', 1)  #177 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #177 (line in Coconut source)
                    _coconut_match_set_name_sent = _coconut_match_temp_8[0]  #177 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #177 (line in Coconut source)
            if _coconut_case_match_check_0:  #177 (line in Coconut source)
                sent = _coconut_match_set_name_sent  #177 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(sent, frames, ())  #178 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                assert not _coconut.isinstance(p, (_Return, _Under, _Resume, _Action, _Request, _Respond))  #180 (line in Coconut source)
            raise TypeError(  #181 (line in Coconut source)
                f"not a proxy (use lift(m) for an action of the inner monad): {p!r}")  #182 (line in Coconut source)
        return None  #161 (line in Coconut source)

_coconut_recursive_func_0 = _run  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #161 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _return(x: T.Any, frames: T.Any) -> T.Any:  #186 (line in Coconut source)
    """Run the frames after the proxy inside them has returned x."""  #187 (line in Coconut source)
    while True:  #186 (line in Coconut source)
        if not frames:  #188 (line in Coconut source)
            return _coconut_tail_call_of(pure)(x)  #189 (line in Coconut source)
        frame, rest = frames  #190 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #191 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #192 (line in Coconut source)
        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #192 (line in Coconut source)
            _coconut_match_set_name_func = _coconut.unmatched  #192 (line in Coconut source)
            func = _coconut.unmatched  #192 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Then):  #192 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Then and _coconut.len(_coconut_case_match_to_1) == 1 else _coconut_match_data_fields(_coconut_case_match_to_1, _Then, '_Then', 1)  #192 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #192 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9[0]  #192 (line in Coconut source)
                _coconut_case_match_check_1 = True  #192 (line in Coconut source)
        if _coconut_case_match_check_1:  #192 (line in Coconut source)
            func = _coconut_match_set_name_func  #192 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #192 (line in Coconut source)
            return _coconut_tail_call_of(_run)(asProxy(func(x)), rest)  #193 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Step):  #194 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Step and _coconut.len(_coconut_case_match_to_1) == 0 else _coconut_match_data_fields(_coconut_case_match_to_1, _Step, '_Step', 0)  #194 (line in Coconut source)
                if _coconut_match_temp_10 is not None:  #194 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #194 (line in Coconut source)
                try:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #195 (line in Coconut source)
                except _coconut.NameError:  #195 (line in Coconut source)
                    _coconut_tre_check_0 = False  #195 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #195 (line in Coconut source)
                    (x, frames,) = (Finished(x), rest,)  #195 (line in Coconut source)
                    continue  #195 (line in Coconut source)
                else:  #195 (line in Coconut source)
                    return _coconut_tail_call_of(_return)(Finished(x), rest)  #195 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #196 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #196 (line in Coconut source)
                acc = _coconut.unmatched  #196 (line in Coconut source)
            _coconut_case_match_check_1 = True  #196 (line in Coconut source)
            if _coconut_case_match_check_1:  #196 (line in Coconut source)
                _coconut_case_match_check_1 = False  #196 (line in Coconut source)
                if not _coconut_case_match_check_1:  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _Fold):  #196 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Fold and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _Fold, '_Fold', 2)  #196 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #196 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_11[1]  #196 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #196 (line in Coconut source)
                    if _coconut_case_match_check_1:  #196 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #196 (line in Coconut source)

                if not _coconut_case_match_check_1:  #196 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_1, _FoldM):  #196 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _FoldM and _coconut.len(_coconut_case_match_to_1) == 2 else _coconut_match_data_fields(_coconut_case_match_to_1, _FoldM, '_FoldM', 2)  #196 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #196 (line in Coconut source)
                            _coconut_match_set_name_acc = _coconut_match_temp_12[1]  #196 (line in Coconut source)
                            _coconut_case_match_check_1 = True  #196 (line in Coconut source)
                    if _coconut_case_match_check_1:  #196 (line in Coconut source)
                        acc = _coconut_match_set_name_acc  #196 (line in Coconut source)

            if _coconut_case_match_check_1 is True:  #196 (line in Coconut source)
                try:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #197 (line in Coconut source)
                except _coconut.NameError:  #197 (line in Coconut source)
                    _coconut_tre_check_0 = False  #197 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #197 (line in Coconut source)
                    (x, frames,) = ((acc, x), rest,)  #197 (line in Coconut source)
                    continue  #197 (line in Coconut source)
                else:  #197 (line in Coconut source)
                    return _coconut_tail_call_of(_return)((acc, x), rest)  #197 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
            try:  #199 (line in Coconut source)
                _coconut_tre_check_0 = _return is _coconut_recursive_func_1  #199 (line in Coconut source)
            except _coconut.NameError:  #199 (line in Coconut source)
                _coconut_tre_check_0 = False  #199 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #199 (line in Coconut source)
                (x, frames,) = (x, rest,)  #199 (line in Coconut source)
                continue  #199 (line in Coconut source)
            else:  #199 (line in Coconut source)
                return _coconut_tail_call_of(_return)(x, rest)  #199 (line in Coconut source)

        return None  #186 (line in Coconut source)

_coconut_recursive_func_1 = _return  #186 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_return)  #186 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _reinstate(x: T.Any, captured: T.Any, frames: T.Any) -> T.Any:  #202 (line in Coconut source)
    """Return x to the captured frames (outermost first), put back around frames."""  #203 (line in Coconut source)
    while True:  #202 (line in Coconut source)
        if not captured:  #204 (line in Coconut source)
            return _coconut_tail_call_of(_return)(x, frames)  #205 (line in Coconut source)
        frame, rest = captured  #206 (line in Coconut source)
        try:  #207 (line in Coconut source)
            _coconut_tre_check_0 = _reinstate is _coconut_recursive_func_2  #207 (line in Coconut source)
        except _coconut.NameError:  #207 (line in Coconut source)
            _coconut_tre_check_0 = False  #207 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #207 (line in Coconut source)
            (x, captured, frames,) = (x, rest, (frame, frames),)  #207 (line in Coconut source)
            continue  #207 (line in Coconut source)
        else:  #207 (line in Coconut source)
            return _coconut_tail_call_of(_reinstate)(x, rest, (frame, frames))  #207 (line in Coconut source)
        return None  #202 (line in Coconut source)






_coconut_recursive_func_2 = _reinstate  #202 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reinstate)  #202 (line in Coconut source)


# These two find the frame that handles a request or a respond. The frames in
#  between are nearly always _Then, so that comes first.
@_coconut_tco  #214 (line in Coconut source)
def _request(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #214 (line in Coconut source)
    while True:  #214 (line in Coconut source)
        if not frames:  #215 (line in Coconut source)
            raise TypeError("runEffect: the proxy still awaits")  #216 (line in Coconut source)
        frame, rest = frames  #217 (line in Coconut source)
        _coconut_case_match_to_2 = frame  #218 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #219 (line in Coconut source)
        if TYPE_CHECKING:  #219 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #219 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, _Then):  #219 (line in Coconut source)
            _coconut_case_match_check_2 = True  #219 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #219 (line in Coconut source)
            try:  #220 (line in Coconut source)
                _coconut_tre_check_0 = _request is _coconut_recursive_func_3  #220 (line in Coconut source)
            except _coconut.NameError:  #220 (line in Coconut source)
                _coconut_tre_check_0 = False  #220 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #220 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #220 (line in Coconut source)
                continue  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #220 (line in Coconut source)


        if _coconut_case_match_check_2 is False:  #222 (line in Coconut source)
            if TYPE_CHECKING:  #222 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #222 (line in Coconut source)
                _coconut_match_set_name_serve = _coconut.unmatched  #222 (line in Coconut source)
                serve = _coconut.unmatched  #222 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Upstream):  #222 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Upstream and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Upstream, '_Upstream', 1)  #222 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #222 (line in Coconut source)
                    _coconut_match_set_name_serve = _coconut_match_temp_13[0]  #222 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #222 (line in Coconut source)
            if _coconut_case_match_check_2:  #222 (line in Coconut source)
                serve = _coconut_match_set_name_serve  #222 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #222 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(serve(x)), (_Downstream(_coconut_partial(_Resume, captured)), rest))  #223 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #224 (line in Coconut source)
            if TYPE_CHECKING:  #224 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #224 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Upstream))  #224 (line in Coconut source)
                _coconut_match_set_name_source = _coconut.unmatched  #224 (line in Coconut source)
                source = _coconut.unmatched  #224 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Feed):  #224 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Feed and _coconut.len(_coconut_case_match_to_2) == 1 else _coconut_match_data_fields(_coconut_case_match_to_2, _Feed, '_Feed', 1)  #224 (line in Coconut source)
                if _coconut_match_temp_14 is not None:  #224 (line in Coconut source)
                    _coconut_match_set_name_source = _coconut_match_temp_14[0]  #224 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #224 (line in Coconut source)
            if _coconut_case_match_check_2:  #224 (line in Coconut source)
                source = _coconut_match_set_name_source  #224 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    assert _coconut.isinstance(frame, _Feed)  #224 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #225 (line in Coconut source)
                    asProxy(source(x)),  #226 (line in Coconut source)
                    (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #227 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #230 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Step):  #230 (line in Coconut source)
                _coconut_case_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #230 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Awaited(x, _coconut_partial(_Resume, captured)), rest)  #231 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Feed, _Step))  #233 (line in Coconut source)
            return _coconut_tail_call_of(_request)(x, rest, (frame, captured))  #234 (line in Coconut source)
        return None  #214 (line in Coconut source)

_coconut_recursive_func_3 = _request  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #214 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _respond(x: T.Any, frames: T.Any, captured: T.Any) -> T.Any:  #237 (line in Coconut source)
    while True:  #237 (line in Coconut source)
        if not frames:  #238 (line in Coconut source)
            raise TypeError("runEffect: the proxy still yields")  #239 (line in Coconut source)
        frame, rest = frames  #240 (line in Coconut source)
        _coconut_case_match_to_3 = frame  #241 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Then):  #242 (line in Coconut source)
            _coconut_case_match_check_3 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                assert _coconut.isinstance(frame, _Then)  #242 (line in Coconut source)
            try:  #243 (line in Coconut source)
                _coconut_tre_check_0 = _respond is _coconut_recursive_func_4  #243 (line in Coconut source)
            except _coconut.NameError:  #243 (line in Coconut source)
                _coconut_tre_check_0 = False  #243 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #243 (line in Coconut source)
                (x, frames, captured,) = (x, rest, (frame, captured),)  #243 (line in Coconut source)
                continue  #243 (line in Coconut source)
            else:  #243 (line in Coconut source)
                return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #243 (line in Coconut source)


        if _coconut_case_match_check_3 is False:  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #245 (line in Coconut source)
                _coconut_match_set_name_receive = _coconut.unmatched  #245 (line in Coconut source)
                receive = _coconut.unmatched  #245 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Downstream):  #245 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Downstream and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _Downstream, '_Downstream', 1)  #245 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #245 (line in Coconut source)
                    _coconut_match_set_name_receive = _coconut_match_temp_15[0]  #245 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #245 (line in Coconut source)
            if _coconut_case_match_check_3:  #245 (line in Coconut source)
                receive = _coconut_match_set_name_receive  #245 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #245 (line in Coconut source)
                return _coconut_tail_call_of(_run)(asProxy(receive(x)), (_Upstream(_coconut_partial(_Resume, captured)), rest))  #246 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #247 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_Then, _Downstream))  #247 (line in Coconut source)
                _coconut_match_set_name_body = _coconut.unmatched  #247 (line in Coconut source)
                body = _coconut.unmatched  #247 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _For):  #247 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _For and _coconut.len(_coconut_case_match_to_3) == 1 else _coconut_match_data_fields(_coconut_case_match_to_3, _For, '_For', 1)  #247 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #247 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_16[0]  #247 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #247 (line in Coconut source)
            if _coconut_case_match_check_3:  #247 (line in Coconut source)
                body = _coconut_match_set_name_body  #247 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #247 (line in Coconut source)
                if TYPE_CHECKING:  #247 (line in Coconut source)
                    assert _coconut.isinstance(frame, _For)  #247 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #248 (line in Coconut source)
                    asProxy(body(x)), (_Then(lambda y: _Under(_Resume(captured, y), frame)), rest))  #249 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #251 (line in Coconut source)
                _coconut_match_set_name_func = _coconut.unmatched  #251 (line in Coconut source)
                _coconut_match_set_name_acc = _coconut.unmatched  #251 (line in Coconut source)
                func = _coconut.unmatched  #251 (line in Coconut source)
                acc = _coconut.unmatched  #251 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Fold):  #251 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Fold and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _Fold, '_Fold', 2)  #251 (line in Coconut source)
                if _coconut_match_temp_17 is not None:  #251 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_17[0]  #251 (line in Coconut source)
                    _coconut_match_set_name_acc = _coconut_match_temp_17[1]  #251 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #251 (line in Coconut source)
            if _coconut_case_match_check_3:  #251 (line in Coconut source)
                func = _coconut_match_set_name_func  #251 (line in Coconut source)
                acc = _coconut_match_set_name_acc  #251 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #251 (line in Coconut source)
                return _coconut_tail_call_of(_reinstate)((), captured, (_Fold(func, func(acc, x)), rest))  #252 (line in Coconut source)
        if _coconut_case_match_check_3 is False:  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #253 (line in Coconut source)
                _coconut_match_set_name_funcM = _coconut.unmatched  #253 (line in Coconut source)
                _coconut_match_set_name_accM = _coconut.unmatched  #253 (line in Coconut source)
                funcM = _coconut.unmatched  #253 (line in Coconut source)
                accM = _coconut.unmatched  #253 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _FoldM):  #253 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _FoldM and _coconut.len(_coconut_case_match_to_3) == 2 else _coconut_match_data_fields(_coconut_case_match_to_3, _FoldM, '_FoldM', 2)  #253 (line in Coconut source)
                if _coconut_match_temp_18 is not None:  #253 (line in Coconut source)
                    _coconut_match_set_name_funcM = _coconut_match_temp_18[0]  #253 (line in Coconut source)
                    _coconut_match_set_name_accM = _coconut_match_temp_18[1]  #253 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #253 (line in Coconut source)
            if _coconut_case_match_check_3:  #253 (line in Coconut source)
                funcM = _coconut_match_set_name_funcM  #253 (line in Coconut source)
                accM = _coconut_match_set_name_accM  #253 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #253 (line in Coconut source)
                return _coconut_tail_call_of(_run)(  #254 (line in Coconut source)
                    _Action(funcM(accM, x)), (  #255 (line in Coconut source)
                        _Then(  #257 (line in Coconut source)
                            lambda new_acc: _Under(_Resume(captured, ()), _FoldM(funcM, new_acc))),  #258 (line in Coconut source)
                        rest))  #260 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #264 (line in Coconut source)
            if TYPE_CHECKING:  #264 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #264 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_3, _Step):  #264 (line in Coconut source)
                _coconut_case_match_check_3 = True  #264 (line in Coconut source)
            if _coconut_case_match_check_3 is True:  #264 (line in Coconut source)
                return _coconut_tail_call_of(_return)(Yielded(x, _coconut_partial(_Resume, captured)), rest)  #265 (line in Coconut source)

        if _coconut_case_match_check_3 is False:  #267 (line in Coconut source)
            if TYPE_CHECKING:  #267 (line in Coconut source)
                assert not _coconut.isinstance(frame, (_For, _Fold, _FoldM, _Step))  #267 (line in Coconut source)
            return _coconut_tail_call_of(_respond)(x, rest, (frame, captured))  #268 (line in Coconut source)
        return None  #237 (line in Coconut source)

_coconut_recursive_func_4 = _respond  #237 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #237 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def runEffect(effect: Effect[T.Any]) -> T.Any:  #271 (line in Coconut source)
    """
    runEffect :: Monad m => Effect m r -> m r
    -- a TypeError if anything is still awaited or yielded
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(_run)(asProxy(effect), ())  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runEffect)  #271 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #279 (line in Coconut source)
_coconut_typevar_R_6 = _coconut.typing.TypeVar("_coconut_typevar_R_6", infer_variance=True)  #279 (line in Coconut source)

def step(p: Proxy[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]) -> Proxy[T.Any, T.Any, Stepped[_coconut_typevar_A_4, _coconut_typevar_B_4, _coconut_typevar_R_6]]:  #279 (line in Coconut source)
    """
    step(p) runs p until it finishes, awaits, or yields. It's what to write a
    stage with when that stage has to look inside of another one, as
    Pipes.Prelude's tee and zip do.
    """  #284 (line in Coconut source)
    return _Under(p, _Step())  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(step)  #279 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def through(  #288 (line in Coconut source)
    run: _coconut.typing.Callable[[T.Any], T.Any],  #289 (line in Coconut source)
    go_on: _coconut.typing.Callable[[T.Any], T.Any],  #290 (line in Coconut source)
    p: T.Any  #291 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #292 (line in Coconut source)
    """
    through(run, go_on, p) changes the monad that p runs in: p goes up to its
    next await or yield as one action of its own monad, which run turns into
    an action of another, and go_on makes the rest of the proxy from that
    action's result. It's what hoist and Pipes.Lift are made of.
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(run(runEffect(step(p)))), go_on)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(through)  #288 (line in Coconut source)


if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def proceed(done: _coconut.typing.Callable[[T.Any], T.Any], again: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]], stepped: Stepped[T.Any, T.Any, T.Any]) -> Proxy[T.Any, T.Any, T.Any]:  #302 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #302 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #302 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Awaited) or _coconut.isinstance(stepped, Yielded):  #302 (line in Coconut source)
                pass  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #302 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #313 (line in Coconut source)
            result = stepped.result  #313 (line in Coconut source)
            return _Return(done(result))  #313 (line in Coconut source)
        if _coconut.isinstance(stepped, Awaited):  #314 (line in Coconut source)
            _coconut_case_x_0 = stepped.x  #314 (line in Coconut source)
            _coconut_case_resume_0 = stepped.resume  #314 (line in Coconut source)
            return (bind)(_Request(_coconut_case_x_0), (lambda y: again(_coconut_case_resume_0(y))))  #314 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #315 (line in Coconut source)
            _coconut_case_x_1 = stepped.x  #315 (line in Coconut source)
            _coconut_case_resume_1 = stepped.resume  #315 (line in Coconut source)
            return (bind)(_Respond(_coconut_case_x_1), (lambda y: again(_coconut_case_resume_1(y))))  #315 (line in Coconut source)


        raise _coconut.NotImplementedError  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('3 done, again, stepped', {"done": '_coconut.typing.Callable[[T.Any], T.Any]', "again": '_coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]', "stepped": 'Stepped[T.Any, T.Any, T.Any]', "return": 'Proxy[T.Any, T.Any, T.Any]'})  #302 (line in Coconut source)
    def proceed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """
    proceed(done, again, stepped) is the proxy that goes on from stepped, by
    returning done(result), or by awaiting or yielding what it did and then
    going on with again(the rest of the proxy).
    """  #302 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not _coconut_match_check_0:  #313 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("done" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_done = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[2]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Finished):  #313 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_temp_19 if _coconut_type(_coconut_match_temp_19) is Finished and _coconut.len(_coconut_match_temp_19) == 1 else _coconut_match_data_fields(_coconut_match_temp_19, Finished, 'Finished', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_20[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_0 = True  #313 (line in Coconut source)
            if _coconut_match_check_0:  #313 (line in Coconut source)
                done = _coconut_match_set_name_done  #313 (line in Coconut source)
                result = _coconut_match_set_name_result  #313 (line in Coconut source)

                return _Return(done(result))  #313 (line in Coconut source)

        if not _coconut_match_check_0:  #314 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #314 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Awaited):  #314 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Awaited and _coconut.len(_coconut_match_temp_21) == 2 else _coconut_match_data_fields(_coconut_match_temp_21, Awaited, 'Awaited', 2)  #314 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #314 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_22[1]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_0 = True  #314 (line in Coconut source)
            if _coconut_match_check_0:  #314 (line in Coconut source)
                again = _coconut_match_set_name_again  #314 (line in Coconut source)
                x = _coconut_match_set_name_x  #314 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #314 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Request(x), (lambda y: again(resume(y))))  #314 (line in Coconut source)

        if not _coconut_match_check_0:  #315 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("again" not in _coconut_match_kwargs):  #315 (line in Coconut source)
                _coconut_match_set_name_again = _coconut_match_args[1]  #315 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2]  #315 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Yielded):  #315 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Yielded and _coconut.len(_coconut_match_temp_23) == 2 else _coconut_match_data_fields(_coconut_match_temp_23, Yielded, 'Yielded', 2)  #315 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #315 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_24[0]  #315 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_24[1]  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_0 = True  #315 (line in Coconut source)
            if _coconut_match_check_0:  #315 (line in Coconut source)
                again = _coconut_match_set_name_again  #315 (line in Coconut source)
                x = _coconut_match_set_name_x  #315 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #315 (line in Coconut source)

                return _coconut_tail_call_of((bind))(_Respond(x), (lambda y: again(resume(y))))  #315 (line in Coconut source)



        if _coconut_match_check_0 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def proceed', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #318 (line in Coconut source)
_coconut_typevar_R_7 = _coconut.typing.TypeVar("_coconut_typevar_R_7", infer_variance=True)  #318 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def next(p: Producer[_coconut_typevar_B_5, _coconut_typevar_R_7]) -> T.Any:  #318 (line in Coconut source)
    """
    next :: Monad m => Producer a m r -> m (Either r (a, Producer a m r))
    -- the first value and the rest of the producer, or its result
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(_next(p))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(next)  #318 (line in Coconut source)


_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #326 (line in Coconut source)
_coconut_typevar_R_8 = _coconut.typing.TypeVar("_coconut_typevar_R_8", infer_variance=True)  #326 (line in Coconut source)

def _next(  #326 (line in Coconut source)
    p: Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]  #327 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, Either[_coconut_typevar_R_8, (_coconut.typing.Tuple[_coconut_typevar_B_6, Producer[_coconut_typevar_B_6, _coconut_typevar_R_8]])]]:  #328 (line in Coconut source)
    return _Under(step(p), _Then(_coconut_base_compose(_as_either, (_Return, 0, False))))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #326 (line in Coconut source)


if TYPE_CHECKING:  #332 (line in Coconut source)
    _coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #332 (line in Coconut source)
    _coconut_typevar_R_9 = _coconut.typing.TypeVar("_coconut_typevar_R_9", infer_variance=True)  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def _as_either(stepped: Stepped[T.Any, _coconut_typevar_B_7, _coconut_typevar_R_9]) -> Either[_coconut_typevar_R_9, (_coconut.typing.Tuple[_coconut_typevar_B_7, Producer[_coconut_typevar_B_7, _coconut_typevar_R_9]])]:  #332 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #332 (line in Coconut source)
            if _coconut.isinstance(stepped, Finished) or _coconut.isinstance(stepped, Yielded) or _coconut.isinstance(stepped, Awaited):  #332 (line in Coconut source)
                pass  #332 (line in Coconut source)
            else:  #332 (line in Coconut source)
                _coconut.match_must_be_total(stepped)  #332 (line in Coconut source)
        if _coconut.isinstance(stepped, Finished):  #334 (line in Coconut source)
            result = stepped.result  #334 (line in Coconut source)
            return Left(result)  #334 (line in Coconut source)
        if _coconut.isinstance(stepped, Yielded):  #335 (line in Coconut source)
            x = stepped.x  #335 (line in Coconut source)
            resume = stepped.resume  #335 (line in Coconut source)
            return Right((x, resume(())))  #335 (line in Coconut source)
        _coconut_case_item_0 = stepped  #336 (line in Coconut source)
        if _coconut.bool():  #336 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Awaited)  #336 (line in Coconut source)
            raise TypeError("next: the producer awaits")  #337 (line in Coconut source)


        # Exceptions, as Control.Monad.Catch has them. These only change what the proxy
        #  does from one await or yield to the next, and not what others do meanwhile:


        raise _coconut.NotImplementedError  #332 (line in Coconut source)
else:  #332 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    @_coconut_match_params('1 stepped')  #332 (line in Coconut source)
    def _as_either(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #332 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #332 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #332 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #332 (line in Coconut source)
        if not _coconut_match_check_1:  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, Finished):  #334 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is Finished and _coconut.len(_coconut_match_temp_25) == 1 else _coconut_match_data_fields(_coconut_match_temp_25, Finished, 'Finished', 1)  #334 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_result = _coconut_match_temp_26[0]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_match_check_1:  #334 (line in Coconut source)
                result = _coconut_match_set_name_result  #334 (line in Coconut source)

                return _coconut_tail_call_of(Left)(result)  #334 (line in Coconut source)

        if not _coconut_match_check_1:  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Yielded):  #335 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is Yielded and _coconut.len(_coconut_match_temp_27) == 2 else _coconut_match_data_fields(_coconut_match_temp_27, Yielded, 'Yielded', 2)  #335 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #335 (line in Coconut source)
                        _coconut_match_set_name_resume = _coconut_match_temp_28[1]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_1 = True  #335 (line in Coconut source)
            if _coconut_match_check_1:  #335 (line in Coconut source)
                x = _coconut_match_set_name_x  #335 (line in Coconut source)
                resume = _coconut_match_set_name_resume  #335 (line in Coconut source)

                return _coconut_tail_call_of(Right)((x, resume(())))  #335 (line in Coconut source)

        if not _coconut_match_check_1:  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #336 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Awaited):  #336 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_29, Awaited, 'Awaited', 0, star=True)  #336 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #336 (line in Coconut source)
                        if not _coconut_match_kwargs:  #336 (line in Coconut source)
                            _coconut_match_check_1 = True  #336 (line in Coconut source)
            if _coconut_match_check_1:  #336 (line in Coconut source)

                raise TypeError("next: the producer awaits")  #337 (line in Coconut source)







        if _coconut_match_check_1 is False:  #332 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_either[B, R]', _coconut_match_args, _coconut_match_kwargs)  #332 (line in Coconut source)




@_coconut_tco  #344 (line in Coconut source)
def _caught(m: T.Any) -> T.Any:  #344 (line in Coconut source)
    from prelude.Control.Monad.Catch import try_  #345 (line in Coconut source)
    return _coconut_tail_call_of(try_)(m, BaseException)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #344 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def _masked(  #349 (line in Coconut source)
    name: str,  #350 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], T.Any]  #351 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #352 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Action(liftIO(newIORef(None))),  #353 (line in Coconut source)
        (lambda ref: _in_mask(name, ref, asProxy(body(_coconut_forward_compose(asProxy, _coconut_partial(_unmasked, ref)))))))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masked)  #349 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _in_mask(name: str, ref: IORef[T.Any], p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #358 (line in Coconut source)
    """p, leaving how to unmask something in ref."""  #359 (line in Coconut source)
    import prelude.Control.Monad.Catch as Catch  #360 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #361 (line in Coconut source)
        lambda m: getattr(Catch, name)(  #362 (line in Coconut source)
            lambda restore: (seqM)(liftIO(writeIORef(ref, restore)), m)),  #363 (line in Coconut source)
        _coconut_partial(proceed, ident, _coconut_partial(_in_mask, name, ref)),  #365 (line in Coconut source)
        p)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_mask)  #358 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _unmasked(ref: IORef[T.Any], p: T.Any) -> Proxy[T.Any, T.Any, T.Any]:  #370 (line in Coconut source)
    return _coconut_tail_call_of(through)(  #371 (line in Coconut source)
        lambda m: (bind)(liftIO(readIORef(ref)), (lambda restore: restore(m))),  #372 (line in Coconut source)
        _coconut_partial(proceed, ident, _coconut_partial(_unmasked, ref)),  #373 (line in Coconut source)
        p)  #374 (line in Coconut source)


# Making proxies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmasked)  #370 (line in Coconut source)


def request(x: T.Any) -> Proxy[T.Any, T.Never, T.Any]:  #381 (line in Coconut source)
    """
    request :: Monad m => a' -> Proxy a' a y' y m a
    -- sends x upstream and awaits the reply
    """  #385 (line in Coconut source)
    return _Request(x)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #381 (line in Coconut source)


_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #389 (line in Coconut source)

def respond(x: _coconut_typevar_B_8) -> Producer[_coconut_typevar_B_8, T.Any]:  #389 (line in Coconut source)
    """
    respond :: Monad m => b -> Proxy x' x b' b m b'
    -- sends x downstream and awaits the next request
    """  #393 (line in Coconut source)
    return _Respond(x)  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(respond)  #389 (line in Coconut source)


_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #397 (line in Coconut source)

def yield_(x: _coconut_typevar_B_9) -> Producer[_coconut_typevar_B_9, Unit]:  #397 (line in Coconut source)
    """
    yield :: Monad m => b -> Producer b m ()
    """  #400 (line in Coconut source)
    return _Respond(x)  #401 (line in Coconut source)


#: await :: Monad m => Consumer a m a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(yield_)  #397 (line in Coconut source)


await_: Consumer[T.Any, T.Any] = _Request(())  #405 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #405 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _each(it: T.Any) -> Producer[T.Any, Unit]:  #408 (line in Coconut source)
    # it is a tee object, which is never advanced itself, so that
    #  every run of the producer starts from its beginning
    _coconut_match_to_0 = _copy(it)  #411 (line in Coconut source)
    _coconut_match_check_2 = False  #411 (line in Coconut source)
    if TYPE_CHECKING:  #411 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #411 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #411 (line in Coconut source)
        x = _coconut.unmatched  #411 (line in Coconut source)
        rest = _coconut.unmatched  #411 (line in Coconut source)
    if (not TYPE_CHECKING and _coconut_type(_coconut_match_to_0) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_to_0, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_to_0, "ndim", 1) != 0)):  #411 (line in Coconut source)
        _coconut_match_temp_31 = _coconut.iter(_coconut_match_to_0)  #411 (line in Coconut source)
        _coconut_match_temp_32 = _coconut.tuple(_coconut.itertools.islice(_coconut_match_temp_31, 1))  #411 (line in Coconut source)
        if _coconut.len(_coconut_match_temp_32) >= 1:  #411 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_32[0]  #411 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_31  #411 (line in Coconut source)
            _coconut_match_check_2 = True  #411 (line in Coconut source)
    if _coconut_match_check_2:  #411 (line in Coconut source)
        x = _coconut_match_set_name_x  #411 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #411 (line in Coconut source)
    if _coconut_match_check_2:  #411 (line in Coconut source)
        return _coconut_tail_call_of((bind))(_Respond(x), (lambda _: _each(_tee(rest, 1)[0])))  #412 (line in Coconut source)
    return _Return(())  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #408 (line in Coconut source)


_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #416 (line in Coconut source)

@_coconut_tco  #420 (line in Coconut source)
def each(xs: _coconut.typing.Iterable[_coconut_typevar_B_10]) -> Producer[_coconut_typevar_B_10, Unit]:  #416 (line in Coconut source)
    """
    each :: (Monad m, Foldable f) => f a -> Producer' a m ()
    -- yields each element of any iterable, which can be infinite
    """  #420 (line in Coconut source)
    items = toList(xs)  #421 (line in Coconut source)
    # (an iterator has to be kept from its beginning, for the next run)
    shared = _tee(items, 1)[0] if iter(items) is items else items  #423 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_Return(()), (lambda _: _each(_tee(shared, 1)[0])))  #424 (line in Coconut source)


#: cat :: Monad m => Pipe a a m r
if not TYPE_CHECKING: _coconut_lazy_annotate_def(each)  #416 (line in Coconut source)


cat: Pipe[T.Any, T.Any, T.Never] = forever((bind)(await_, yield_))  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)


# Connecting proxies:


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_R_10 = _coconut.typing.TypeVar("_coconut_typevar_R_10", infer_variance=True)  #434 (line in Coconut source)
_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #434 (line in Coconut source)

@_coconut_tco  #443 (line in Coconut source)
def connect(  #434 (line in Coconut source)
    source: Proxy[_coconut_typevar_A_5, _coconut_typevar_B_11, _coconut_typevar_R_10],  #435 (line in Coconut source)
    sink: Proxy[_coconut_typevar_B_11, _coconut_typevar_C_2, _coconut_typevar_S_1]  #436 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_5, _coconut_typevar_C_2, _coconut.Union[_coconut_typevar_R_10, _coconut_typevar_S_1]]:  #437 (line in Coconut source)
    """
    (>->) :: Monad m => Proxy a' a () b m r -> Proxy () b c' c m r -> Proxy a' a c' c m r
    connect = (>->)
    -- everything that source yields is what sink awaits. Whichever finishes
    --  first decides the result, so here they can return different types
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(asProxy(sink).after)(source)  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #434 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_R_11 = _coconut.typing.TypeVar("_coconut_typevar_R_11", infer_variance=True)  #447 (line in Coconut source)
_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #447 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def connectFrom(  #447 (line in Coconut source)
    sink: Proxy[_coconut_typevar_B_12, _coconut_typevar_C_3, _coconut_typevar_R_11],  #448 (line in Coconut source)
    source: Proxy[_coconut_typevar_A_6, _coconut_typevar_B_12, _coconut_typevar_S_2]  #449 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_6, _coconut_typevar_C_3, _coconut.Union[_coconut_typevar_R_11, _coconut_typevar_S_2]]:  #450 (line in Coconut source)
    """
    (<-<) :: Monad m => Proxy () b c' c m r -> Proxy a' a () b m r -> Proxy a' a c' c m r
    connectFrom = (<-<)
    """  #454 (line in Coconut source)
    return _coconut_tail_call_of(connect)(source, sink)  #455 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connectFrom)  #447 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #458 (line in Coconut source)
_coconut_typevar_R_12 = _coconut.typing.TypeVar("_coconut_typevar_R_12", infer_variance=True)  #458 (line in Coconut source)

def for_(  #458 (line in Coconut source)
    p: Proxy[_coconut_typevar_A_7, _coconut_typevar_B_13, _coconut_typevar_R_12],  #459 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_13], Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, T.Any]]  #460 (line in Coconut source)
    ) -> Proxy[_coconut_typevar_A_7, _coconut_typevar_C_4, _coconut_typevar_R_12]:  #461 (line in Coconut source)
    """
    for :: Monad m => Proxy x' x b' b m a' -> (b -> Proxy x' x c' c m b') -> Proxy x' x c' c m a'
    for_ = (//>)
    -- replaces each yield_(x) in p with body(x)
    """  #466 (line in Coconut source)
    return _Under(p, _For(body))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #458 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #470 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #470 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #470 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #470 (line in Coconut source)

def yielding(  #470 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_8], Proxy[_coconut_typevar_D_0, _coconut_typevar_B_14, T.Any]],  #471 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_14], Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_8],  #472 (line in Coconut source)
    Proxy[_coconut_typevar_D_0, _coconut_typevar_C_5, T.Any]]:  #473 (line in Coconut source)
    """
    (~>) :: Monad m => (a -> Producer b m r) -> (b -> Producer c m ()) -> a -> Producer c m r
    yielding = (~>)
    -- for_ as the composition of functions that yield (yield_ is its identity)
    """  #478 (line in Coconut source)
    return lambda x: for_(func(x), body)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yielding)  #470 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #482 (line in Coconut source)
_coconut_typevar_R_13 = _coconut.typing.TypeVar("_coconut_typevar_R_13", infer_variance=True)  #482 (line in Coconut source)

def feed(source: Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_B_15], p: Proxy[_coconut_typevar_B_15, _coconut_typevar_C_6, _coconut_typevar_R_13]) -> Proxy[_coconut_typevar_A_9, _coconut_typevar_C_6, _coconut_typevar_R_13]:  #482 (line in Coconut source)
    """
    (>~) :: Monad m => Proxy a' a y' y m b -> Proxy () b y' y m c -> Proxy a' a y' y m c
    feed = (>~)
    -- replaces each await_ in p with source, whose result is the value
    """  #487 (line in Coconut source)
    return _Under(p, _Feed(const(source)))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed)  #482 (line in Coconut source)


def pull(  #491 (line in Coconut source)
    serve: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]],  #492 (line in Coconut source)
    client: T.Any  #493 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #494 (line in Coconut source)
    """
    (+>>) :: Monad m => (b' -> Proxy a' a b' b m r) -> Proxy b' b c' c m r -> Proxy a' a c' c m r
    pull = (+>>)
    -- runs client, sending its first request to serve, which responds and is
    --  given each later request as the result of its last respond
    """  #500 (line in Coconut source)
    return _Under(client, _Upstream(serve))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pull)  #491 (line in Coconut source)


def push(  #504 (line in Coconut source)
    server: T.Any,  #505 (line in Coconut source)
    receive: _coconut.typing.Callable[[T.Any], Proxy[T.Any, T.Any, T.Any]]  #506 (line in Coconut source)
    ) -> Proxy[T.Any, T.Any, T.Any]:  #507 (line in Coconut source)
    """
    (>>~) :: Monad m => Proxy a' a b' b m r -> (b -> Proxy b' b c' c m r) -> Proxy a' a c' c m r
    push = (>>~)
    -- like pull, but starting with server, whose first respond goes to receive
    """  #512 (line in Coconut source)
    return _Under(server, _Downstream(receive))  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(push)  #504 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_B_16 = _coconut.typing.TypeVar("_coconut_typevar_B_16", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #516 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #516 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def yieldingFrom(  #516 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut_typevar_B_16], Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]],  #517 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_10], Proxy[_coconut_typevar_D_1, _coconut_typevar_B_16, T.Any]]) -> _coconut.typing.Callable[[_coconut_typevar_A_10],  #518 (line in Coconut source)
    Proxy[_coconut_typevar_D_1, _coconut_typevar_C_7, T.Any]]:  #519 (line in Coconut source)
    """
    (<~) :: Monad m => (b -> Producer c m ()) -> (a -> Producer b m r) -> a -> Producer c m r
    yieldingFrom = (<~)
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(yielding)(func, body)  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(yieldingFrom)  #516 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #527 (line in Coconut source)
_coconut_typevar_B_17 = _coconut.typing.TypeVar("_coconut_typevar_B_17", infer_variance=True)  #527 (line in Coconut source)
_coconut_typevar_C_8 = _coconut.typing.TypeVar("_coconut_typevar_C_8", infer_variance=True)  #527 (line in Coconut source)
_coconut_typevar_R_14 = _coconut.typing.TypeVar("_coconut_typevar_R_14", infer_variance=True)  #527 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def feedFrom(p: Proxy[_coconut_typevar_B_17, _coconut_typevar_C_8, _coconut_typevar_R_14], source: Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_B_17]) -> Proxy[_coconut_typevar_A_11, _coconut_typevar_C_8, _coconut_typevar_R_14]:  #527 (line in Coconut source)
    """
    (~<) :: Monad m => Proxy () b y' y m c -> Proxy a' a y' y m b -> Proxy a' a y' y m c
    feedFrom = (~<)
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(feed)(source, p)  #532 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(feedFrom)  #527 (line in Coconut source)


_coconut_op_U3e_U2d_U3e = connect  #544 (line in Coconut source)
_coconut_op_U3c_U2d_U3c = connectFrom  #545 (line in Coconut source)
_coconut_op_U7e_U3e = yielding  #546 (line in Coconut source)
_coconut_op_U3e_U7e = feed  #547 (line in Coconut source)
_coconut_op_U3c_U7e = yieldingFrom  #548 (line in Coconut source)
_coconut_op_U7e_U3c = feedFrom  #549 (line in Coconut source)
_coconut_op_U2b_U3e_U3e = pull  #550 (line in Coconut source)
_coconut_op_U3e_U3e_U7e = push  #551 (line in Coconut source)


# ListT:


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #557 (line in Coconut source)
_coconut_typevar_B_18 = _coconut.typing.TypeVar("_coconut_typevar_B_18", infer_variance=True)  #583 (line in Coconut source)
_coconut_typevar_B_19 = _coconut.typing.TypeVar("_coconut_typevar_B_19", infer_variance=True)  #587 (line in Coconut source)
_coconut_typevar_B_20 = _coconut.typing.TypeVar("_coconut_typevar_B_20", infer_variance=True)  #590 (line in Coconut source)
_coconut_typevar_B_21 = _coconut.typing.TypeVar("_coconut_typevar_B_21", infer_variance=True)  #593 (line in Coconut source)
if TYPE_CHECKING:  #557 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.typing.Tuple['Producer[_coconut_typevar_A_12, T.Any]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_12]):  #557 (line in Coconut source)
        __match_args__ = ('enumerate',)  #557 (line in Coconut source)
        def __new__(cls, enumerate: 'Producer[_coconut_typevar_A_12, T.Any]'):  #557 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #557 (line in Coconut source)
        @_coconut.property  #557 (line in Coconut source)
        def enumerate(self) -> 'Producer[_coconut_typevar_A_12, T.Any]':  #557 (line in Coconut source)
            raise _coconut.NotImplementedError()  #557 (line in Coconut source)
else:  #557 (line in Coconut source)
    class _coconut_data_fields_ListT(_coconut.NamedTuple("ListT", [("enumerate", 'Producer[_coconut_typevar_A_12, T.Any]')]), _coconut.typing.Generic[_coconut_typevar_A_12]):  #557 (line in Coconut source)
        __slots__ = ()  #557 (line in Coconut source)
class ListT(_coconut_data_fields_ListT[_coconut_typevar_A_12], Monadic[_coconut_typevar_A_12], _coconut.typing.Generic[_coconut_typevar_A_12]):  #557 (line in Coconut source)
    """
    newtype ListT m a = Select {enumerate :: Producer a m ()}
    -- the list monad with effects: a stream of the results of a search,
    --  where bind runs the rest of the block for every element. Build one
    --  from a producer (ListT(each(xs))), and get back to a producer with
    --  its enumerate field
    """  #564 (line in Coconut source)
    __slots__ = ()  #557 (line in Coconut source)
    _coconut_is_data = True  #557 (line in Coconut source)
    __match_args__ = ('enumerate',)  #557 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #557 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #557 (line in Coconut source)
    def __eq__(self, other):  #557 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #557 (line in Coconut source)
    def __hash__(self):  #557 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #557 (line in Coconut source)
    if not TYPE_CHECKING:  #557 (line in Coconut source)
        enumerate: Producer[_coconut_typevar_A_12, T.Any]  #557 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #557 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #557 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #557 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #557 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #557 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (enumerate,) = _coconut.data_field_getters(1)  #557 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #557 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #557 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #557 (line in Coconut source)
        __iter_getitem__ = None  #557 (line in Coconut source)

    @staticmethod  #565 (line in Coconut source)
    def __pure__(x: T.Any) -> ListT[T.Any]:  #566 (line in Coconut source)
        return ListT(yield_(x))  #566 (line in Coconut source)


    @staticmethod  #568 (line in Coconut source)
    def __lift__(m: T.Any) -> ListT[T.Any]:  #569 (line in Coconut source)
        return ListT((bind)(_Action(m), yield_))  #569 (line in Coconut source)


    @staticmethod  #571 (line in Coconut source)
    @_coconut_tco  #572 (line in Coconut source)
    def __liftIO__(io: T.Any) -> ListT[T.Any]:  #572 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__lift__)(liftIO(io))  #572 (line in Coconut source)


    @staticmethod  #574 (line in Coconut source)
    def __empty__() -> ListT[T.Any]:  #575 (line in Coconut source)
        return ListT(_Return(()))  #575 (line in Coconut source)


    @staticmethod  #577 (line in Coconut source)
    @_coconut_tco  #578 (line in Coconut source)
    def __mempty__() -> ListT[T.Any]:  #578 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #578 (line in Coconut source)


    @staticmethod  #580 (line in Coconut source)
    @_coconut_tco  #581 (line in Coconut source)
    def __fail__(msg: str) -> ListT[T.Any]:  #581 (line in Coconut source)
        return _coconut_tail_call_of(ListT.__empty__)()  #581 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], _coconut_typevar_B_18]) -> ListT[_coconut_typevar_B_18]:  #583 (line in Coconut source)
        return ListT(  #583 (line in Coconut source)
            for_(self.enumerate, _coconut_base_compose(func, (yield_, 0, False))))  #584 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_12], ListT[_coconut_typevar_B_19]]) -> ListT[_coconut_typevar_B_19]:  #587 (line in Coconut source)
        return ListT(for_(self.enumerate, lambda x: ((asTypeOf)(func(x), _emptyListT)).enumerate))  #588 (line in Coconut source)


    def __alt__(self, other: ListT[_coconut_typevar_B_20]) -> ListT[_coconut.Union[_coconut_typevar_A_12, _coconut_typevar_B_20]]:  #590 (line in Coconut source)
        return ListT((bind)(self.enumerate, (lambda _: ((asTypeOf)(other, _emptyListT)).enumerate)))  #591 (line in Coconut source)


    @_coconut_tco  #593 (line in Coconut source)
    def __mappend__(self, other: ListT[_coconut_typevar_B_21]) -> ListT[_coconut.Union[_coconut_typevar_A_12, _coconut_typevar_B_21]]:  #593 (line in Coconut source)
        return _coconut_tail_call_of(self.__alt__)(other)  #593 (line in Coconut source)


    def __hoist__(self, nat: _coconut.typing.Callable[[T.Any], T.Any]) -> ListT[_coconut_typevar_A_12]:  #595 (line in Coconut source)
        return ListT(  #595 (line in Coconut source)
            hoist(nat, self.enumerate))  #596 (line in Coconut source)


    def __repr__(self) -> str:  #599 (line in Coconut source)
        return "<ListT>"  #599 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('enumerate',))  #599 (line in Coconut source)

_emptyListT: ListT[T.Any] = ListT.__empty__()  #602 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #602 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def discard(_: T.Any) -> T.Any:  #605 (line in Coconut source)
    """
    discard :: Monad m => a -> m ()
    """  #608 (line in Coconut source)
    return _coconut_tail_call_of(pure)(())  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #605 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def toListT(xs: T.Any) -> ListT[T.Any]:  #612 (line in Coconut source)
    """
    toListT :: (Monad m, Enumerable t) => t m a -> ListT m a
    -- a ListT, or a MaybeT as a ListT of at most one element
    """  #616 (line in Coconut source)
    _coconut_case_match_to_4 = xs  #617 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #618 (line in Coconut source)
    if TYPE_CHECKING:  #618 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #618 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_4, ListT):  #618 (line in Coconut source)
        _coconut_match_temp_33 = _coconut_match_data_fields(_coconut_case_match_to_4, ListT, 'ListT', 1)  #618 (line in Coconut source)
        if _coconut_match_temp_33 is not None:  #618 (line in Coconut source)
            _coconut_case_match_check_4 = True  #618 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #618 (line in Coconut source)
        if TYPE_CHECKING:  #618 (line in Coconut source)
            assert _coconut.isinstance(xs, ListT)  #618 (line in Coconut source)
        return xs  #618 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #619 (line in Coconut source)
        if TYPE_CHECKING:  #619 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #620 (line in Coconut source)
            assert not _coconut.isinstance(xs, ListT)  #620 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, MaybeT if TYPE_CHECKING or _coconut_type(MaybeT) is _coconut_type else _coconut_checkable(MaybeT)):  #619 (line in Coconut source)
            _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_4, MaybeT, 'MaybeT', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
            if _coconut_match_temp_34 is not None:  #619 (line in Coconut source)
                _coconut_case_match_check_4 = True  #619 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #619 (line in Coconut source)
            if TYPE_CHECKING:  #619 (line in Coconut source)
                assert _coconut.isinstance(xs, MaybeT)  #620 (line in Coconut source)
            return ListT(  #619 (line in Coconut source)
                (bind)(  #621 (line in Coconut source)
                _Action(runMaybeT(xs)),  #620 (line in Coconut source)
                (lambda m: yield_(m.x) if (isinstance)(m, Just) else _Return(()))))  #621 (line in Coconut source)
    if TYPE_CHECKING:  #623 (line in Coconut source)
        assert not _coconut.isinstance(xs, _coconut.unhandled_data_type(MaybeT, 1)[0] or MaybeT)  #623 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(xs, _emptyListT)  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toListT)  #612 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #626 (line in Coconut source)

@_coconut_tco  #629 (line in Coconut source)
def every(xs: ListT[_coconut_typevar_A_13]) -> Producer[_coconut_typevar_A_13, Unit]:  #626 (line in Coconut source)
    """
    every :: (Monad m, Enumerable t) => t m a -> Producer' a m ()
    """  #629 (line in Coconut source)
    return _coconut_tail_call_of((bind))(for_(toListT(xs).enumerate, yield_), (lambda _: _Return(())))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(every)  #626 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def runListT(xs: ListT[T.Any]) -> T.Any:  #633 (line in Coconut source)
    """
    runListT :: Monad m => ListT m a -> m ()
    -- runs all of the effects, ignoring the results
    """  #637 (line in Coconut source)
    return _coconut_tail_call_of(runEffect)(for_(every(xs), lambda _: _Return(())))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runListT)  #633 (line in Coconut source)


__all__ = [  #641 (line in Coconut source)
    "Proxy",  #642 (line in Coconut source)
    "Effect",  #643 (line in Coconut source)
    "Producer",  #644 (line in Coconut source)
    "Consumer",  #645 (line in Coconut source)
    "Pipe",  #646 (line in Coconut source)
    "asProxy",  #647 (line in Coconut source)
    "runEffect",  #648 (line in Coconut source)
    "Stepped",  #649 (line in Coconut source)
    "Finished",  #650 (line in Coconut source)
    "Awaited",  #651 (line in Coconut source)
    "Yielded",  #652 (line in Coconut source)
    "step",  #653 (line in Coconut source)
    "next",  #654 (line in Coconut source)
    "request",  #655 (line in Coconut source)
    "respond",  #656 (line in Coconut source)
    "yield_",  #657 (line in Coconut source)
    "await_",  #658 (line in Coconut source)
    "each",  #659 (line in Coconut source)
    "cat",  #660 (line in Coconut source)
    "connect",  #661 (line in Coconut source)
    "connectFrom",  #662 (line in Coconut source)
    "for_",  #663 (line in Coconut source)
    "yielding",  #664 (line in Coconut source)
    "feed",  #665 (line in Coconut source)
    "pull",  #666 (line in Coconut source)
    "push", "_coconut_op_U3e_U2d_U3e", "_coconut_op_U3c_U2d_U3c", "_coconut_op_U7e_U3e", "_coconut_op_U3e_U7e", "_coconut_op_U2b_U3e_U3e", "_coconut_op_U3e_U3e_U7e",  #667 (line in Coconut source)
    "ListT",  #674 (line in Coconut source)
    "every",  #675 (line in Coconut source)
    "runListT",  #676 (line in Coconut source)
    "lift",  #677 (line in Coconut source)
    "liftIO",  #678 (line in Coconut source)
    "discard",  #679 (line in Coconut source)
    "toListT",  #680 (line in Coconut source)
    "yieldingFrom",  #681 (line in Coconut source)
    "feedFrom",  #682 (line in Coconut source)
    "through",  #683 (line in Coconut source)
    "proceed",  #684 (line in Coconut source)
    "hoist", "_coconut_op_U3c_U7e", "_coconut_op_U7e_U3c"]  #685 (line in Coconut source)
