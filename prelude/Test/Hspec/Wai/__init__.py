#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xae2ba5e

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #22 (line in Coconut source)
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
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #55 (line in Coconut source)
if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_WaiSession(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_St_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
        __match_args__ = ('unWaiSession',)  #42 (line in Coconut source)
        def __new__(cls, unWaiSession: '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]'):  #42 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def unWaiSession(self) -> '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_WaiSession(_coconut.typing.NamedTuple("WaiSession", [("unWaiSession", '_coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_St_0, _coconut_typevar_A_0]):  #42 (line in Coconut source)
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
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        unWaiSession: _coconut.typing.Callable[[_coconut_typevar_St_0, _WT._Env], IO[_coconut_typevar_A_0]]  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unWaiSession,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

    @staticmethod  #49 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> WaiSession[T.Any, _coconut_typevar_B_0]:  #50 (line in Coconut source)
        return WaiSession(lambda _state, _env: IO.__pure__(x))  #50 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_1]:  #52 (line in Coconut source)
        return WaiSession(lambda state, env: fmap(func, self.unWaiSession(state, env)))  #53 (line in Coconut source)


    def __bind__(  #55 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_0],  #56 (line in Coconut source)
        WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_2]]) -> WaiSession[_coconut_typevar_St_0, _coconut_typevar_B_2]:  #55 (line in Coconut source)
        return WaiSession(lambda state, env:  #55 (line in Coconut source)
            ((bind)(self.unWaiSession(state, env), (lambda x: asWaiSession(func(x)).unWaiSession(state, env)))))  #56 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __liftIO__(io: T.Any) -> WaiSession:  #60 (line in Coconut source)
        return WaiSession(lambda _state, _env: io)  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __evaluateExample__(self, arg: T.Any) -> IO[_coconut_typevar_A_0]:  #62 (line in Coconut source)
        """What Hspec does with one, given what with_ or withState did."""  #63 (line in Coconut source)
        state, app = arg  #64 (line in Coconut source)
        return _coconut_tail_call_of(runWithState)(self, (state, app))  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unWaiSession',))  #65 (line in Coconut source)

@_coconut_tco  #68 (line in Coconut source)
def asWaiSession(m: T.Any) -> WaiSession:  #68 (line in Coconut source)
    return _coconut_tail_call_of(asActionOf)(m, _null)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asWaiSession)  #68 (line in Coconut source)


_null: WaiSession = WaiSession.__pure__(None)  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)

#: type WaiExpectation st = WaiSession st ()
_coconut_typevar_St_1 = _coconut.typing.TypeVar("_coconut_typevar_St_1", infer_variance=True)  #74 (line in Coconut source)
if TYPE_CHECKING:  #74 (line in Coconut source)
    WaiExpectation = _coconut.TypeAliasType("WaiExpectation", 'WaiSession[_coconut_typevar_St_1, Unit]', type_params=(_coconut_typevar_St_1,))  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    WaiExpectation = _coconut_type_alias('WaiExpectation', 'WaiSession[_coconut_typevar_St_1, Unit]', _coconut.globals(), None, None, (_coconut_typevar_St_1,))  #74 (line in Coconut source)



_coconut_typevar_St_2 = _coconut.typing.TypeVar("_coconut_typevar_St_2", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #77 (line in Coconut source)
def runWithState(session: WaiSession[_coconut_typevar_St_2, _coconut_typevar_A_1], arg: (_coconut.typing.Tuple[_coconut_typevar_St_2, Application])) -> IO[_coconut_typevar_A_1]:  #77 (line in Coconut source)
    """
    runWithState :: WaiSession st a -> (st, Application) -> IO a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(_WT.runSession)(_WT.ReaderT(lambda env: session.unWaiSession(arg[0], env)), arg[1])  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWithState)  #77 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #84 (line in Coconut source)
def runWaiSession(session: WaiSession[Unit, _coconut_typevar_A_2], app: Application) -> IO[_coconut_typevar_A_2]:  #84 (line in Coconut source)
    """
    runWaiSession :: WaiSession () a -> Application -> IO a
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(runWithState)(session, ((), app))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWaiSession)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def with_(make_app: IO[Application], *specs: Spec) -> Spec:  #91 (line in Coconut source)
    """
    with :: IO Application -> SpecWith ((), Application) -> Spec
    -- each example has an application of its own
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(before)(fmap(lambda app: ((), app), make_app), *specs)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def withState(make: IO[(_coconut.typing.Tuple[T.Any, Application])], *specs: Spec) -> Spec:  #99 (line in Coconut source)
    """
    withState :: IO (st, Application) -> SpecWith (st, Application) -> Spec
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of(before)(make, *specs)  #103 (line in Coconut source)


