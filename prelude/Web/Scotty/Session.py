#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb7bc935b

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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



import secrets as _secrets  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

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
from prelude.Control.Monad import forever  #33 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import getCurrentTime  #34 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #34 (line in Coconut source)
from prelude.Web.Cookie import sameSiteLax  #41 (line in Coconut source)
from prelude.Web.Scotty import ActionM  #42 (line in Coconut source)
from prelude.Web.Scotty.Cookie import getCookie  #43 (line in Coconut source)
from prelude.Web.Scotty.Cookie import makeSimpleCookie  #43 (line in Coconut source)
from prelude.Web.Scotty.Cookie import setCookie  #43 (line in Coconut source)
from prelude.base.do_notation import do  #44 (line in Coconut source)


#: type SessionId = Text
if TYPE_CHECKING:  #48 (line in Coconut source)
    SessionId = _coconut.TypeAliasType("SessionId", 'str')  # type: _coconut.typing.TypeAlias  #48 (line in Coconut source)
else:  #48 (line in Coconut source)
    SessionId = _coconut_type_alias('SessionId', 'str', _coconut.globals())  #48 (line in Coconut source)



class _coconut_union_SessionStatus(_coconut.union_base):  #51 (line in Coconut source)
    """
    data SessionStatus = SessionNotFound | SessionExpired
    """  #54 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    if TYPE_CHECKING:  #51 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SessionNotFound], _coconut.typing.Type[SessionExpired]], ...]]'  #51 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SessionStatus]]'  #51 (line in Coconut source)
    else:  #51 (line in Coconut source)
        _coconut_union_variants = ('SessionNotFound', 'SessionExpired')  #51 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SessionStatus = _coconut.class_named(_coconut_py_str('SessionStatus'))(_coconut_union_SessionStatus)  #51 (line in Coconut source)
class SessionNotFound(_coconut_union_SessionStatus, _coconut.collections.namedtuple("SessionNotFound", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)

class SessionExpired(_coconut_union_SessionStatus, _coconut.collections.namedtuple("SessionExpired", ()), _coconut.union_variant):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ()  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)



if TYPE_CHECKING:  #51 (line in Coconut source)
    SessionStatus = SessionNotFound | SessionExpired  #51 (line in Coconut source)
else:  #51 (line in Coconut source)
    _coconut_union_SessionStatus.__union_variants__ = (SessionNotFound, SessionExpired)  #51 (line in Coconut source)
    _coconut_union_SessionStatus.__union__ = _coconut_union_SessionStatus  #51 (line in Coconut source)
    SessionStatus = _coconut_union_SessionStatus  #51 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #59 (line in Coconut source)
