#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa837dda3

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/Wreq/Session.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Session: Network.Wreq's functions, for several requests that
share their cookies and connections.

    from prelude.Network.Wreq import defaults, responseBody
    import prelude.Network.Wreq.Session as S

    @do
    async def main() -> IO[Unit]:
        sesh = await S.newSession
        await S.post(sesh, "https://example.com/login", {"user": "ann", "password": "..."})
        r = await S.get(sesh, "https://example.com/mail")    # with the cookies from that
        return print_(r ^. responseBody)

seshRun is a lens onto how a session runs its requests, which can be changed,
such as to keep responses, with Network.Wreq.Cache.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

from prelude.base.classes import bind  #21 (line in Coconut source)
from prelude.base.do_notation import do  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.base.types import Unit  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #25 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #27 (line in Coconut source)
from prelude.Data.IORef import readIORef  #27 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import CookieJar  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import HistoriedResponse  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import ManagerSettings  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #28 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import createCookieJar  #35 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaultManagerSettings  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import defaults  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareDelete  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareGet  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareHead  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareMethod  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import prepareOptions  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePayloadMethod  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePost  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import preparePut  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import runIgnore  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import runRead  #36 (line in Coconut source)
from prelude.Network.Wreq.Internal import runReadHistory  #36 (line in Coconut source)
from prelude.Network.Wreq.Types import Options  #51 (line in Coconut source)
from prelude.Network.Wreq.Types import Req  #51 (line in Coconut source)
from prelude.Network.Wreq.Types import Session  #51 (line in Coconut source)


# Making sessions:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #58 (line in Coconut source)