#: getState :: WaiSession st st
if not TYPE_CHECKING: _coconut_lazy_annotate_def(withState)  #99 (line in Coconut source)


getState: WaiSession[T.Any, T.Any] = WaiSession(lambda state, _env: IO.__pure__(state))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

#: getApp :: WaiSession st Application
getApp: WaiSession[T.Any, Application] = WaiSession(lambda _state, env: IO.__pure__(env.app))  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: pending :: WaiSession st ()
pending: WaiSession[T.Any, T.Any] = WaiSession(lambda _state, _env: _Spec.pending)  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)


_coconut_typevar_St_3 = _coconut.typing.TypeVar("_coconut_typevar_St_3", infer_variance=True)  #116 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #116 (line in Coconut source)

def annotate(message: str, session: WaiSession[_coconut_typevar_St_3, _coconut_typevar_A_3]) -> WaiSession[_coconut_typevar_St_3, _coconut_typevar_A_3]:  #116 (line in Coconut source)
    """
    annotate :: String -> WaiSession st a -> WaiSession st a
    -- puts the message in any failure
    """  #120 (line in Coconut source)
    return WaiSession(lambda state, env: _annotate(message, session.unWaiSession(state, env)))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(annotate)  #116 (line in Coconut source)


def pendingWith(reason: str) -> WaiSession[T.Any, T.Any]:  #124 (line in Coconut source)
    """
    pendingWith :: String -> WaiSession st ()
    """  #127 (line in Coconut source)
    return WaiSession(lambda _state, _env: _Spec.pendingWith(reason))  #128 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pendingWith)  #124 (line in Coconut source)


