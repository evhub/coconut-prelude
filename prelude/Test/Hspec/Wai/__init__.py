#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47bb8c3d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Test/Hspec/Wai/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.Hspec.Wai (the hspec-wai package): testing web applications (those of
Network.Wai, so Web.Scotty's as well) with Hspec, without a server.

    spec = with_(scottyApp(routes()),
        describe("GET /hello/:name",
            it("says hello", get("/hello/Ann") `shouldRespondWith` "Hello, Ann!"),
        ),
        describe("POST /users",
            it("needs a name", postHtmlForm("/users", []) `shouldRespondWith` 400),
            it("makes one", post("/users", b'{"name": "Ann"}') `shouldRespondWith` ResponseMatcher(
                201, [("Content-Type", "application/json; charset=utf-8")], jsonBody({"id": 1})
            )),
        ),
    )

A matcher can be a status, a body (with a status of 200), or a ResponseMatcher
of all three. An example that has several of these is an @do async def block
whose type is WaiSession[Unit].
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)
import urllib.parse as _parse  #23 (line in Coconut source)

from prelude.base.classes import Monadic  #25 (line in Coconut source)
from prelude.base.classes import asActionOf  #25 (line in Coconut source)
from prelude.base.classes import bind  #25 (line in Coconut source)
from prelude.base.classes import fmap  #25 (line in Coconut source)
from prelude.base.io import IO  #26 (line in Coconut source)
from prelude.base.types import Just  #27 (line in Coconut source)
from prelude.base.types import Maybe  #27 (line in Coconut source)
from prelude.base.types import Nothing  #27 (line in Coconut source)
from prelude.base.types import Right  #27 (line in Coconut source)
from prelude.base.types import Unit  #27 (line in Coconut source)
from prelude.base.types import nothing  #27 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #28 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #29 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #30 (line in Coconut source)
from prelude.Network.Wai import Application  #31 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #31 (line in Coconut source)
import prelude.Network.Wai.Test as _WT  #32 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #33 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #33 (line in Coconut source)
from prelude.Test.Hspec.Core.Hooks import before  #34 (line in Coconut source)
from prelude.Test.Hspec.Core.Spec import Spec  #35 (line in Coconut source)
import prelude.Test.Hspec.Core.Spec as _Spec  #36 (line in Coconut source)
from prelude.Test.Hspec.Expectations import expectationFailure  #37 (line in Coconut source)
from prelude.Test.Hspec.Expectations.Contrib import annotate as _annotate  #38 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #39 (line in Coconut source)