if TYPE_CHECKING:  #59 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.typing.Tuple['SessionId', 'UTCTime', '_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __match_args__ = ('sessId', 'sessExpiresAt', 'sessContent')  #59 (line in Coconut source)
        def __new__(cls, sessId: 'SessionId', sessExpiresAt: 'UTCTime', sessContent: '_coconut_typevar_A_0'):  #59 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def sessId(self) -> 'SessionId':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def sessExpiresAt(self) -> 'UTCTime':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
        @_coconut.property  #59 (line in Coconut source)
        def sessContent(self) -> '_coconut_typevar_A_0':  #59 (line in Coconut source)
            raise _coconut.NotImplementedError()  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    class _coconut_data_fields_Session(_coconut.NamedTuple("Session", [("sessId", 'SessionId'), ("sessExpiresAt", 'UTCTime'), ("sessContent", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
        __slots__ = ()  #59 (line in Coconut source)
class Session(_coconut_data_fields_Session[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #59 (line in Coconut source)
    """
    data Session a = Session {sessId :: SessionId, sessExpiresAt :: UTCTime, sessContent :: a}
    """  #62 (line in Coconut source)


    #: type SessionJar a = TVar (HashMap SessionId (Session a))
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('sessId', 'sessExpiresAt', 'sessContent')  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        sessId: SessionId  #59 (line in Coconut source)
        sessExpiresAt: UTCTime  #59 (line in Coconut source)
        sessContent: _coconut_typevar_A_0  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sessId, sessExpiresAt, sessContent,) = _coconut.data_field_getters(3)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sessId', 'sessExpiresAt', 'sessContent'))  #59 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
if TYPE_CHECKING:  #66 (line in Coconut source)
    SessionJar = _coconut.TypeAliasType("SessionJar", 'TVar[T.Mapping[SessionId, Session[_coconut_typevar_A_1]]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    SessionJar = _coconut_type_alias('SessionJar', 'TVar[T.Mapping[SessionId, Session[_coconut_typevar_A_1]]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #66 (line in Coconut source)


_COOKIE = "sess_id"  #68 (line in Coconut source)
_TIME_TO_LIVE: NominalDiffTime = secondsToNominalDiffTime(36000)  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def createSessionJar() -> IO[SessionJar[T.Any]]:  #72 (line in Coconut source)
    """
    createSessionJar :: IO (SessionJar a)
    -- sessions that have expired are removed as others are added, rather than
    --  by a thread, which would keep the prelude from ever noticing that all
    --  the other threads are deadlocked
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(newTVarIO)(frozendict())  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSessionJar)  #72 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def maintainSessions(jar: SessionJar[T.Any]) -> IO[Unit]:  #82 (line in Coconut source)
    """
    maintainSessions :: SessionJar a -> IO ()
    -- keeps removing the sessions that have expired, every second
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(forever)((seqM)(_remove_expired(jar), threadDelay(10**6)))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maintainSessions)  #82 (line in Coconut source)


@do  #90 (line in Coconut source)
async def _remove_expired(jar: SessionJar[T.Any]) -> IO[Unit]:  #91 (line in Coconut source)
    now = await getCurrentTime  #92 (line in Coconut source)
    return atomically(modifyTVar(jar, _coconut_partial(_unexpired, now)))  #93 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_expired)  #90 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def _unexpired(  #96 (line in Coconut source)
    now: UTCTime,  #97 (line in Coconut source)
    sessions: T.Mapping[SessionId, Session[T.Any]]  #98 (line in Coconut source)
    ) -> T.Mapping[SessionId, Session[T.Any]]:  #99 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({key: sess for key, sess in sessions.items() if sess.sessExpiresAt > now})  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unexpired)  #96 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #104 (line in Coconut source)

@do  #103 (line in Coconut source)
async def addSession(jar: SessionJar[_coconut_typevar_A_2], sess: Session[_coconut_typevar_A_2]) -> IO[Unit]:  #104 (line in Coconut source)
    """
    addSession :: SessionJar a -> Session a -> IO ()
    """  #107 (line in Coconut source)
    now = await getCurrentTime  #108 (line in Coconut source)
    return atomically(  #109 (line in Coconut source)
        modifyTVar(  #110 (line in Coconut source)
            jar, lambda sessions: frozendict({**_unexpired(now, sessions), sess.sessId: sess})))  #111 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSession)  #103 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def deleteSession(jar: SessionJar[T.Any], key: SessionId) -> ActionM[Unit]:  #116 (line in Coconut source)
    """
    deleteSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_delete(jar, key))  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSession)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _delete(jar: SessionJar[T.Any], key: SessionId) -> IO[Unit]:  #123 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #124 (line in Coconut source)
        modifyTVar(  #125 (line in Coconut source)
            jar,  #126 (line in Coconut source)
            lambda sessions: frozendict(  #127 (line in Coconut source)
                {k: sess for k, sess in sessions.items() if k != key})))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete)  #123 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #135 (line in Coconut source)

@do  #134 (line in Coconut source)
async def createSession(  #135 (line in Coconut source)
    jar: SessionJar[_coconut_typevar_A_3],  #136 (line in Coconut source)
    seconds: Maybe[int],  #137 (line in Coconut source)
    content:  #138 (line in Coconut source)
    _coconut_typevar_A_3) -> IO[Session[_coconut_typevar_A_3]]:  #139 (line in Coconut source)
    """
    createSession :: SessionJar a -> Maybe Int -> a -> IO (Session a)
    -- one that lasts for this many seconds, or 10 hours. Its id can't be
    --  guessed.
    """  #144 (line in Coconut source)
    key = await IO(_secrets.token_urlsafe)  #145 (line in Coconut source)
    now = await getCurrentTime  #146 (line in Coconut source)
    sess = Session(  #147 (line in Coconut source)
        key,  #148 (line in Coconut source)
        addUTCTime(maybe(_TIME_TO_LIVE, secondsToNominalDiffTime, seconds), now),  #149 (line in Coconut source)
        content)  #150 (line in Coconut source)
    await addSession(jar, sess)  #152 (line in Coconut source)
    return IO.__pure__(sess)  #153 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(createSession)  #134 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #157 (line in Coconut source)

@do  #156 (line in Coconut source)
async def createUserSession(  #157 (line in Coconut source)
    jar: SessionJar[_coconut_typevar_A_4],  #158 (line in Coconut source)
    seconds: Maybe[int],  #159 (line in Coconut source)
    content:  #160 (line in Coconut source)
    _coconut_typevar_A_4) -> ActionM[Session[_coconut_typevar_A_4]]:  #161 (line in Coconut source)
    """
    createUserSession :: MonadIO m => SessionJar a -> Maybe Int -> a -> ActionT m (Session a)
    -- one that the browser is given a cookie for, which scripts can't read
    """  #165 (line in Coconut source)
    sess = await liftIO(createSession(jar, seconds, content))  #166 (line in Coconut source)
    await setCookie(makeSimpleCookie(_COOKIE, sess.sessId)._replace(  #167 (line in Coconut source)
        setCookiePath=Just(b"/"),  #168 (line in Coconut source)
        setCookieHttpOnly=True,  #169 (line in Coconut source)
        setCookieSameSite=Just(sameSiteLax)))  #170 (line in Coconut source)
    return pure(sess)  #172 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(createUserSession)  #156 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #181 (line in Coconut source)
def getSession(  #175 (line in Coconut source)
    jar: SessionJar[_coconut_typevar_A_5],  #176 (line in Coconut source)
    key: SessionId  #177 (line in Coconut source)
    ) -> ActionM[Either[SessionStatus, Session[_coconut_typevar_A_5]]]:  #178 (line in Coconut source)
    """
    getSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m (Either SessionStatus (Session a))
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(_find(jar, key))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSession)  #175 (line in Coconut source)


@do  #185 (line in Coconut source)
async def _find(  #186 (line in Coconut source)
    jar: SessionJar[T.Any],  #187 (line in Coconut source)
    key: SessionId  #188 (line in Coconut source)
    ) -> IO[Either[SessionStatus, Session[T.Any]]]:  #189 (line in Coconut source)
    sessions = await readTVarIO(jar)  #190 (line in Coconut source)
    now = await getCurrentTime  #191 (line in Coconut source)
    sess = sessions.get(key)  #192 (line in Coconut source)
    if sess is None:  #193 (line in Coconut source)
        return IO.__pure__(Left(SessionNotFound()))  #194 (line in Coconut source)
    elif sess.sessExpiresAt <= now:  #195 (line in Coconut source)
        await _delete(jar, key)  #196 (line in Coconut source)
        return IO.__pure__(Left(SessionExpired()))  #197 (line in Coconut source)
    else:  #198 (line in Coconut source)
        return IO.__pure__(Right(sess))  #199 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_find)  #185 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #203 (line in Coconut source)

@do  #202 (line in Coconut source)
async def getUserSession(  #203 (line in Coconut source)
    jar: SessionJar[_coconut_typevar_A_6]  #204 (line in Coconut source)
    ) -> ActionM[Either[SessionStatus, Session[_coconut_typevar_A_6]]]:  #205 (line in Coconut source)
    """
    getUserSession :: MonadIO m => SessionJar a -> ActionT m (Either SessionStatus (Session a))
    -- the one that the browser has a cookie for
    """  #209 (line in Coconut source)
    key = await getCookie(_COOKIE)  #210 (line in Coconut source)
    return maybe(pure(Left(SessionNotFound())), _coconut_partial(getSession, jar), key)  #211 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserSession)  #202 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #220 (line in Coconut source)
def readSession(  #214 (line in Coconut source)
    jar: SessionJar[_coconut_typevar_A_7],  #215 (line in Coconut source)
    key: SessionId  #216 (line in Coconut source)
    ) -> ActionM[Either[SessionStatus, _coconut_typevar_A_7]]:  #217 (line in Coconut source)
    """
    readSession :: MonadIO m => SessionJar a -> SessionId -> ActionT m (Either SessionStatus a)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.sessContent) if TYPE_CHECKING else _coconut.operator.attrgetter("sessContent"))), getSession(jar, key))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readSession)  #214 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #224 (line in Coconut source)

@_coconut_tco  #227 (line in Coconut source)
def readUserSession(jar: SessionJar[_coconut_typevar_A_8]) -> ActionM[Either[SessionStatus, _coconut_typevar_A_8]]:  #224 (line in Coconut source)
    """
    readUserSession :: MonadIO m => SessionJar a -> ActionT m (Either SessionStatus a)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_lambda_partial(fmap, ((lambda _coconut_obj: _coconut_obj.sessContent) if TYPE_CHECKING else _coconut.operator.attrgetter("sessContent"))), getUserSession(jar))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readUserSession)  #224 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "SessionStatus",  #232 (line in Coconut source)
    "Session",  #233 (line in Coconut source)
    "maintainSessions",  #234 (line in Coconut source)
    "addSession",  #235 (line in Coconut source)
    "deleteSession",  #236 (line in Coconut source)
    "getSession",  #237 (line in Coconut source)
    "readSession",  #238 (line in Coconut source)
    "readUserSession",  #239 (line in Coconut source)
    "SessionId",  #240 (line in Coconut source)
    "SessionJar",  #241 (line in Coconut source)
    "SessionNotFound",  #242 (line in Coconut source)
    "SessionExpired",  #243 (line in Coconut source)
    "createSessionJar",  #244 (line in Coconut source)
    "createSession",  #245 (line in Coconut source)
    "createUserSession",  #246 (line in Coconut source)
    "getUserSession"]  #247 (line in Coconut source)