def request(  #134 (line in Coconut source)
    method: _coconut.typing.Union[bytes, str], path: _coconut.typing.Union[bytes, str], headers: _coconut.typing.Sequence[T.Any], body: _coconut.typing.Union[bytes, str]  #135 (line in Coconut source)
    ) -> WaiSession[T.Any, SResponse]:  #136 (line in Coconut source)
    """
    request :: Method -> ByteString -> [Header] -> ByteString -> WaiSession st SResponse
    """  #139 (line in Coconut source)
    bare = defaultRequest._replace(requestMethod=_to_bytes(method), requestHeaders=(list)((map)(_to_header, headers)))  #140 (line in Coconut source)
    sent = _WT.srequest(SRequest(_WT.setPath(bare, path), _to_bytes(body)))  #141 (line in Coconut source)
    return WaiSession(lambda _state, env: _WT.runReaderT(sent, env))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(request)  #134 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def get(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #145 (line in Coconut source)
    """
    get :: ByteString -> WaiSession st SResponse
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(request)("GET", path, [], b"")  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def post(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #152 (line in Coconut source)
    """
    post :: ByteString -> ByteString -> WaiSession st SResponse
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(request)("POST", path, [], body)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def put(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #159 (line in Coconut source)
    """
    put :: ByteString -> ByteString -> WaiSession st SResponse
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(request)("PUT", path, [], body)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def patch(path: _coconut.typing.Union[bytes, str], body: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #166 (line in Coconut source)
    """
    patch :: ByteString -> ByteString -> WaiSession st SResponse
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(request)("PATCH", path, [], body)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(patch)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def options(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #173 (line in Coconut source)
    """
    options :: ByteString -> WaiSession st SResponse
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(request)("OPTIONS", path, [], b"")  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def delete(path: _coconut.typing.Union[bytes, str]) -> WaiSession[T.Any, SResponse]:  #180 (line in Coconut source)
    """
    delete :: ByteString -> WaiSession st SResponse
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(request)("DELETE", path, [], b"")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def postHtmlForm(path: _coconut.typing.Union[bytes, str], fields: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]) -> WaiSession[T.Any, SResponse]:  #187 (line in Coconut source)
    """
    postHtmlForm :: ByteString -> [(String, String)] -> WaiSession st SResponse
    -- as a browser sends a form
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(request)("POST", path, [(hContentType, b"application/x-www-form-urlencoded"),], _parse.urlencode([  #192 (line in Coconut source)
        (name.replace("\n", "\r\n"), value.replace("\n", "\r\n")) for name, value in fields]))  #193 (line in Coconut source)


# Matchers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postHtmlForm)  #187 (line in Coconut source)


class MatchHeader(_coconut.typing.NamedTuple("MatchHeader", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]')])):  #200 (line in Coconut source)
    """
    data MatchHeader = MatchHeader ([Header] -> Body -> Maybe String)
    -- given the headers and body, what's wrong with them, if anything
    """  #204 (line in Coconut source)


    __slots__ = ()  #200 (line in Coconut source)
    _coconut_is_data = True  #200 (line in Coconut source)
    __match_args__ = ('check',)  #200 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #200 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #200 (line in Coconut source)
    def __eq__(self, other):  #200 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #200 (line in Coconut source)
    def __hash__(self):  #200 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #200 (line in Coconut source)
    if not TYPE_CHECKING:  #200 (line in Coconut source)
        check: _coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]  #200 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #200 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #200 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #200 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #200 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #200 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #200 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #200 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #200 (line in Coconut source)

class MatchBody(_coconut.typing.NamedTuple("MatchBody", [("check", '_coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]')])):  #207 (line in Coconut source)
    """
    data MatchBody = MatchBody ([Header] -> Body -> Maybe String)
    """  #210 (line in Coconut source)


    __slots__ = ()  #207 (line in Coconut source)
    _coconut_is_data = True  #207 (line in Coconut source)
    __match_args__ = ('check',)  #207 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #207 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #207 (line in Coconut source)
    def __eq__(self, other):  #207 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #207 (line in Coconut source)
    def __hash__(self):  #207 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #207 (line in Coconut source)
    if not TYPE_CHECKING:  #207 (line in Coconut source)
        check: _coconut.typing.Callable[[_coconut.typing.Sequence[Header], bytes], Maybe[str]]  #207 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #207 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #207 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #207 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #207 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #207 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (check,) = _coconut.data_field_getters(1)  #207 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #207 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('check',))  #207 (line in Coconut source)

def bodyEquals(body: bytes) -> MatchBody:  #213 (line in Coconut source)
    """
    bodyEquals :: Body -> MatchBody
    """  #216 (line in Coconut source)
    return MatchBody(lambda _headers, actual: _unless(actual == body, _mismatch("body", *_both(actual, body))))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bodyEquals)  #213 (line in Coconut source)


def jsonBody(x: T.Any) -> MatchBody:  #220 (line in Coconut source)
    """
    json :: Value -> MatchBody
    -- (what hspec-wai-json's quasiquoter makes) JSON that's equal to x's,
    --  however it's written
    """  #225 (line in Coconut source)
    return MatchBody(lambda _headers, actual: _check_json(_Aeson.toJSON(x), actual))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonBody)  #220 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _check_json(expected: _Aeson.Value, actual: bytes) -> Maybe[str]:  #229 (line in Coconut source)
    return _coconut_tail_call_of(_unless)(  #230 (line in Coconut source)
        eitherDecode(_Aeson.Value, actual) == Right(expected),  #231 (line in Coconut source)
        _mismatch("body", *_both(actual, _Aeson.encode(expected))))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_json)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def _unless(ok: bool, problem: str) -> Maybe[str]:  #236 (line in Coconut source)
    if ok:  #236 (line in Coconut source)
        return nothing  #236 (line in Coconut source)
    return _coconut_tail_call_of(Just)(problem)  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless)  #236 (line in Coconut source)


_match_any: MatchBody = MatchBody(lambda _headers, _body: nothing)  #239 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #239 (line in Coconut source)


class ResponseMatcher(_coconut.typing.NamedTuple("ResponseMatcher", [("matchStatus", 'int'), ("matchHeaders", '_coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]'), ("matchBody", '_coconut.typing.Union[MatchBody, bytes, str]')])):  #242 (line in Coconut source)
    """
    data ResponseMatcher = ResponseMatcher {matchStatus :: Int, matchHeaders :: [MatchHeader], matchBody :: MatchBody}
    -- a header's name and value can stand for a MatchHeader, and if there's no
    --  matchBody, any will do
    """  #247 (line in Coconut source)


    __slots__ = ()  #242 (line in Coconut source)
    _coconut_is_data = True  #242 (line in Coconut source)
    __match_args__ = ('matchStatus', 'matchHeaders', 'matchBody')  #242 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #242 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #242 (line in Coconut source)
    def __eq__(self, other):  #242 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #242 (line in Coconut source)
    def __hash__(self):  #242 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        matchStatus: int  #242 (line in Coconut source)
        matchHeaders: _coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]  #242 (line in Coconut source)
        matchBody: _coconut.typing.Union[MatchBody, bytes, str]  #242 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #242 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #242 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #242 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #242 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #242 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (matchStatus, matchHeaders, matchBody,) = _coconut.data_field_getters(3)  #242 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #242 (line in Coconut source)
    def __new__(cls, matchStatus: int=200, matchHeaders: _coconut.typing.Sequence[(_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])])]=[], matchBody: _coconut.typing.Union[MatchBody, bytes, str]=_match_any):  #242 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (matchStatus, matchHeaders, matchBody))  #242 (line in Coconut source)
    if not TYPE_CHECKING:  #242 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #242 (line in Coconut source)
        _field_defaults = {"matchStatus": __new__.__defaults__[0], "matchHeaders": __new__.__defaults__[1], "matchBody": __new__.__defaults__[2]}  #242 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('matchStatus', 'matchHeaders', 'matchBody'))  #242 (line in Coconut source)

if TYPE_CHECKING:  #250 (line in Coconut source)
    def _as_matcher(matcher: _coconut.typing.Union[ResponseMatcher, int, str, bytes]) -> ResponseMatcher:  #250 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @_coconut_match_params('0 matcher', {"matcher": '_coconut.typing.Union[ResponseMatcher, int, str, bytes]', "return": 'ResponseMatcher'})  #250 (line in Coconut source)
    def _as_matcher(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #250 (line in Coconut source)

        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #250 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #250 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #250 (line in Coconut source)
        if not _coconut_match_check_0:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_set_name_matcher = _coconut_sentinel  #252 (line in Coconut source)
                matcher = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("matcher" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("matcher")  #252 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, ResponseMatcher):  #252 (line in Coconut source)
                    _coconut_match_set_name_matcher = _coconut_match_temp_0  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  #252 (line in Coconut source)
                        _coconut_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_match_check_0:  #252 (line in Coconut source)
                matcher = _coconut_match_set_name_matcher  #252 (line in Coconut source)

                return matcher  #252 (line in Coconut source)

        if not _coconut_match_check_0:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_sentinel  #253 (line in Coconut source)
                code = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #253 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, int):  #253 (line in Coconut source)
                    _coconut_match_set_name_code = _coconut_match_temp_1  #253 (line in Coconut source)
                    if not _coconut_match_kwargs:  #253 (line in Coconut source)
                        _coconut_match_check_0 = True  #253 (line in Coconut source)
            if _coconut_match_check_0:  #253 (line in Coconut source)
                code = _coconut_match_set_name_code  #253 (line in Coconut source)

                return ResponseMatcher(code)  #253 (line in Coconut source)

        if not _coconut_match_check_0:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #254 (line in Coconut source)
            if TYPE_CHECKING:  #254 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #254 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_sentinel  #254 (line in Coconut source)
                body = _coconut_sentinel  #254 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #254 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_2  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_0 = True  #254 (line in Coconut source)
            if _coconut_match_check_0:  #254 (line in Coconut source)
                body = _coconut_match_set_name_body  #254 (line in Coconut source)

                return ResponseMatcher(200, [], body)  #254 (line in Coconut source)



        if _coconut_match_check_0 is False:  #250 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_matcher:', _coconut_match_args, _coconut_match_kwargs)  #250 (line in Coconut source)




def _mismatch(what: str, actual: T.Any, expected: T.Any) -> str:  #257 (line in Coconut source)
    return (f"{what} mismatch:\n  expected: {expected}\n  but got:  {actual}\n")  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #257 (line in Coconut source)


def _both(actual: bytes, expected: bytes) -> (_coconut.typing.Tuple[str, str]):  #262 (line in Coconut source)
    return ((repr(actual) if (__coconut_none_coalesce_0__ := _readable(actual)) is None else __coconut_none_coalesce_0__), (repr(expected) if (__coconut_none_coalesce_1__ := _readable(expected)) is None else __coconut_none_coalesce_1__)) if (  #263 (line in Coconut source)
        _readable(actual) is not None and _readable(expected) is not None  #264 (line in Coconut source)
        ) else (repr(actual), repr(expected))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_both)  #262 (line in Coconut source)


def _readable(s: bytes) -> _coconut.typing.Optional[str]:  #268 (line in Coconut source)
    """As it would be printed, if that would show what's in it."""  #269 (line in Coconut source)
    decoded = safe_call(s.decode).result  #270 (line in Coconut source)
    return decoded if decoded and decoded.isprintable() and not decoded[-1].isspace() else None  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_readable)  #268 (line in Coconut source)


def formatHeader(header: Header) -> str:  #274 (line in Coconut source)
    """
    formatHeader :: Header -> String
    """  #277 (line in Coconut source)
    _coconut_where_whole_0 = header[0].original + b": " + header[1]  #279 (line in Coconut source)


    return f"  {(repr(header) if (__coconut_none_coalesce_2__ := _readable(_coconut_where_whole_0)) is None else __coconut_none_coalesce_2__)}"  #278 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatHeader)  #274 (line in Coconut source)


if TYPE_CHECKING:  #282 (line in Coconut source)
    def _as_match_header(wanted: _coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]) -> MatchHeader:  #282 (line in Coconut source)
        """
    (<:>) :: HeaderName -> ByteString -> MatchHeader
    -- a header that there has to be is a pair here
    """  #282 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #282 (line in Coconut source)