_coconut_typevar_St_0 = _coconut.typing.TypeVar("_coconut_typevar_St_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #57 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_WaiSession(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_St_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('unWaiSession',)  #42 (line in Coconut source)
        def __new__(cls, unWaiSession: '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def unWaiSession(self) -> '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_WaiSession(_coconut.NamedTuple("WaiSession", [("unWaiSession", '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_St_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class WaiSession(_coconut_data_fields_WaiSession[_coconut_typevar_St_0, _coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_St_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
    """
    newtype WaiSession st a = WaiSession {unWaiSession :: ReaderT st Session a}
    -- an example's requests and expectations, along with a state of the
    --  test's own (see withState)
    """  #47 (line in Coconut source)

    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('unWaiSession',)  #42 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        unWaiSession: _coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unWaiSession,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #42 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #42 (line in Coconut source)
        __iter_getitem__ = None  #42 (line in Coconut source)

    @staticmethod  #49 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> WaiSession[T.Any, _coconut_typevar_B_0]:  #50 (line in Coconut source)
        return WaiSession(  #50 (line in Coconut source)
            lambda _state, _env: IO.__pure__(x))  #51 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_1]:  #54 (line in Coconut source)
        return WaiSession(lambda state, env: fmap(func, self.unWaiSession(state, env)))  #55 (line in Coconut source)


    def __bind__(  #57 (line in Coconut source)
        self,  #61 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #62 (line in Coconut source)
        WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_2]]) -> WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_2]:  #60 (line in Coconut source)
        return WaiSession(lambda state, env:  #60 (line in Coconut source)
            ((bind)(  #62 (line in Coconut source)
            self.unWaiSession(state, env),  #61 (line in Coconut source)
            (lambda x: asWaiSession(func(x)).unWaiSession(state, env)))))  #62 (line in Coconut source)


    @staticmethod  #65 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WaiSession:  #66 (line in Coconut source)
        return WaiSession(lambda _state, _env: io)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __evaluateExample__(self, arg: T.Any) -> IO[_coconut_typevar_A_0]:  #68 (line in Coconut source)
        """What Hspec does with one, given what with_ or withState did."""  #69 (line in Coconut source)
        state, app = arg  #70 (line in Coconut source)
        return _coconut_tail_call_of(runWithState)(self, (state, app))  #71 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unWaiSession',))  #71 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def asWaiSession(m: T.Any) -> WaiSession:  #74 (line in Coconut source)
    return _coconut_tail_call_of(asActionOf)(m, _null)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWaiSession)  #74 (line in Coconut source)


_null: WaiSession = WaiSession.__pure__(None)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)

#: type WaiExpectation st = WaiSession st ()
_coconut_typevar_St_1 = _coconut.typing.TypeVar("_coconut_typevar_St_1", infer_variance=True)  #80 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    WaiExpectation = _coconut.TypeAliasType("WaiExpectation", 'WaiSession[_coconut_typevar_St_1, Unit]', type_params=(_coconut_typevar_St_1,))  # type: _coconut.typing.TypeAlias  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    WaiExpectation = _coconut_type_alias('WaiExpectation', 'WaiSession[_coconut_typevar_St_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_St_1,))  #80 (line in Coconut source)



_coconut_typevar_St_2 = _coconut.typing.TypeVar("_coconut_typevar_St_2", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def runWithState(session: WaiSession[_coconut_typevar_St_2, _coconut_typevar_A_1], arg: (_coconut.typing.Tuple[_coconut_typevar_St_2, Application])) -> IO[_coconut_typevar_A_1]:  #83 (line in Coconut source)
    """
    runWithState :: WaiSession st a -> (st, Application) -> IO a
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(_WT.runSession)(_WT.ReaderT(lambda env: session.unWaiSession(arg[0], env)), arg[1])  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithState)  #83 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #90 (line in Coconut source)

@_coconut_tco  #93 (line in Coconut source)
def runWaiSession(session: WaiSession[Unit, _coconut_typevar_A_2], app: Application) -> IO[_coconut_typevar_A_2]:  #90 (line in Coconut source)
    """
    runWaiSession :: WaiSession () a -> Application -> IO a
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(runWithState)(session, ((), app))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWaiSession)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def with_(make_app: IO[Application], *specs: Spec) -> Spec:  #97 (line in Coconut source)
    """
    with :: IO Application -> SpecWith ((), Application) -> Spec
    -- each example has an application of its own
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(before)(fmap(lambda app: ((), app), make_app), *specs)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #97 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def withState(make: IO[(_coconut.typing.Tuple[T.Any, Application])], *specs: Spec) -> Spec:  #105 (line in Coconut source)
    """
    withState :: IO (st, Application) -> SpecWith (st, Application) -> Spec
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(before)(make, *specs)  #109 (line in Coconut source)


#: getState :: WaiSession st st
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withState)  #105 (line in Coconut source)


getState: WaiSession[T.Any, T.Any] = WaiSession(lambda state, _env: IO.__pure__(state))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)

#: getApp :: WaiSession st Application
getApp: WaiSession[T.Any, Application] = WaiSession(  #116 (line in Coconut source)
    lambda _state, env: IO.__pure__(env.app))  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

#: pending :: WaiSession st ()
pending: WaiSession[T.Any, T.Any] = WaiSession(lambda _state, _env: _Spec.pending)  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