@do  #57 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
async def _run_in(  #58 (line in Coconut source)
    jar_of: _coconut.typing.Callable[[_coconut_typevar_A_0], CookieJar],  #59 (line in Coconut source)
    sesh: Session,  #60 (line in Coconut source)
    run: _coconut.typing.Callable[[Req], IO[_coconut_typevar_A_0]],  #61 (line in Coconut source)
    req: Req  #62 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #63 (line in Coconut source)
    """Runs a request with a session's cookies and connections, and keeps the cookies that come back."""  #64 (line in Coconut source)
    _coconut_case_match_to_0 = sesh.seshCookies  #65 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #66 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #66 (line in Coconut source)
            _coconut_case_match_check_0 = True  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
        return run(  #67 (line in Coconut source)
            Req(Right(sesh.seshManager), req.reqRequest._replace(cookieJar=nothing)))  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut.unmatched  #70 (line in Coconut source)
            ref = _coconut.unmatched  #70 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #70 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #70 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #70 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_temp_1[0]  #70 (line in Coconut source)
                _coconut_case_match_check_0 = True  #70 (line in Coconut source)
        if _coconut_case_match_check_0:  #70 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
            jar = await readIORef(ref)  #71 (line in Coconut source)
            res = await run(  #72 (line in Coconut source)
                Req(  #73 (line in Coconut source)
                    Right(sesh.seshManager), req.reqRequest._replace(cookieJar=Just(jar))))  #74 (line in Coconut source)
            return (fmap)(lambda _: res, writeIORef(ref, jar_of(res)))  #77 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #65 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #65 (line in Coconut source)
                _coconut.match_already_handled()  #65 (line in Coconut source)
            else:  #65 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #65 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #65 (line in Coconut source)
            assert not _coconut.isinstance(sesh.seshCookies, (_coconut.unhandled_data_type(Nothing, 0)[0] or Nothing, _coconut.unhandled_data_type(Just, 1)[0] or Just))  #65 (line in Coconut source)


@do  #80 (line in Coconut source)
@_coconut_lazy_annotated  #81 (line in Coconut source)
async def newSessionControl(  #81 (line in Coconut source)
    jar: Maybe[CookieJar],  #82 (line in Coconut source)
    settings: ManagerSettings  #83 (line in Coconut source)
    ) -> IO[Session]:  #84 (line in Coconut source)
    """
    newSessionControl :: Maybe CookieJar -> ManagerSettings -> IO Session
    -- with these cookies to begin with, or Nothing to ignore cookies
    """  #88 (line in Coconut source)
    ref = await maybe(IO.__pure__(nothing), lambda given: (fmap)(Just, newIORef(given)), jar)  #89 (line in Coconut source)
    manager = await newManager(settings)  #90 (line in Coconut source)
    return IO.__pure__(Session(  #91 (line in Coconut source)
        ref,  #92 (line in Coconut source)
        manager,  #93 (line in Coconut source)
        lambda sesh, run: _coconut_lambda_partial(_run_in, ((lambda _coconut_obj: _coconut_obj.responseCookieJar) if TYPE_CHECKING else _coconut.operator.attrgetter("responseCookieJar")), sesh, run),  #94 (line in Coconut source)
        lambda sesh, run: _coconut_lambda_partial(_run_in, ((lambda _coconut_obj: _coconut_obj.hrFinalResponse.responseCookieJar) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse.responseCookieJar")), sesh, run)))  #95 (line in Coconut source)


#: newSession :: IO Session

newSession: IO[Session] = newSessionControl(  #100 (line in Coconut source)
    Just(createCookieJar([])), defaultManagerSettings)  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)

#: newAPISession :: IO Session
#: -- one that ignores cookies
newAPISession: IO[Session] = newSessionControl(nothing, defaultManagerSettings)  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #109 (line in Coconut source)

@_coconut_tco  #112 (line in Coconut source)
def withSession(use: _coconut.typing.Callable[[Session], IO[_coconut_typevar_A_1]]) -> IO[_coconut_typevar_A_1]:  #109 (line in Coconut source)
    """
    withSession :: (Session -> IO a) -> IO a
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(newSession.__bind__)(use)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSession)  #109 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #116 (line in Coconut source)

@_coconut_tco  #119 (line in Coconut source)
def withAPISession(use: _coconut.typing.Callable[[Session], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #116 (line in Coconut source)
    """
    withAPISession :: (Session -> IO a) -> IO a
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(newAPISession.__bind__)(use)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withAPISession)  #116 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #123 (line in Coconut source)

@_coconut_tco  #130 (line in Coconut source)
def withSessionControl(  #123 (line in Coconut source)
    jar: Maybe[CookieJar],  #124 (line in Coconut source)
    settings: ManagerSettings,  #125 (line in Coconut source)
    use: _coconut.typing.Callable[[Session], IO[_coconut_typevar_A_3]]  #126 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #127 (line in Coconut source)
    """
    withSessionControl :: Maybe CookieJar -> ManagerSettings -> (Session -> IO a) -> IO a
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of(newSessionControl(jar, settings).__bind__)(use)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSessionControl)  #123 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #134 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def withSessionWith(settings: ManagerSettings, use: _coconut.typing.Callable[[Session], IO[_coconut_typevar_A_4]]) -> IO[_coconut_typevar_A_4]:  #134 (line in Coconut source)
    """
    withSessionWith :: ManagerSettings -> (Session -> IO a) -> IO a
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(withSessionControl)(Just(createCookieJar([])), settings, use)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSessionWith)  #134 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def getSessionCookieJar(sesh: Session) -> IO[Maybe[CookieJar]]:  #141 (line in Coconut source)
    """
    getSessionCookieJar :: Session -> IO (Maybe CookieJar)
    """  #144 (line in Coconut source)
    _coconut_case_match_to_1 = sesh.seshCookies  #145 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #146 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #146 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #146 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #146 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #146 (line in Coconut source)
            _coconut_case_match_check_1 = True  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #146 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(nothing)  #146 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING:  #147 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #147 (line in Coconut source)
            _coconut_match_set_name_ref = _coconut.unmatched  #147 (line in Coconut source)
            ref = _coconut.unmatched  #147 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #147 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #147 (line in Coconut source)
                _coconut_match_set_name_ref = _coconut_match_temp_3[0]  #147 (line in Coconut source)
                _coconut_case_match_check_1 = True  #147 (line in Coconut source)
        if _coconut_case_match_check_1:  #147 (line in Coconut source)
            ref = _coconut_match_set_name_ref  #147 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #147 (line in Coconut source)
            return (fmap)(Just, readIORef(ref))  #147 (line in Coconut source)


    #: seshRun :: Lens' Session (Session -> Run Body -> Run Body)
    #: -- how a session runs a request, given how it would be run outside it
    if _coconut_case_match_check_1 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #145 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #145 (line in Coconut source)
                _coconut.match_already_handled()  #145 (line in Coconut source)
            else:  #145 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #145 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #145 (line in Coconut source)

    raise _coconut_MatchError('match sesh.seshCookies:', _coconut_case_match_to_1)  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSessionCookieJar)  #141 (line in Coconut source)


seshRun: Lens = field("seshRun")  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


# Requests:


@_coconut_tco  #158 (line in Coconut source)
def getWith(opts: Options, sesh: Session, url: str) -> IO[Response[bytes]]:  #158 (line in Coconut source)
    """
    getWith :: Options -> Session -> String -> IO (Response ByteString)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareGet(opts, url), sesh.seshRun(sesh, runRead))  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getWith)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def get(sesh: Session, url: str) -> IO[Response[bytes]]:  #165 (line in Coconut source)
    """
    get :: Session -> String -> IO (Response ByteString)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(getWith)(defaults, sesh, url)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def headWith(opts: Options, sesh: Session, url: str) -> IO[Response[Unit]]:  #172 (line in Coconut source)
    """
    headWith :: Options -> Session -> String -> IO (Response ())
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareHead(opts, url), sesh.seshRun(sesh, runIgnore))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headWith)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def head_(sesh: Session, url: str) -> IO[Response[Unit]]:  #179 (line in Coconut source)
    """
    head_ :: Session -> String -> IO (Response ())
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(headWith)(defaults._replace(redirects=0), sesh, url)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def optionsWith(opts: Options, sesh: Session, url: str) -> IO[Response[Unit]]:  #186 (line in Coconut source)
    """
    optionsWith :: Options -> Session -> String -> IO (Response ())
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareOptions(opts, url), sesh.seshRun(sesh, runIgnore))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsWith)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def options(sesh: Session, url: str) -> IO[Response[Unit]]:  #193 (line in Coconut source)
    """
    options :: Session -> String -> IO (Response ())
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(optionsWith)(defaults, sesh, url)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(options)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def deleteWith(opts: Options, sesh: Session, url: str) -> IO[Response[bytes]]:  #200 (line in Coconut source)
    """
    deleteWith :: Options -> Session -> String -> IO (Response ByteString)
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareDelete(opts, url), sesh.seshRun(sesh, runRead))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteWith)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def delete(sesh: Session, url: str) -> IO[Response[bytes]]:  #207 (line in Coconut source)
    """
    delete :: Session -> String -> IO (Response ByteString)
    """  #210 (line in Coconut source)
    return _coconut_tail_call_of(deleteWith)(defaults, sesh, url)  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #207 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def postWith(  #214 (line in Coconut source)
    opts: Options,  #215 (line in Coconut source)
    sesh: Session,  #216 (line in Coconut source)
    url: str,  #217 (line in Coconut source)
    payload: T.Any  #218 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #219 (line in Coconut source)
    """
    postWith :: Postable a => Options -> Session -> String -> a -> IO (Response ByteString)
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePost(opts, url, payload), sesh.seshRun(sesh, runRead))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postWith)  #214 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def post(sesh: Session, url: str, payload: T.Any) -> IO[Response[bytes]]:  #226 (line in Coconut source)
    """
    post :: Postable a => Session -> String -> a -> IO (Response ByteString)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of(postWith)(defaults, sesh, url, payload)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def putWith(  #233 (line in Coconut source)
    opts: Options,  #234 (line in Coconut source)
    sesh: Session,  #235 (line in Coconut source)
    url: str,  #236 (line in Coconut source)
    payload: T.Any  #237 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #238 (line in Coconut source)
    """
    putWith :: Putable a => Options -> Session -> String -> a -> IO (Response ByteString)
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePut(opts, url, payload), sesh.seshRun(sesh, runRead))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(putWith)  #233 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def put(sesh: Session, url: str, payload: T.Any) -> IO[Response[bytes]]:  #245 (line in Coconut source)
    """
    put :: Putable a => Session -> String -> a -> IO (Response ByteString)
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(putWith)(defaults, sesh, url, payload)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(put)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def customMethodWith(  #252 (line in Coconut source)
    name: str,  #253 (line in Coconut source)
    opts: Options,  #254 (line in Coconut source)
    sesh: Session,  #255 (line in Coconut source)
    url: str  #256 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #257 (line in Coconut source)
    """
    customMethodWith :: String -> Options -> Session -> String -> IO (Response ByteString)
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), sesh.seshRun(sesh, runRead))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethodWith)  #252 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def customMethod(name: str, sesh: Session, url: str) -> IO[Response[bytes]]:  #264 (line in Coconut source)
    """
    customMethod :: String -> Session -> String -> IO (Response ByteString)
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(customMethodWith)(name, defaults, sesh, url)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customMethod)  #264 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def customPayloadMethodWith(  #271 (line in Coconut source)
    name: str,  #272 (line in Coconut source)
    opts: Options,  #273 (line in Coconut source)
    sesh: Session,  #274 (line in Coconut source)
    url: str,  #275 (line in Coconut source)
    payload: T.Any  #276 (line in Coconut source)
    ) -> IO[Response[bytes]]:  #277 (line in Coconut source)
    """
    customPayloadMethodWith :: Postable a => String -> Options -> Session -> String -> a -> IO (Response ByteString)
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), sesh.seshRun(  #281 (line in Coconut source)
        sesh, runRead))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customPayloadMethodWith)  #271 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def customHistoriedMethodWith(  #286 (line in Coconut source)
    name: str,  #287 (line in Coconut source)
    opts: Options,  #288 (line in Coconut source)
    sesh: Session,  #289 (line in Coconut source)
    url: str  #290 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #291 (line in Coconut source)
    """
    customHistoriedMethodWith :: String -> Options -> Session -> String -> IO (HistoriedResponse ByteString)
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of((bind))(prepareMethod(name.encode(), opts, url), sesh.seshRunHistory(  #295 (line in Coconut source)
        sesh, runReadHistory))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedMethodWith)  #286 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def customHistoriedPayloadMethodWith(  #300 (line in Coconut source)
    name: str,  #301 (line in Coconut source)
    opts: Options,  #302 (line in Coconut source)
    sesh: Session,  #303 (line in Coconut source)
    url: str,  #304 (line in Coconut source)
    payload: T.Any  #305 (line in Coconut source)
    ) -> IO[HistoriedResponse[bytes]]:  #306 (line in Coconut source)
    """
    customHistoriedPayloadMethodWith :: Postable a => String -> Options -> Session -> String -> a -> IO (HistoriedResponse ByteString)
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of((bind))(preparePayloadMethod(name.encode(), opts, url, payload), sesh.seshRunHistory(  #310 (line in Coconut source)
        sesh, runReadHistory))  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customHistoriedPayloadMethodWith)  #300 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "seshRun",  #316 (line in Coconut source)
    "newSessionControl",  #317 (line in Coconut source)
    "newSession",  #318 (line in Coconut source)
    "newAPISession",  #319 (line in Coconut source)
    "withSession",  #320 (line in Coconut source)
    "withAPISession",  #321 (line in Coconut source)
    "withSessionControl",  #322 (line in Coconut source)
    "withSessionWith",  #323 (line in Coconut source)
    "getSessionCookieJar",  #324 (line in Coconut source)
    "getWith",  #325 (line in Coconut source)
    "get",  #326 (line in Coconut source)
    "headWith",  #327 (line in Coconut source)
    "head_",  #328 (line in Coconut source)
    "optionsWith",  #329 (line in Coconut source)
    "options",  #330 (line in Coconut source)
    "deleteWith",  #331 (line in Coconut source)
    "delete",  #332 (line in Coconut source)
    "postWith",  #333 (line in Coconut source)
    "post",  #334 (line in Coconut source)
    "putWith",  #335 (line in Coconut source)
    "put",  #336 (line in Coconut source)
    "customMethodWith",  #337 (line in Coconut source)
    "customMethod",  #338 (line in Coconut source)
    "customPayloadMethodWith",  #339 (line in Coconut source)
    "customHistoriedMethodWith",  #340 (line in Coconut source)
    "customHistoriedPayloadMethodWith"]  #341 (line in Coconut source)