else:  #282 (line in Coconut source)
    @_coconut_match_params('0 wanted', {"wanted": '_coconut.typing.Union[MatchHeader, (_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]', "return": 'MatchHeader'})  #282 (line in Coconut source)
    def _as_match_header(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
        """
    (<:>) :: HeaderName -> ByteString -> MatchHeader
    -- a header that there has to be is a pair here
    """  #282 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #282 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #282 (line in Coconut source)

        if TYPE_CHECKING:  #282 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #282 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #282 (line in Coconut source)
        if not _coconut_match_check_1:  #288 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #288 (line in Coconut source)
            if TYPE_CHECKING:  #288 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_sentinel  #288 (line in Coconut source)
                wanted = _coconut_sentinel  #288 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)):  #288 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #288 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_3, MatchHeader):  #288 (line in Coconut source)
                    _coconut_match_set_name_wanted = _coconut_match_temp_3  #288 (line in Coconut source)
                    if not _coconut_match_kwargs:  #288 (line in Coconut source)
                        _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #288 (line in Coconut source)

                return wanted  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #289 (line in Coconut source)
            if TYPE_CHECKING:  #289 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #289 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_sentinel  #289 (line in Coconut source)
                wanted = _coconut_sentinel  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("wanted" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("wanted")  #289 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_match_temp_4  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #289 (line in Coconut source)

                _coconut_where_header_0 = _to_header(wanted)  #290 (line in Coconut source)


                return MatchHeader(lambda headers, _body: _unless(_coconut_where_header_0 in headers, f"missing header:\n{formatHeader(_coconut_where_header_0)}\n"))  #289 (line in Coconut source)


        if _coconut_match_check_1 is False:  #282 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_match_header:', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)




@_coconut_tco  #290 (line in Coconut source)
def match_(res: SResponse, wanted: _coconut.typing.Union[ResponseMatcher, int, str, bytes]) -> Maybe[str]:  #293 (line in Coconut source)
    """
    match :: SResponse -> ResponseMatcher -> Maybe String
    -- what's wrong with a response
    """  #297 (line in Coconut source)
    code, headers, body = _as_matcher(wanted)  #298 (line in Coconut source)
    actual = res.simpleStatus.statusCode  #299 (line in Coconut source)
    missing = list(  #300 (line in Coconut source)
        catMaybes([header.check(res.simpleHeaders, res.simpleBody) for header in map(_as_match_header, headers)]))  #301 (line in Coconut source)
    body_matcher = body if (isinstance)(body, MatchBody) else bodyEquals(_to_bytes(body))  #303 (line in Coconut source)
    problems = "".join([  #304 (line in Coconut source)
        _mismatch("status", actual, code) if actual != code else "",  #305 (line in Coconut source)
        "".join(  #306 (line in Coconut source)
            [*missing, "the actual headers were:\n", *(formatHeader(header) + "\n" for header in res.simpleHeaders)]  #307 (line in Coconut source)
        ) if missing else "",  #308 (line in Coconut source)
        fromMaybe("", body_matcher.check(res.simpleHeaders, res.simpleBody))])  #309 (line in Coconut source)
    return _coconut_tail_call_of(_unless)(not problems, problems)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(match_)  #293 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def shouldRespondWith(  #314 (line in Coconut source)
    action: WaiSession[T.Any, SResponse], matcher: _coconut.typing.Union[ResponseMatcher, int, str, bytes]  #315 (line in Coconut source)
    ) -> WaiSession[T.Any, Unit]:  #316 (line in Coconut source)
    """
    shouldRespondWith :: HasCallStack => WaiSession st SResponse -> ResponseMatcher -> WaiExpectation st
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((bind))(action, (lambda res: _expect(match_(res, matcher))))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shouldRespondWith)  #314 (line in Coconut source)


if TYPE_CHECKING:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    def _expect(problem: Maybe[str]) -> WaiSession[T.Any, Unit]:  #323 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #323 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(problem: Maybe[str]) -> None:  #323 (line in Coconut source)
        if _coconut.isinstance(problem, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(problem, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #323 (line in Coconut source)
            pass  #323 (line in Coconut source)
        else:  #323 (line in Coconut source)
            _coconut.match_must_be_total(problem)  #323 (line in Coconut source)

else:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    @_coconut_match_params('1 problem', {"problem": 'Maybe[str]', "return": 'WaiSession[T.Any, Unit]'})  #324 (line in Coconut source)
    def _expect(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        if TYPE_CHECKING:  #323 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #323 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not _coconut_match_check_2:  #325 (line in Coconut source)
            if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #325 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #325 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #325 (line in Coconut source)
                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                            _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)

                return _coconut_tail_call_of(WaiSession.__pure__)(())  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #326 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut_sentinel  #326 (line in Coconut source)
                problem = _coconut_sentinel  #326 (line in Coconut source)
            if _coconut_match_args_len == 1:  #326 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #326 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Just):  #326 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1)  # type: _coconut_matched_fields  #326 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #326 (line in Coconut source)
                        _coconut_match_set_name_problem = _coconut_match_temp_8[0]  #326 (line in Coconut source)
                        if not _coconut_match_kwargs:  #326 (line in Coconut source)
                            _coconut_match_check_2 = True  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                problem = _coconut_match_set_name_problem  #326 (line in Coconut source)

                return WaiSession(lambda _state, _env: expectationFailure(problem))  #326 (line in Coconut source)



        if _coconut_match_check_2 is False:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expect:', _coconut_match_args, _coconut_match_kwargs)  #323 (line in Coconut source)




__all__ = [  #329 (line in Coconut source)
    "WaiSession",  #330 (line in Coconut source)
    "asWaiSession",  #331 (line in Coconut source)
    "runWithState",  #332 (line in Coconut source)
    "runWaiSession",  #333 (line in Coconut source)
    "with_",  #334 (line in Coconut source)
    "withState",  #335 (line in Coconut source)
    "getState",  #336 (line in Coconut source)
    "getApp",  #337 (line in Coconut source)
    "pending",  #338 (line in Coconut source)
    "pendingWith",  #339 (line in Coconut source)
    "annotate",  #340 (line in Coconut source)
    "request",  #341 (line in Coconut source)
    "get",  #342 (line in Coconut source)
    "post",  #343 (line in Coconut source)
    "put",  #344 (line in Coconut source)
    "patch",  #345 (line in Coconut source)
    "options",  #346 (line in Coconut source)
    "delete",  #347 (line in Coconut source)
    "postHtmlForm",  #348 (line in Coconut source)
    "MatchHeader",  #349 (line in Coconut source)
    "MatchBody",  #350 (line in Coconut source)
    "bodyEquals",  #351 (line in Coconut source)
    "jsonBody",  #352 (line in Coconut source)
    "ResponseMatcher",  #353 (line in Coconut source)
    "formatHeader",  #354 (line in Coconut source)
    "match_",  #355 (line in Coconut source)
    "shouldRespondWith",  #356 (line in Coconut source)
    "WaiExpectation",  #357 (line in Coconut source)
    "SResponse"]  #358 (line in Coconut source)