_coconut_typevar_St_3 = _coconut.typing.TypeVar("_coconut_typevar_St_3", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #124 (line in Coconut source)

def annotate(message: str, session: WaiSession[_coconut_typevar_St_3, _coconut_typevar_A_3]) -> WaiSession[_coconut_typevar_St_3, _coconut_typevar_A_3]:  #124 (line in Coconut source)
    """
    annotate :: String -> WaiSession st a -> WaiSession st a
    -- puts the message in any failure
    """  #128 (line in Coconut source)
    return WaiSession(lambda state, env: _annotate(message, session.unWaiSession(state, env)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #124 (line in Coconut source)


def pendingWith(reason: str) -> WaiSession[T.Any, T.Any]:  #132 (line in Coconut source)
    """
    pendingWith :: String -> WaiSession st ()
    """  #135 (line in Coconut source)
    return WaiSession(lambda _state, _env: _Spec.pendingWith(reason))  #136 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingWith)  #132 (line in Coconut source)


def request(  #142 (line in Coconut source)
    method: _coconut.typing.Union[bytes, str],  #143 (line in Coconut source)
    path: _coconut.typing.Union[bytes, str],  #144 (line in Coconut source)
    headers: _coconut.typing.Sequence[T.Any],  #145 (line in Coconut source)
    body: _coconut.typing.Union[bytes, str]  #146 (line in Coconut source)
    ) -> WaiSession[T.Any, SResponse]:  #147 (line in Coconut source)
    """
    request :: Method -> ByteString -> [Header] -> ByteString -> WaiSession st SResponse
    """  #150 (line in Coconut source)
    bare = defaultRequest._replace(  #151 (line in Coconut source)
        requestMethod=_to_bytes(method),  #152 (line in Coconut source)
        requestHeaders=(list)((map)(_to_header, headers)))  #153 (line in Coconut source)
    sent = _WT.srequest(SRequest(_WT.setPath(bare, path), _to_bytes(body)))  #155 (line in Coconut source)
    return WaiSession(lambda _state, env: _WT.runReaderT(sent, env))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #142 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def get(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #159 (line in Coconut source)
    """
    get :: ByteString -> WaiSession st SResponse
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(request)("GET", path, [], b"")  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def post(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #166 (line in Coconut source)
    """
    post :: ByteString -> ByteString -> WaiSession st SResponse
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(request)("POST", path, [], body)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def put(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #173 (line in Coconut source)
    """
    put :: ByteString -> ByteString -> WaiSession st SResponse
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(request)("PUT", path, [], body)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def patch(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #180 (line in Coconut source)
    """
    patch :: ByteString -> ByteString -> WaiSession st SResponse
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(request)("PATCH", path, [], body)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patch)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def options(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #187 (line in Coconut source)
    """
    options :: ByteString -> WaiSession st SResponse
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(request)("OPTIONS", path, [], b"")  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def delete(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #194 (line in Coconut source)
    """
    delete :: ByteString -> WaiSession st SResponse
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(request)("DELETE", path, [], b"")  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def postHtmlForm(  #201 (line in Coconut source)
    path: _coconut.typing.Union[bytes, str],  #202 (line in Coconut source)
    fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]  #203 (line in Coconut source)
    ) -> WaiSession[T.Any, SResponse]:  #204 (line in Coconut source)
    """
    postHtmlForm :: ByteString -> [(String, String)] -> WaiSession st SResponse
    -- as a browser sends a form
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(request)("POST", path, [(hContentType, b"application/x-www-form-urlencoded"),], _parse.urlencode([  #209 (line in Coconut source)
        (name.replace("\n", "\r\n"), value.replace("\n", "\r\n"))  #210 (line in Coconut source)
        for name, value in fields]))  #211 (line in Coconut source)


# Matchers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postHtmlForm)  #201 (line in Coconut source)


class MatchHeader(_coconut.NamedTuple("MatchHeader", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]')])):  #218 (line in Coconut source)
    """
    data MatchHeader = MatchHeader ([Header] -> Body -> Maybe String)
    -- given the headers and body, what's wrong with them, if anything
    """  #222 (line in Coconut source)


    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('check',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        check: _coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #218 (line in Coconut source)

class MatchBody(_coconut.NamedTuple("MatchBody", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]')])):  #225 (line in Coconut source)
    """
    data MatchBody = MatchBody ([Header] -> Body -> Maybe String)
    """  #228 (line in Coconut source)


    __slots__ = ()  #225 (line in Coconut source)
    _coconut_is_data = True  #225 (line in Coconut source)
    __match_args__ = ('check',)  #225 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #225 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #225 (line in Coconut source)
    def __eq__(self, other):  #225 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #225 (line in Coconut source)
    def __hash__(self):  #225 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #225 (line in Coconut source)
    if not TYPE_CHECKING:  #225 (line in Coconut source)
        check: _coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]  #225 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #225 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #225 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #225 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #225 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #225 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #225 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #225 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #225 (line in Coconut source)

def bodyEquals(body: bytes) -> MatchBody:  #231 (line in Coconut source)
    """
    bodyEquals :: Body -> MatchBody
    """  #234 (line in Coconut source)
    return MatchBody(  #235 (line in Coconut source)
        lambda _headers, actual: _unless(  #236 (line in Coconut source)
            actual == body, _mismatch("body", *_both(actual, body))))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyEquals)  #231 (line in Coconut source)


def jsonBody(x: T.Any) -> MatchBody:  #242 (line in Coconut source)
    """
    json :: Value -> MatchBody
    -- (what hspec-wai-json's quasiquoter makes) JSON that's equal to x's,
    --  however it's written
    """  #247 (line in Coconut source)
    return MatchBody(lambda _headers, actual: _check_json(_Aeson.toJSON(x), actual))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonBody)  #242 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def _check_json(expected: _Aeson.Value, actual: bytes) -> Maybe[str]:  #251 (line in Coconut source)
    return _coconut_tail_call_of(_unless)(  #252 (line in Coconut source)
        eitherDecode(_Aeson.Value, actual) == Right(expected),  #253 (line in Coconut source)
        _mismatch("body", *_both(actual, _Aeson.encode(expected))))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_json)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _unless(ok: bool, problem: str) -> Maybe[str]:  #258 (line in Coconut source)
    if ok:  #258 (line in Coconut source)
        return nothing  #258 (line in Coconut source)
    return _coconut_tail_call_of(Just)(problem)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless)  #258 (line in Coconut source)


_match_any: MatchBody = MatchBody(lambda _headers, _body: nothing)  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)


class ResponseMatcher(_coconut.NamedTuple("ResponseMatcher", [("matchStatus", 'int'), ("matchHeaders", '_coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]'), ("matchBody", '_coconut.typing.Union[MatchBody, bytes, str]')])):  #264 (line in Coconut source)
    """
    data ResponseMatcher = ResponseMatcher {matchStatus :: Int, matchHeaders :: [MatchHeader], matchBody :: MatchBody}
    -- a header's name and value can stand for a MatchHeader, and if there's no
    --  matchBody, any will do
    """  #273 (line in Coconut source)


    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('matchStatus', 'matchHeaders', 'matchBody')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        matchStatus: int  #264 (line in Coconut source)
        matchHeaders: _coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]  #264 (line in Coconut source)
        matchBody: _coconut.typing.Union[MatchBody, bytes, str]  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchStatus, matchHeaders, matchBody,) = _coconut.data_field_getters(3)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    def __new__(cls,  #264 (line in Coconut source)
        matchStatus: int=200,  #265 (line in Coconut source)
        matchHeaders: _coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]=[],  #266 (line in Coconut source)
        matchBody: _coconut.typing.Union[MatchBody, bytes, str]=_match_any):  #267 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchStatus, matchHeaders, matchBody))  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #264 (line in Coconut source)
        _field_defaults = {"matchStatus": __new__.__defaults__[0], "matchHeaders": __new__.__defaults__[1], "matchBody": __new__.__defaults__[2]}  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchStatus', 'matchHeaders', 'matchBody'))  #264 (line in Coconut source)

if TYPE_CHECKING:  #276 (line in Coconut source)
    def _as_matcher(matcher: _coconut.typing.Union[ResponseMatcher, int, str, bytes]) -> ResponseMatcher:  #276 (line in Coconut source)

        if _coconut.isinstance(matcher, ResponseMatcher):  #278 (line in Coconut source)
            _coconut_case_matcher_0 = matcher  #278 (line in Coconut source)
            return _coconut_case_matcher_0  #278 (line in Coconut source)
        if _coconut.isinstance(matcher, int):  #279 (line in Coconut source)
            code = matcher  #279 (line in Coconut source)
            return ResponseMatcher(code)  #279 (line in Coconut source)
        body = matcher  #280 (line in Coconut source)
        return ResponseMatcher(200, [], body)  #280 (line in Coconut source)


else:  #276 (line in Coconut source)
    @_coconut_match_params('0 matcher', {"matcher": '_coconut.typing.Union[ResponseMatcher, int, str, bytes]', "return": 'ResponseMatcher'})  #276 (line in Coconut source)
    def _as_matcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #276 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #276 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #276 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #276 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #276 (line in Coconut source)
        if not _coconut_match_check_0:  #278 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #278 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("matcher" in _coconut_match_kwargs)):  #278 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("matcher")  #278 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, ResponseMatcher):  #278 (line in Coconut source)
                    _coconut_match_set_name_matcher = _coconut_match_temp_0  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                matcher = _coconut_match_set_name_matcher  #278 (line in Coconut source)

                return matcher  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #279 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, int):  #279 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_1  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                code = _coconut_match_set_name_code  #279 (line in Coconut source)

                return ResponseMatcher(code)  #279 (line in Coconut source)

        if not _coconut_match_check_0:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #280 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_2  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_match_check_0:  #280 (line in Coconut source)
                body = _coconut_match_set_name_body  #280 (line in Coconut source)

                return ResponseMatcher(200, [], body)  #280 (line in Coconut source)



        if _coconut_match_check_0 is False:  #276 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_matcher', _coconut_match_args, _coconut_match_kwargs)  #276 (line in Coconut source)




def _mismatch(what: str, actual: T.Any, expected: T.Any) -> str:  #283 (line in Coconut source)
    return (f"{what} mismatch:\n  expected: {expected}\n  but got:  {actual}\n")  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #283 (line in Coconut source)


def _both(actual: bytes, expected: bytes) -> (_coconut.typing.Tuple[str, str]):  #288 (line in Coconut source)
    return ((repr(actual) if (__coconut_none_coalesce_0__ := _readable(actual)) is None else __coconut_none_coalesce_0__), (repr(expected) if (__coconut_none_coalesce_1__ := _readable(expected)) is None else __coconut_none_coalesce_1__)) if (  #289 (line in Coconut source)
        _readable(actual) is not None and _readable(expected) is not None  #290 (line in Coconut source)
        ) else (repr(actual), repr(expected))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #288 (line in Coconut source)


def _readable(s: bytes) -> _coconut.typing.Optional[str]:  #294 (line in Coconut source)
    """As it would be printed, if that would show what's in it."""  #295 (line in Coconut source)
    decoded = safe_call(s.decode).result  #296 (line in Coconut source)
    return (  #297 (line in Coconut source)
        decoded  #298 (line in Coconut source)
        if decoded and decoded.isprintable() and not decoded[-1].isspace()  #299 (line in Coconut source)
        else None)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_readable)  #294 (line in Coconut source)


def formatHeader(header: Header) -> str:  #304 (line in Coconut source)
    """
    formatHeader :: Header -> String
    """  #307 (line in Coconut source)
    _coconut_where_whole_0 = header[0].original + b": " + header[1]  #309 (line in Coconut source)


    return f"  {(repr(header) if (__coconut_none_coalesce_2__ := _readable(_coconut_where_whole_0)) is None else __coconut_none_coalesce_2__)}"  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatHeader)  #304 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    def _as_match_header(wanted: _coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]) -> MatchHeader:  #312 (line in Coconut source)
        """
    (<:>) :: HeaderName -> ByteString -> MatchHeader
    -- a header that there has to be is a pair here
    """  #312 (line in Coconut source)

        if _coconut.isinstance(wanted, MatchHeader):  #318 (line in Coconut source)
            _coconut_case_wanted_0 = wanted  #318 (line in Coconut source)
            return _coconut_case_wanted_0  #318 (line in Coconut source)
        _coconut_where_header_0 = _to_header(wanted)  #324 (line in Coconut source)


        return MatchHeader(  #319 (line in Coconut source)
            lambda headers, _body: _unless(  #320 (line in Coconut source)
                _coconut_where_header_0 in headers, f"missing header:\n{formatHeader(_coconut_where_header_0)}\n"))  #321 (line in Coconut source)

else:  #312 (line in Coconut source)
    @_coconut_match_params('0 wanted', {"wanted": '_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]', "return": 'MatchHeader'})  #312 (line in Coconut source)
    def _as_match_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)
        """
    (<:>) :: HeaderName -> ByteString -> MatchHeader
    -- a header that there has to be is a pair here
    """  #312 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #312 (line in Coconut source)
        if not _coconut_match_check_1:  #318 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #318 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)):  #318 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #318 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_3, MatchHeader):  #318 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_3  #318 (line in Coconut source)
                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                        _coconut_match_check_1 = True  #318 (line in Coconut source)
            if _coconut_match_check_1:  #318 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #318 (line in Coconut source)

                return wanted  #318 (line in Coconut source)

        if not _coconut_match_check_1:  #319 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #319 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #319 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_4  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_1 = True  #319 (line in Coconut source)
            if _coconut_match_check_1:  #319 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #319 (line in Coconut source)

                _coconut_where_header_0 = _to_header(wanted)  #324 (line in Coconut source)


                return MatchHeader(  #319 (line in Coconut source)
                    lambda headers, _body: _unless(  #320 (line in Coconut source)
                        _coconut_where_header_0 in headers, f"missing header:\n{formatHeader(_coconut_where_header_0)}\n"))  #321 (line in Coconut source)


        if _coconut_match_check_1 is False:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_match_header', _coconut_match_args, _coconut_match_kwargs)  #312 (line in Coconut source)




@_coconut_tco  #327 (line in Coconut source)
def match_(res: SResponse, wanted: _coconut.typing.Union[ResponseMatcher, int, str, bytes]) -> Maybe[str]:  #327 (line in Coconut source)
    """
    match :: SResponse -> ResponseMatcher -> Maybe String
    -- what's wrong with a response
    """  #331 (line in Coconut source)
    code, headers, body = _as_matcher(wanted)  #332 (line in Coconut source)
    actual = res.simpleStatus.statusCode  #333 (line in Coconut source)
    missing = list(  #334 (line in Coconut source)
        catMaybes([  #335 (line in Coconut source)
                header.check(res.simpleHeaders, res.simpleBody)  #337 (line in Coconut source)
                for header in map(_as_match_header, headers)]))  #338 (line in Coconut source)
    body_matcher = body if (_coconut.isinstance)(body, MatchBody) else bodyEquals(_to_bytes(body))  #342 (line in Coconut source)
    problems = "".join([  #343 (line in Coconut source)
        _mismatch("status", actual, code) if actual != code else "",  #344 (line in Coconut source)
        "".join([  #345 (line in Coconut source)
                *missing,  #347 (line in Coconut source)
                "the actual headers were:\n",  #348 (line in Coconut source)
                *(formatHeader(header) + "\n" for header in res.simpleHeaders)]  #349 (line in Coconut source)
        ) if missing else "",  #351 (line in Coconut source)
        fromMaybe("", body_matcher.check(res.simpleHeaders, res.simpleBody))])  #352 (line in Coconut source)
    return _coconut_tail_call_of(_unless)(not problems, problems)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #327 (line in Coconut source)


@_coconut_tco  #357 (line in Coconut source)
def shouldRespondWith(  #357 (line in Coconut source)
    action: WaiSession[T.Any, SResponse],  #358 (line in Coconut source)
    matcher: _coconut.typing.Union[ResponseMatcher, int, str, bytes]  #359 (line in Coconut source)
    ) -> WaiSession[T.Any, Unit]:  #360 (line in Coconut source)
    """
    shouldRespondWith :: HasCallStack => WaiSession st SResponse -> ResponseMatcher -> WaiExpectation st
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action, (lambda res: _expect(match_(res, matcher))))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldRespondWith)  #357 (line in Coconut source)


if TYPE_CHECKING:  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    def _expect(problem: Maybe[str]) -> WaiSession[T.Any, Unit]:  #367 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #367 (line in Coconut source)
            if _coconut.isinstance(problem, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(problem, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #367 (line in Coconut source)
                pass  #367 (line in Coconut source)
            else:  #367 (line in Coconut source)
                _coconut.match_must_be_total(problem)  #367 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #369 (line in Coconut source)
        if _coconut.is_instance(problem, _coconut_case_instance_0):  #369 (line in Coconut source)
            return WaiSession.__pure__(())  #369 (line in Coconut source)
        if _coconut.isinstance(problem, Just):  #370 (line in Coconut source)
            _coconut_case_problem_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(problem))[0]  #370 (line in Coconut source)
            return WaiSession(lambda _state, _env: expectationFailure(_coconut_case_problem_0))  #370 (line in Coconut source)


        raise _coconut.NotImplementedError  #367 (line in Coconut source)
else:  #367 (line in Coconut source)
    @_coconut_tco  #367 (line in Coconut source)
    @_coconut_match_params('1 problem', {"problem": 'Maybe[str]', "return": 'WaiSession[T.Any, Unit]'})  #367 (line in Coconut source)
    def _expect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #367 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #367 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #367 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #367 (line in Coconut source)
        if not _coconut_match_check_2:  #369 (line in Coconut source)
            if _coconut_match_args_len == 1:  #369 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #369 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #369 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #369 (line in Coconut source)
                        if not _coconut_match_kwargs:  #369 (line in Coconut source)
                            _coconut_match_check_2 = True  #369 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #369 (line in Coconut source)
                        _coconut_match_check_2 = None  #369 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Nothing, 'Nothing', 0, ())  #369 (line in Coconut source)
            if _coconut_match_check_2:  #369 (line in Coconut source)

                return _coconut_tail_call_of(WaiSession.__pure__)(())  #369 (line in Coconut source)

        if not _coconut_match_check_2:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #370 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #370 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #370 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #370 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #370 (line in Coconut source)
                        if not _coconut_match_kwargs:  #370 (line in Coconut source)
                            _coconut_match_check_2 = True  #370 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #370 (line in Coconut source)
                        _coconut_match_check_2 = None  #370 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Just, 'Just', 1, ())  #370 (line in Coconut source)
            if _coconut_match_check_2:  #370 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #370 (line in Coconut source)

                return WaiSession(lambda _state, _env: expectationFailure(problem))  #370 (line in Coconut source)



        if not _coconut_match_check_2:  #367 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expect', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #367 (line in Coconut source)




__all__ = [  #373 (line in Coconut source)
    "WaiSession",  #374 (line in Coconut source)
    "asWaiSession",  #375 (line in Coconut source)
    "runWithState",  #376 (line in Coconut source)
    "runWaiSession",  #377 (line in Coconut source)
    "with_",  #378 (line in Coconut source)
    "withState",  #379 (line in Coconut source)
    "getState",  #380 (line in Coconut source)
    "getApp",  #381 (line in Coconut source)
    "pending",  #382 (line in Coconut source)
    "pendingWith",  #383 (line in Coconut source)
    "annotate",  #384 (line in Coconut source)
    "request",  #385 (line in Coconut source)
    "get",  #386 (line in Coconut source)
    "post",  #387 (line in Coconut source)
    "put",  #388 (line in Coconut source)
    "patch",  #389 (line in Coconut source)
    "options",  #390 (line in Coconut source)
    "delete",  #391 (line in Coconut source)
    "postHtmlForm",  #392 (line in Coconut source)
    "MatchHeader",  #393 (line in Coconut source)
    "MatchBody",  #394 (line in Coconut source)
    "bodyEquals",  #395 (line in Coconut source)
    "jsonBody",  #396 (line in Coconut source)
    "ResponseMatcher",  #397 (line in Coconut source)
    "formatHeader",  #398 (line in Coconut source)
    "match_",  #399 (line in Coconut source)
    "shouldRespondWith",  #400 (line in Coconut source)
    "WaiExpectation",  #401 (line in Coconut source)
    "SResponse"]  #402 (line in Coconut source)
