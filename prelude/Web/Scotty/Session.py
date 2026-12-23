#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87ac1280

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Web/Scotty/Session.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Web.Scotty.Session: something that's remembered about each visitor, on the
server, by a cookie that has only an id in it.

    jar = unIO(createSessionJar())

    @do
    async def login() -> ActionM[Unit]:
        name = await formParam("name")
        await createUserSession(jar, Just(3600), name)
        return redirect("/")

    @do
    async def home() -> ActionM[Unit]:
        found = await readUserSession(jar)
        return text(either(const("Who are you?"), "Hello, {}!".format, found))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



import secrets as _secrets  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.classes import liftIO  #22 (line in Coconut source)
from prelude.base.classes import pure  #22 (line in Coconut source)
from prelude.base.classes import seqM  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #25 (line in Coconut source)
from prelude.Control.Concurrent.STM import TVar  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM import newTVarIO  #26 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #26 (line in Coconut source)
from prelude.Control.Monad import forever  #27 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #28 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #28 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #28 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #28 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #28 (line in Coconut source)
from prelude.Web.Cookie import sameSiteLax  #29 (line in Coconut source)
from prelude.Web.Scotty import ActionM  #30 (line in Coconut source)
from prelude.Web.Scotty.Cookie import getCookie  #31 (line in Coconut source)
from prelude.Web.Scotty.Cookie import makeSimpleCookie  #31 (line in Coconut source)
from prelude.Web.Scotty.Cookie import setCookie  #31 (line in Coconut source)
from prelude.base.do_notation import do  #32 (line in Coconut source)


#: type SessionId = Text
if TYPE_CHECKING:  #36 (line in Coconut source)
    SessionId = _coconut.TypeAliasType("SessionId", 'str')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    SessionId = _coconut_type_alias('SessionId', 'str', _coconut.globals())  #36 (line in Coconut source)



class _coconut_union_SessionStatus(_coconut.union_base):  #39 (line in Coconut source)
    """
    data SessionStatus = SessionNotFound | SessionExpired
    """  #42 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    if TYPE_CHECKING:  #39 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SessionNotFound], _coconut.typing.Type[SessionExpired]], ...]]'  #39 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SessionStatus]]'  #39 (line in Coconut source)
    else:  #39 (line in Coconut source)
        _coconut_union_variants = ('SessionNotFound', 'SessionExpired')  #39 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SessionStatus'))(_coconut_union_SessionStatus)  #39 (line in Coconut source)
class SessionNotFound(_coconut_union_SessionStatus, _coconut.collections.namedtuple("SessionNotFound", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class SessionExpired(_coconut_union_SessionStatus, _coconut.collections.namedtuple("SessionExpired", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)



if TYPE_CHECKING:  #39 (line in Coconut source)
    SessionStatus = SessionNotFound | SessionExpired  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    _coconut_union_SessionStatus.__union_variants__ = (SessionNotFound, SessionExpired)  #39 (line in Coconut source)
    _coconut_union_SessionStatus.__union__ = _coconut_union_SessionStatus  #39 (line in Coconut source)
    SessionStatus = _coconut_union_SessionStatus  #39 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.typing.Tuple['SessionId', 'UTCTime', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('sessId', 'sessExpiresAt', 'sessContent')  #47 (line in Coconut source)
        def __new__(cls, sessId: 'SessionId', sessExpiresAt: 'UTCTime', sessContent: '_coconut_typevar_A_0'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def sessId(self) -> 'SessionId':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def sessExpiresAt(self) -> 'UTCTime':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def sessContent(self) -> '_coconut_typevar_A_0':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.typing.NamedTuple("Session", [("sessId", 'SessionId'), ("sessExpiresAt", 'UTCTime'), ("sessContent", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class Session(_coconut_data_fields_Session[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
    """
    data Session a = Session {sessId :: SessionId, sessExpiresAt :: UTCTime, sessContent :: a}
    """  #50 (line in Coconut source)


#: type SessionJar a = TVar (HashMap SessionId (Session a))
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('sessId', 'sessExpiresAt', 'sessContent')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        sessId: SessionId  #47 (line in Coconut source)
        sessExpiresAt: UTCTime  #47 (line in Coconut source)
        sessContent: _coconut_typevar_A_0  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sessId, sessExpiresAt, sessContent,) = _coconut.data_field_getters(3)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sessId', 'sessExpiresAt', 'sessContent'))  #47 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #54 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    SessionJar = _coconut.TypeAliasType("SessionJar", 'TVar[T.Mapping[SessionId, Session[_coconut_typevar_A_1]]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    SessionJar = _coconut_type_alias('SessionJar', 'TVar[T.Mapping[SessionId, Session[_coconut_typevar_A_1]]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #54 (line in Coconut source)


_COOKIE = "sess_id"  #56 (line in Coconut source)
_TIME_TO_LIVE: NominalDiffTime = secondsToNominalDiffTime(36000)  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def createSessionJar() -> IO[SessionJar[T.Any]]:  #60 (line in Coconut source)
    """
    createSessionJar :: IO (SessionJar a)
    -- sessions that have expired are removed as others are added, rather than
    --  by a thread, which would keep the prelude from ever noticing that all
    --  the other threads are deadlocked
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(newTVarIO)(frozendict())  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSessionJar)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def maintainSessions(jar: SessionJar[T.Any]) -> IO[Unit]:  #70 (line in Coconut source)
    """
    maintainSessions :: SessionJar a -> IO ()
    -- keeps removing the sessions that have expired, every second
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(forever)((seqM)(_remove_expired(jar), threadDelay(10**6)))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maintainSessions)  #70 (line in Coconut source)


@do  #78 (line in Coconut source)
async def _remove_expired(jar: SessionJar[T.Any]) -> IO[Unit]:  #79 (line in Coconut source)
    now = await getCurrentTime  #80 (line in Coconut source)
    return atomically(modifyTVar(jar, _coconut_partial(_unexpired, now)))  #81 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_expired)  #78 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def _unexpired(now: UTCTime, sessions: T.Mapping[SessionId, Session[T.Any]]) -> T.Mapping[SessionId, Session[T.Any]]:  #84 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({key: sess for key, sess in sessions.items() if sess.sessExpiresAt > now})  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unexpired)  #84 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #88 (line in Coconut source)

@do  #88 (line in Coconut source)
async def addSession(jar: SessionJar[_coconut_typevar_A_2], sess: Session[_coconut_typevar_A_2]) -> IO[Unit]:  #89 (line in Coconut source)
    """
    addSession :: SessionJar a -> Session a -> IO ()
    """  #92 (line in Coconut source)
    now = await getCurrentTime  #93 (line in Coconut source)
    return atomically(modifyTVar(jar, lambda sessions: frozendict({**_unexpired(now, sessions), sess.sessId: sess})))  #94 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSession)  #88 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def deleteSession(jar: SessionJar[T.Any], key: SessionId) -> ActionM[Unit]:  #97 (line in Coconut source)
    """
    deleteSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m ()
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_delete(jar, key))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSession)  #97 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _delete(jar: SessionJar[T.Any], key: SessionId) -> IO[Unit]:  #104 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(modifyTVar(jar, lambda sessions: frozendict({k: sess for k, sess in sessions.items() if k != key})))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete)  #104 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #108 (line in Coconut source)

@do  #108 (line in Coconut source)
async def createSession(jar: SessionJar[_coconut_typevar_A_3], seconds: Maybe[int], content: _coconut_typevar_A_3) -> IO[Session[_coconut_typevar_A_3]]:  #109 (line in Coconut source)
    """
    createSession :: SessionJar a -> Maybe Int -> a -> IO (Session a)
    -- one that lasts for this many seconds, or 10 hours. Its id can't be
    --  guessed.
    """  #114 (line in Coconut source)
    key = await IO(_secrets.token_urlsafe)  #115 (line in Coconut source)
    now = await getCurrentTime  #116 (line in Coconut source)
    sess = Session(key, addUTCTime(maybe(_TIME_TO_LIVE, secondsToNominalDiffTime, seconds), now), content)  #117 (line in Coconut source)
    await addSession(jar, sess)  #118 (line in Coconut source)
    return IO.__pure__(sess)  #119 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSession)  #108 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #122 (line in Coconut source)

@do  #122 (line in Coconut source)
async def createUserSession(jar: SessionJar[_coconut_typevar_A_4], seconds: Maybe[int], content: _coconut_typevar_A_4) -> ActionM[Session[_coconut_typevar_A_4]]:  #123 (line in Coconut source)
    """
    createUserSession :: MonadIO m => SessionJar a -> Maybe Int -> a -> ActionT m (Session a)
    -- one that the browser is given a cookie for, which scripts can't read
    """  #127 (line in Coconut source)
    sess = await liftIO(createSession(jar, seconds, content))  #128 (line in Coconut source)
    await setCookie(makeSimpleCookie(_COOKIE, sess.sessId)._replace(  #129 (line in Coconut source)
        setCookiePath=Just(b"/"), setCookieHttpOnly=True, setCookieSameSite=Just(sameSiteLax)))  #130 (line in Coconut source)
    return pure(sess)  #132 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(createUserSession)  #122 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #135 (line in Coconut source)
def getSession(jar: SessionJar[_coconut_typevar_A_5], key: SessionId) -> ActionM[Either[SessionStatus, Session[_coconut_typevar_A_5]]]:  #135 (line in Coconut source)
    """
    getSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m (Either SessionStatus (Session a))
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_find(jar, key))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSession)  #135 (line in Coconut source)


@do  #142 (line in Coconut source)
async def _find(jar: SessionJar[T.Any], key: SessionId) -> IO[Either[SessionStatus, Session[T.Any]]]:  #143 (line in Coconut source)
    sessions = await readTVarIO(jar)  #144 (line in Coconut source)
    now = await getCurrentTime  #145 (line in Coconut source)
    sess = sessions.get(key)  #146 (line in Coconut source)
    if sess is None:  #147 (line in Coconut source)
        return IO.__pure__(Left(SessionNotFound()))  #148 (line in Coconut source)
    elif sess.sessExpiresAt <= now:  #149 (line in Coconut source)
        await _delete(jar, key)  #150 (line in Coconut source)
        return IO.__pure__(Left(SessionExpired()))  #151 (line in Coconut source)
    else:  #152 (line in Coconut source)
        return IO.__pure__(Right(sess))  #153 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #142 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #156 (line in Coconut source)

@do  #156 (line in Coconut source)
async def getUserSession(jar: SessionJar[_coconut_typevar_A_6]) -> ActionM[Either[SessionStatus, Session[_coconut_typevar_A_6]]]:  #157 (line in Coconut source)
    """
    getUserSession :: MonadIO m => SessionJar a -> ActionT m (Either SessionStatus (Session a))
    -- the one that the browser has a cookie for
    """  #161 (line in Coconut source)
    key = await getCookie(_COOKIE)  #162 (line in Coconut source)
    return maybe(pure(Left(SessionNotFound())), _coconut_partial(getSession, jar), key)  #163 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserSession)  #156 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #166 (line in Coconut source)

@_coconut_tco  #166 (line in Coconut source)
def readSession(jar: SessionJar[_coconut_typevar_A_7], key: SessionId) -> ActionM[Either[SessionStatus, _coconut_typevar_A_7]]:  #166 (line in Coconut source)
    """
    readSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m (Either SessionStatus a)
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.sessContent) if TYPE_CHECKING else _coconut.operator.attrgetter("sessContent"))), getSession(jar, key))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSession)  #166 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #173 (line in Coconut source)
def readUserSession(jar: SessionJar[_coconut_typevar_A_8]) -> ActionM[Either[SessionStatus, _coconut_typevar_A_8]]:  #173 (line in Coconut source)
    """
    readUserSession :: MonadIO m => SessionJar a -> ActionT m (Either SessionStatus a)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.sessContent) if TYPE_CHECKING else _coconut.operator.attrgetter("sessContent"))), getUserSession(jar))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readUserSession)  #173 (line in Coconut source)


__all__ = [  #180 (line in Coconut source)
    "SessionStatus",  #181 (line in Coconut source)
    "Session",  #182 (line in Coconut source)
    "maintainSessions",  #183 (line in Coconut source)
    "addSession",  #184 (line in Coconut source)
    "deleteSession",  #185 (line in Coconut source)
    "getSession",  #186 (line in Coconut source)
    "readSession",  #187 (line in Coconut source)
    "readUserSession",  #188 (line in Coconut source)
    "SessionId",  #189 (line in Coconut source)
    "SessionJar",  #190 (line in Coconut source)
    "SessionNotFound",  #191 (line in Coconut source)
    "SessionExpired",  #192 (line in Coconut source)
    "createSessionJar",  #193 (line in Coconut source)
    "createSession",  #194 (line in Coconut source)
    "createUserSession",  #195 (line in Coconut source)
    "getUserSession"]  #196 (line in Coconut source)
