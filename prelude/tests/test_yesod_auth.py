#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x84c6cf35

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_yesod_auth.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Yesod.Auth."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.classes import liftIO  #7 (line in Coconut source)
from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.IORef import IORef  #13 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #13 (line in Coconut source)
from prelude.Data.IORef import newIORef  #13 (line in Coconut source)
from prelude.Data.IORef import readIORef  #13 (line in Coconut source)
import prelude.Database.Persist as DB  #14 (line in Coconut source)
from prelude.Database.Persist import _coconut_op_U3d_U2e  #15 (line in Coconut source)
from prelude.Database.Persist import Entity  #16 (line in Coconut source)
from prelude.Database.Persist import Key  #16 (line in Coconut source)
from prelude.Database.Persist import entity  #16 (line in Coconut source)
from prelude.Database.Persist import entityFields  #16 (line in Coconut source)
from prelude.Database.Persist import unique  #16 (line in Coconut source)
from prelude.Database.Persist.Sql import ConnectionPool  #17 (line in Coconut source)
from prelude.Database.Persist.Sql import migrate  #17 (line in Coconut source)
from prelude.Database.Persist.Sql import runMigrationSilent  #17 (line in Coconut source)
from prelude.Database.Persist.Sql import runSqlPool  #17 (line in Coconut source)
from prelude.Database.Persist.Sqlite import createSqlitePool  #23 (line in Coconut source)
from prelude.Data.Pool import destroyAllResources  #24 (line in Coconut source)
from prelude.Data.List import lookup  #25 (line in Coconut source)
from prelude.Network.HTTP.Types import hAccept  #26 (line in Coconut source)
from prelude.Network.Wai import Application  #27 (line in Coconut source)
from prelude.System.Random import mkStdGen  #28 (line in Coconut source)
from prelude.tests.helpers import raised  #29 (line in Coconut source)
from prelude.tests.yesod_helpers import Keyed  #30 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Auth")  # NOQA (all of it is tested)  #31 (line in Coconut source)
from prelude.Yesod.Auth import *  # NOQA (all of it is tested)  #31 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #31 (line in Coconut source)
from prelude.Yesod.Auth import Message as Msg  #32 (line in Coconut source)
from prelude.Yesod.Auth.Dummy import authDummy  #33 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Auth.Email")  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Yesod.Auth.Email import *  # NOQA (all of it is tested)  #34 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Yesod.Auth.Hardcoded import YesodAuthHardcoded  #35 (line in Coconut source)
from prelude.Yesod.Auth.Hardcoded import authHardcoded  #35 (line in Coconut source)
import prelude.Yesod.Auth.Hardcoded as H  #36 (line in Coconut source)
import prelude.Yesod.Auth.Util.PasswordStore as P  #37 (line in Coconut source)
from prelude.Yesod.Core import Html  #38 (line in Coconut source)
from prelude.Yesod.Core import HandlerFor  #38 (line in Coconut source)
from prelude.Yesod.Core import Yesod  #38 (line in Coconut source)
from prelude.Yesod.Core import defaultCsrfSetCookieMiddleware  #38 (line in Coconut source)
from prelude.Yesod.Core import defaultLayout  #38 (line in Coconut source)
from prelude.Yesod.Core import mkYesodData  #38 (line in Coconut source)
from prelude.Yesod.Core import mkYesodDispatch  #38 (line in Coconut source)
from prelude.Yesod.Core import toWidget  #38 (line in Coconut source)
from prelude.Yesod.Core import toHtml  #38 (line in Coconut source)
from prelude.Yesod.Core.Handler import lookupSession  #49 (line in Coconut source)
from prelude.Yesod.Persist import YesodPersist  #50 (line in Coconut source)
from prelude.Yesod.Persist import runDB  #50 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Test")  # NOQA (used to test the sites)  #51 (line in Coconut source)
from prelude.Yesod.Test import *  # NOQA (used to test the sites)  #51 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (used to test the sites)  #51 (line in Coconut source)


def _like_a_browser(app: Application) -> Application:  #54 (line in Coconut source)
    """Asks for a page, unless the test asks for something else."""  #55 (line in Coconut source)
    return lambda req, respond: app(  #56 (line in Coconut source)
        req._replace(requestHeaders=[  #57 (line in Coconut source)
            *req.requestHeaders, *([]  #58 (line in Coconut source)
                if lookup(hAccept, req.requestHeaders) != nothing  #61 (line in Coconut source)
                else [(hAccept, b"text/html"),])]),  #62 (line in Coconut source)
        respond)  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like_a_browser)  #54 (line in Coconut source)


def passes(site: T.Any, *examples: YesodExample[T.Any]) -> None:  #69 (line in Coconut source)
    unIO(runYesodExample(testApp(site, _like_a_browser), do_(*examples)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(passes)  #69 (line in Coconut source)


JSON_HEADERS = [  #73 (line in Coconut source)
    addRequestHeader(("Accept", b"application/json")),  #74 (line in Coconut source)
    addRequestHeader(("Content-Type", b"application/json"))]  #75 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def post_form(url: str, **params: str) -> YesodExample[Unit]:  #79 (line in Coconut source)
    return _coconut_tail_call_of(request)(  #79 (line in Coconut source)
        setMethod(b"POST"), setUrl(url), *starmap(addPostParam, params.items()))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post_form)  #79 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def post_json(url: str, body: bytes) -> YesodExample[Unit]:  #84 (line in Coconut source)
    return _coconut_tail_call_of(request)(  #84 (line in Coconut source)
        setMethod(b"POST"), setUrl(url), *JSON_HEADERS, setRequestBody(body))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(post_json)  #84 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def get_json(url: str) -> YesodExample[Unit]:  #89 (line in Coconut source)
    return _coconut_tail_call_of(request)(setUrl(url), JSON_HEADERS[0])  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get_json)  #89 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def goes_to(path: str) -> YesodExample[Unit]:  #92 (line in Coconut source)
    return _coconut_tail_call_of(followRedirect.__bind__)(lambda found: assertEq("redirect", Right(path), found))  #93 (line in Coconut source)


# A site whose people are names:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(goes_to)  #92 (line in Coconut source)


@mkYesodData("""
/         HomeR    GET
/secret   SecretR  GET
/auth     AuthR    Auth getAuth
""")  #103 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SiteRoute'))  #104 (line in Coconut source)
class _coconut_union_SiteRoute(_coconut.union_base):  #104 (line in Coconut source)
    __slots__ = ()  #104 (line in Coconut source)
    if TYPE_CHECKING:  #104 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HomeR], _coconut.typing.Type[SecretR], _coconut.typing.Type[AuthR]], ...]]'  #104 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SiteRoute]]'  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_union_variants = ('HomeR', 'SecretR', 'AuthR')  #104 (line in Coconut source)
class HomeR(_coconut_union_SiteRoute, _coconut.collections.namedtuple("HomeR", ()), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ()  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)

class SecretR(_coconut_union_SiteRoute, _coconut.collections.namedtuple("SecretR", ()), _coconut.union_variant):  #106 (line in Coconut source)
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

class AuthR(_coconut_union_SiteRoute, _coconut.NamedTuple("AuthR", [("route", 'AuthRoute')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('route',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        route: AuthRoute  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #107 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    SiteRoute: _coconut.typing.TypeAlias = HomeR | SecretR | AuthR  #104 (line in Coconut source)
else:  #104 (line in Coconut source)
    _coconut_union_SiteRoute.__union_variants__ = (HomeR, SecretR, AuthR)  #104 (line in Coconut source)
    _coconut_union_SiteRoute.__union__ = _coconut_union_SiteRoute  #104 (line in Coconut source)
    SiteRoute = _coconut_union_SiteRoute  #104 (line in Coconut source)

if TYPE_CHECKING:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    def _who(creds: Creds) -> AuthenticationResult[str]:  #110 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #110 (line in Coconut source)
            if _coconut.isinstance(creds, _coconut.unhandled_data_type(Creds, 3)[0] or Creds):  #110 (line in Coconut source)
                pass  #110 (line in Coconut source)
            else:  #110 (line in Coconut source)
                _coconut.match_must_be_total(creds)  #110 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Creds, 'Creds', 3)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Creds, 'Creds', 3)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Creds, 'Creds', 3)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        if _coconut.isinstance(creds, Creds) and _coconut.bool():  #112 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Creds)(creds))[1]  #112 (line in Coconut source)
            assert _coconut_case_item_0 == "nobody"  #112 (line in Coconut source)
            return UserError(Msg.InvalidLogin())  #112 (line in Coconut source)
        if _coconut.isinstance(creds, Creds) and _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Creds)(creds))[1]  #113 (line in Coconut source)
            assert _coconut_case_item_1 == "broken"  #113 (line in Coconut source)
            return ServerError("the database is down")  #113 (line in Coconut source)
        if _coconut.isinstance(creds, Creds):  #114 (line in Coconut source)
            plugin = _coconut.data_fields_tuple(_coconut.fields_of(Creds)(creds))[0]  #114 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Creds)(creds))[1]  #114 (line in Coconut source)
            return Authenticated(f"{plugin}:{name}")  #114 (line in Coconut source)


        raise _coconut.NotImplementedError  #110 (line in Coconut source)
else:  #110 (line in Coconut source)
    @_coconut_tco  #110 (line in Coconut source)
    @_coconut_match_params('1 creds', {"creds": 'Creds', "return": 'AuthenticationResult[str]'})  #110 (line in Coconut source)
    def _who(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #110 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #110 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #110 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #110 (line in Coconut source)
        if not TYPE_CHECKING:  #110 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #110 (line in Coconut source)
        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if not TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Creds if TYPE_CHECKING or _coconut_type(Creds) is _coconut_type else _coconut_checkable(Creds))) if _coconut_match_args_len == 1 else False  #112 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #112 (line in Coconut source)
                if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #112 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, Creds if TYPE_CHECKING or _coconut_type(Creds) is _coconut_type else _coconut_checkable(Creds))):  #112 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, Creds, 'Creds', 3)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                        if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[1] == "nobody"):  #112 (line in Coconut source)
                            if not _coconut_match_kwargs:  #112 (line in Coconut source)
                                _coconut_match_check_0 = True  #112 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #112 (line in Coconut source)
                            _coconut_match_check_0 = None  #112 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Creds, 'Creds', 3, ())  #112 (line in Coconut source)
                if _coconut_match_check_0:  #112 (line in Coconut source)

                    return _coconut_tail_call_of(UserError)(Msg.InvalidLogin())  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, Creds if TYPE_CHECKING or _coconut_type(Creds) is _coconut_type else _coconut_checkable(Creds))):  #113 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Creds, 'Creds', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_2 else _coconut_match_temp_2  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[1] == "broken"):  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, Creds, 'Creds', 3, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(ServerError)("the database is down")  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Creds if TYPE_CHECKING or _coconut_type(Creds) is _coconut_type else _coconut_checkable(Creds))):  #114 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Creds, 'Creds', 3) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_plugin = _coconut_match_temp_5[0]  #114 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_5[1]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_0 = True  #114 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #114 (line in Coconut source)
                            _coconut_match_check_0 = None  #114 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Creds, 'Creds', 3, ())  #114 (line in Coconut source)
                if _coconut_match_check_0:  #114 (line in Coconut source)
                    plugin = _coconut_match_set_name_plugin  #114 (line in Coconut source)
                    name = _coconut_match_set_name_name  #114 (line in Coconut source)

                    return _coconut_tail_call_of(Authenticated)(f"{plugin}:{name}")  #114 (line in Coconut source)



        if not _coconut_match_check_0:  #110 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _who', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #110 (line in Coconut source)




@mkYesodDispatch(SiteRoute, globals())  #117 (line in Coconut source)
class Site(_coconut.NamedTuple("Site", [("to_referer", 'bool'), ("has_login", 'bool')]),  #118 (line in Coconut source)
    Keyed, YesodAuthHardcoded, Yesod):  #121 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('to_referer', 'has_login')  #118 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        to_referer: bool  #118 (line in Coconut source)
        has_login: bool  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (to_referer, has_login,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #118 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #118 (line in Coconut source)
        __iter_getitem__ = None  #118 (line in Coconut source)
    def __new__(cls,  #118 (line in Coconut source)
        to_referer: bool=False,  #119 (line in Coconut source)
        has_login: bool=True):  #120 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (to_referer, has_login))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #118 (line in Coconut source)
        _field_defaults = {"to_referer": __new__.__defaults__[0], "has_login": __new__.__defaults__[1]}  #118 (line in Coconut source)

    @_coconut_tco  #122 (line in Coconut source)
    def __authRoute__(self) -> Maybe[SiteRoute]:  #122 (line in Coconut source)
        if self.has_login:  #123 (line in Coconut source)
            return _coconut_tail_call_of(Just)(AuthR(LoginR()))  #123 (line in Coconut source)
        return nothing  #123 (line in Coconut source)


    @_coconut_tco  #125 (line in Coconut source)
    def __loginDest__(self) -> SiteRoute:  #125 (line in Coconut source)
        return _coconut_tail_call_of(HomeR)()  #125 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def __logoutDest__(self) -> SiteRoute:  #126 (line in Coconut source)
        return _coconut_tail_call_of(HomeR)()  #126 (line in Coconut source)

    def __redirectToReferer__(self) -> bool:  #127 (line in Coconut source)
        return self.to_referer  #127 (line in Coconut source)

    def __authPlugins__(self) -> _coconut.typing.Sequence[AuthPlugin]:  #128 (line in Coconut source)
        return [authDummy, authHardcoded]  #128 (line in Coconut source)


    @_coconut_tco  #130 (line in Coconut source)
    def __authenticate__(  #130 (line in Coconut source)
        self,  #131 (line in Coconut source)
        creds: Creds  #132 (line in Coconut source)
        ) -> HandlerFor[T.Any, AuthenticationResult[str]]:  #133 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_who(creds))  #133 (line in Coconut source)


    @_coconut_tco  #135 (line in Coconut source)
    def __doesUserNameExist__(self, name: str) -> HandlerFor[T.Any, bool]:  #135 (line in Coconut source)
        return _coconut_tail_call_of(pure)(name == "admin")  #136 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def __validatePassword__(  #138 (line in Coconut source)
        self,  #139 (line in Coconut source)
        name: str,  #140 (line in Coconut source)
        password: str  #141 (line in Coconut source)
        ) -> HandlerFor[T.Any, bool]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(pure)((name, password) == ("admin", "s3cret"))  #142 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('to_referer', 'has_login'))  #138 (line in Coconut source)

@_coconut_tco  #145 (line in Coconut source)
def _page(text: str) -> HandlerFor[T.Any, Html]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(defaultLayout)(toWidget(toHtml(text)))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page)  #145 (line in Coconut source)


getHomeR: HandlerFor[T.Any, Html] = maybeAuthId.__bind__(  #148 (line in Coconut source)
    lambda found: _page(f'You are {maybe("nobody", str, found)}.'))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)

getSecretR: HandlerFor[T.Any, Html] = requireAuthId.__bind__(  #152 (line in Coconut source)
    lambda name: _page(f"The secret of {name}"))  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)


def test_logging_in_and_out() -> None:  #157 (line in Coconut source)
    passes(  #158 (line in Coconut source)
        Site(),  #159 (line in Coconut source)
        get("/"),  #160 (line in Coconut source)
        bodyContains("You are nobody."),  #161 (line in Coconut source)
        get("/auth/login"),  #162 (line in Coconut source)
        statusIs(200),  #163 (line in Coconut source)
        htmlAllContain("title", "Log In"),  #164 (line in Coconut source)
        htmlCount("form", 2),  #165 (line in Coconut source)
        post_form("/auth/page/dummy", ident="ada"),  #166 (line in Coconut source)
        goes_to("/"),  #167 (line in Coconut source)
        bodyContains("You are dummy:ada."),  #168 (line in Coconut source)
        htmlAllContain(".message", "You are now logged in"),  #169 (line in Coconut source)
        get("/auth/logout"),  #170 (line in Coconut source)
        statusIs(200),  #171 (line in Coconut source)
        htmlAllContain("form[action]", "Continue"),  #172 (line in Coconut source)
        post_form("/auth/logout"),  #173 (line in Coconut source)
        goes_to("/"),  #174 (line in Coconut source)
        bodyContains("You are nobody."))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging_in_and_out)  #157 (line in Coconut source)


def test_pages_that_need_someone() -> None:  #179 (line in Coconut source)
    passes(  #180 (line in Coconut source)
        Site(),  #181 (line in Coconut source)
        get("/secret"),  #182 (line in Coconut source)
        goes_to("/auth/login"),  #183 (line in Coconut source)
        post_form("/auth/page/dummy", ident="ada"),  #184 (line in Coconut source)
        goes_to("/secret"),  #185 (line in Coconut source)
        bodyContains("The secret of dummy:ada"))  #186 (line in Coconut source)
    passes(Site(), get_json("/secret"), statusIs(401))  #188 (line in Coconut source)
    passes(Site(has_login=False), get("/secret"), statusIs(403))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pages_that_need_someone)  #179 (line in Coconut source)


def test_going_back() -> None:  #192 (line in Coconut source)
    passes(  #193 (line in Coconut source)
        Site(to_referer=True),  #194 (line in Coconut source)
        request(setUrl("/auth/login"), addRequestHeader(("Referer", b"http://x/there"))),  #195 (line in Coconut source)
        post_form("/auth/page/dummy", ident="ada"),  #196 (line in Coconut source)
        goes_to("http://x/there"))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_going_back)  #192 (line in Coconut source)


def test_whether_someone_is_logged_in() -> None:  #201 (line in Coconut source)
    passes(  #202 (line in Coconut source)
        Site(),  #203 (line in Coconut source)
        get("/auth/check"),  #204 (line in Coconut source)
        bodyContains("Not logged in."),  #205 (line in Coconut source)
        get("/auth/login"),  #206 (line in Coconut source)
        post_form("/auth/page/dummy", ident="ada"),  #207 (line in Coconut source)
        get("/auth/check"),  #208 (line in Coconut source)
        bodyContains("<p>Logged in.</p>"),  #209 (line in Coconut source)
        get_json("/auth/check"),  #210 (line in Coconut source)
        bodyEquals('{"logged_in":true}'))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_whether_someone_is_logged_in)  #201 (line in Coconut source)


def test_json() -> None:  #215 (line in Coconut source)
    passes(  #216 (line in Coconut source)
        Site(),  #217 (line in Coconut source)
        post_json("/auth/page/dummy", b'{"ident": "ada"}'),  #218 (line in Coconut source)
        statusIs(200),  #219 (line in Coconut source)
        bodyEquals('{"message":"Login Successful"}'),  #220 (line in Coconut source)
        get("/"),  #221 (line in Coconut source)
        bodyContains("You are dummy:ada."),  #222 (line in Coconut source)
        post_json("/auth/logout", b""),  #223 (line in Coconut source)
        bodyEquals('{"message":"Logged out successfully!"}'),  #224 (line in Coconut source)
        get("/"),  #225 (line in Coconut source)
        bodyContains("You are nobody."),  #226 (line in Coconut source)
        post_json("/auth/page/dummy", b'{"ident": "nobody"}'),  #227 (line in Coconut source)
        statusIs(401),  #228 (line in Coconut source)
        bodyEquals('{"message":"Invalid login"}'),  #229 (line in Coconut source)
        post_json("/auth/page/dummy", b'{"name": "ada"}'),  #230 (line in Coconut source)
        statusIs(400))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #215 (line in Coconut source)


def test_people_who_cannot_log_in() -> None:  #235 (line in Coconut source)
    passes(  #236 (line in Coconut source)
        Site(),  #237 (line in Coconut source)
        get("/auth/login"),  #238 (line in Coconut source)
        post_form("/auth/page/dummy", ident="nobody"),  #239 (line in Coconut source)
        goes_to("/auth/login"),  #240 (line in Coconut source)
        htmlAllContain(".message", "Invalid login"))  #241 (line in Coconut source)
    passes(  #243 (line in Coconut source)
        Site(has_login=False),  #244 (line in Coconut source)
        get("/auth/login"),  #245 (line in Coconut source)
        post_form("/auth/page/dummy", ident="nobody"),  #246 (line in Coconut source)
        statusIs(200),  #247 (line in Coconut source)
        htmlAllContain("h1", "Invalid login"),  #248 (line in Coconut source)
        get("/auth/login"),  #249 (line in Coconut source)
        post_form("/auth/page/dummy", ident="broken"),  #250 (line in Coconut source)
        htmlAllContain("h1", "Authentication Error"),  #251 (line in Coconut source)
        post_json("/auth/page/dummy", b'{"ident": "broken"}'),  #252 (line in Coconut source)
        statusIs(500),  #253 (line in Coconut source)
        bodyNotContains("database"))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_people_who_cannot_log_in)  #235 (line in Coconut source)


def test_hardcoded() -> None:  #258 (line in Coconut source)
    url = "/auth/page/hardcoded/login"  #259 (line in Coconut source)
    passes(  #260 (line in Coconut source)
        Site(),  #261 (line in Coconut source)
        get("/auth/login"),  #262 (line in Coconut source)
        post_form(url, username="admin", password="s3cret"),  #263 (line in Coconut source)
        goes_to("/"),  #264 (line in Coconut source)
        bodyContains("You are hardcoded:admin."),  #265 (line in Coconut source)
        get("/auth/login"),  #266 (line in Coconut source)
        post_form(url, username="admin", password="guess"),  #267 (line in Coconut source)
        goes_to("/auth/login"),  #268 (line in Coconut source)
        htmlAllContain(".message", "Invalid username/password combination"),  #269 (line in Coconut source)
        post_form(url, username="root", password="guess"),  #270 (line in Coconut source)
        goes_to("/auth/login"),  #271 (line in Coconut source)
        htmlAllContain(".message", "Login not found: root"))  #272 (line in Coconut source)
    assert H.loginR == PluginR("hardcoded", ["login",])  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hardcoded)  #258 (line in Coconut source)


def test_plugins_that_are_not_there() -> None:  #277 (line in Coconut source)
    passes(  #278 (line in Coconut source)
        Site(),  #279 (line in Coconut source)
        get("/auth/page/openid/x"),  #280 (line in Coconut source)
        statusIs(404),  #281 (line in Coconut source)
        get("/auth/page/dummy"),  #282 (line in Coconut source)
        statusIs(404),  #283 (line in Coconut source)
        get("/auth/nothing"),  #284 (line in Coconut source)
        statusIs(404))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_plugins_that_are_not_there)  #277 (line in Coconut source)


@do  #289 (line in Coconut source)
@_coconut_lazy_annotated  #290 (line in Coconut source)
async def _set_creds(redirects: bool) -> HandlerFor[T.Any, Maybe[str]]:  #290 (line in Coconut source)
    await setCreds(redirects, Creds("test", "nobody"))  #291 (line in Coconut source)
    nobody = await lookupSession(credsKey)  #292 (line in Coconut source)
    await setCreds(redirects, Creds("test", "ada"))  #293 (line in Coconut source)
    ada = await lookupSession(credsKey)  #294 (line in Coconut source)
    return pure((nobody, ada))  #295 (line in Coconut source)



def test_setting_creds() -> None:  #298 (line in Coconut source)
    from prelude.Yesod.Core.Internal.Run import runFakeHandler  #299 (line in Coconut source)
    found = unIO(  #300 (line in Coconut source)
        runFakeHandler(_coconut_frozendict(), const(T.cast(T.Any, None)), Site(), _set_creds(False)))  #301 (line in Coconut source)
    assert found == Right((nothing, Just("test:ada")))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_setting_creds)  #298 (line in Coconut source)


def test_sites_say_what_is_missing() -> None:  #306 (line in Coconut source)
    class Empty(YesodAuth):  #307 (line in Coconut source)
        pass  #307 (line in Coconut source)
    assert "YesodAuth" in str(raised(lambda: Empty().__loginDest__()))  #308 (line in Coconut source)
    assert "YesodAuth" in str(raised(lambda: Empty().__getAuthId__(Creds("a", "b"))))  #309 (line in Coconut source)

    class ById(YesodAuth):  #311 (line in Coconut source)
        @_coconut_tco  #312 (line in Coconut source)
        def __getAuthId__(self, creds: Creds) -> HandlerFor[T.Any, Maybe[str]]:  #312 (line in Coconut source)
            return _coconut_tail_call_of(HandlerFor.__pure__)(Just(creds.credsIdent) if creds.credsIdent else nothing)  #313 (line in Coconut source)


        if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #313 (line in Coconut source)
            _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"Creds": lambda: Creds, "HandlerFor": lambda: HandlerFor, "T": lambda: T, "Maybe": lambda: Maybe, "str": lambda: str})  #313 (line in Coconut source)

    results = [ById().__authenticate__(Creds("p", name)) for name in ["ada", ""]]  #315 (line in Coconut source)
    assert [unIO(_run(x)) for x in results] == [  #316 (line in Coconut source)
        Authenticated("ada"), UserError(Msg.InvalidLogin())]  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sites_say_what_is_missing)  #306 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _run(handler: HandlerFor[T.Any, T.Any]) -> IO[T.Any]:  #321 (line in Coconut source)
    from prelude.Yesod.Core.Internal.Run import runFakeHandler  #322 (line in Coconut source)
    return _coconut_tail_call_of(runFakeHandler(_coconut_frozendict(), const(T.cast(T.Any, None)), Site(), handler).__fmap__)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")))  #323 (line in Coconut source)


# What's said, in each language:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run)  #321 (line in Coconut source)


LANGUAGES = [  #329 (line in Coconut source)
    getattr(Msg, name) for name in Msg.__all__ if name.endswith("Message")  #330 (line in Coconut source)
    and name not in {"AuthMessage", "defaultMessage"}]  #331 (line in Coconut source)


def test_messages() -> None:  #335 (line in Coconut source)
    assert len(LANGUAGES) == 17  #336 (line in Coconut source)
    assert Msg.germanMessage(Msg.LoginTitle()) == "Anmelden"  #337 (line in Coconut source)
    assert Msg.frenchMessage(Msg.ConfirmationEmailSent("a@b")) == (  #338 (line in Coconut source)
        "Un message de confirmation a été envoyé à a@b.")  #339 (line in Coconut source)
    assert Msg.defaultMessage(Msg.LoginTitle()) == "Log In"  #341 (line in Coconut source)
    from prelude.base.deriving import constructors_of  #342 (line in Coconut source)
    messages = [  #343 (line in Coconut source)
        make("x") if make._fields else make()  #344 (line in Coconut source)
        for make in constructors_of(Msg.AuthMessage)]  #345 (line in Coconut source)
    assert len(messages) == 44  #347 (line in Coconut source)
    assert all((say(msg) for say in LANGUAGES for msg in messages))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages)  #335 (line in Coconut source)


def test_a_sites_own_messages() -> None:  #351 (line in Coconut source)
    class French(YesodAuth):  #352 (line in Coconut source)
        @_coconut_tco  #353 (line in Coconut source)
        def __renderAuthMessage__(self, langs: _coconut.typing.Sequence[str], message: Msg.AuthMessage) -> str:  #353 (line in Coconut source)
            return _coconut_tail_call_of(Msg.frenchMessage)(message)  #354 (line in Coconut source)


        if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #354 (line in Coconut source)
            _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"_coconut": lambda: _coconut, "str": lambda: str, "Msg": lambda: Msg})  #354 (line in Coconut source)

    assert Msg.LoginTitle().__renderMessage__(French(), []) == "Se connecter"  #356 (line in Coconut source)
    assert Msg.LoginTitle().__renderMessage__(None, []) == "Log In"  #357 (line in Coconut source)


# Passwords:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_sites_own_messages)  #351 (line in Coconut source)


def test_password_store() -> None:  #363 (line in Coconut source)
    # (from the package's documentation)
    hashed = b"sha256|12|lMzlNz0XK9eiPIYPY96QCQ==|1ZJ/R3qLEF0oCBVNtvNKLwZLpXPM7bLEy/Nc6QBxWro="  #365 (line in Coconut source)
    assert P.isPasswordFormatValid(hashed)  #366 (line in Coconut source)
    assert P.passwordStrength(hashed) == 12  #367 (line in Coconut source)
    salt = P.makeSalt(b"72cd18b5ebfe6e96")  #368 (line in Coconut source)
    made = P.makePasswordSalt(b"hunter2", salt, 4)  #369 (line in Coconut source)
    assert P.verifyPassword(b"hunter2", made)  #370 (line in Coconut source)
    assert not P.verifyPassword(b"hunter3", made)  #371 (line in Coconut source)
    stronger = P.strengthenPassword(made, 6)  #372 (line in Coconut source)
    assert P.passwordStrength(stronger) == 6  #373 (line in Coconut source)
    assert stronger == P.makePasswordSalt(b"hunter2", salt, 6)  #374 (line in Coconut source)
    assert P.strengthenPassword(stronger, 5) == stronger  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_password_store)  #363 (line in Coconut source)


def test_password_store_with_another_algorithm() -> None:  #378 (line in Coconut source)
    salt, after = P.genSaltRandom(mkStdGen(1))  #379 (line in Coconut source)
    assert P.genSaltRandom(after)[0] != salt  #380 (line in Coconut source)
    assert P.importSalt(P.exportSalt(salt)) == salt  #381 (line in Coconut source)
    made = P.makePasswordSaltWith(P.pbkdf2, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), b"pw", salt, 3)  #382 (line in Coconut source)
    assert P.verifyPasswordWith(P.pbkdf2, (_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ())), b"pw", made)  #383 (line in Coconut source)
    assert not P.verifyPassword(b"pw", made)  #384 (line in Coconut source)
    assert P.verifyPassword(b"pw", unIO(P.makePassword(b"pw", 2)))  #385 (line in Coconut source)
    assert unIO(P.genSaltIO) != unIO(P.genSaltIO)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_password_store_with_another_algorithm)  #378 (line in Coconut source)


def test_what_is_not_a_password() -> None:  #389 (line in Coconut source)
    bad = [b"", b"md5|1|a|b", b"sha256|x|a|" + b"c" * 44, b"sha256|4|a|short"]  #390 (line in Coconut source)
    assert not any(map(P.isPasswordFormatValid, bad))  #391 (line in Coconut source)
    assert [P.passwordStrength(x) for x in bad] == [0,] * 4  #392 (line in Coconut source)
    assert not any((P.verifyPassword(b"", x) for x in bad))  #393 (line in Coconut source)
    assert "too short" in str(raised(lambda: P.makeSalt(b"1234567")))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_not_a_password)  #389 (line in Coconut source)


def test_passwords_of_emails() -> None:  #397 (line in Coconut source)
    salted = unIO(saltPass("hunter2"))  #398 (line in Coconut source)
    assert isValidPass("hunter2", salted) and not isValidPass("hunter3", salted)  #399 (line in Coconut source)
    old = saltPass_("abcde", "hunter2")  #400 (line in Coconut source)
    assert old == "abcde" + "%032x" % int(old[5:], 16)  #401 (line in Coconut source)
    assert isValidPass("hunter2", old) and not isValidPass("hunter3", old)  #402 (line in Coconut source)


# A site whose people are in a database, and have emails:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_passwords_of_emails)  #397 (line in Coconut source)


@entity(unique=[("email",),])  #408 (line in Coconut source)
class User(_coconut.NamedTuple("User", [("email", 'str'), ("password", '_coconut.typing.Optional[str]'), ("verkey", '_coconut.typing.Optional[str]'), ("verified", 'bool')])):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('email', 'password', 'verkey', 'verified')  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        email: str  #409 (line in Coconut source)
        password: _coconut.typing.Optional[str]  #409 (line in Coconut source)
        verkey: _coconut.typing.Optional[str]  #409 (line in Coconut source)
        verified: bool  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (email, password, verkey, verified,) = _coconut.data_field_getters(4)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('email', 'password', 'verkey', 'verified'))  #409 (line in Coconut source)


UserF = entityFields(User)  #412 (line in Coconut source)


@mkYesodData("""
/         UHomeR   GET
/me       MeR      GET
/auth     UAuthR   Auth getAuth
""")  #419 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('UserRoute'))  #420 (line in Coconut source)
class _coconut_union_UserRoute(_coconut.union_base):  #420 (line in Coconut source)
    __slots__ = ()  #420 (line in Coconut source)
    if TYPE_CHECKING:  #420 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UHomeR], _coconut.typing.Type[MeR], _coconut.typing.Type[UAuthR]], ...]]'  #420 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_UserRoute]]'  #420 (line in Coconut source)
    else:  #420 (line in Coconut source)
        _coconut_union_variants = ('UHomeR', 'MeR', 'UAuthR')  #420 (line in Coconut source)
class UHomeR(_coconut_union_UserRoute, _coconut.collections.namedtuple("UHomeR", ()), _coconut.union_variant):  #421 (line in Coconut source)
    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ()  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

class MeR(_coconut_union_UserRoute, _coconut.collections.namedtuple("MeR", ()), _coconut.union_variant):  #422 (line in Coconut source)
    __slots__ = ()  #422 (line in Coconut source)
    _coconut_is_data = True  #422 (line in Coconut source)
    __match_args__ = ()  #422 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #422 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #422 (line in Coconut source)
    def __eq__(self, other):  #422 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #422 (line in Coconut source)
    def __hash__(self):  #422 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #422 (line in Coconut source)
    if not TYPE_CHECKING:  #422 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #422 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #422 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #422 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #422 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #422 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #422 (line in Coconut source)

class UAuthR(_coconut_union_UserRoute, _coconut.NamedTuple("UAuthR", [("route", 'AuthRoute')]), _coconut.union_variant):  #423 (line in Coconut source)
    __slots__ = ()  #423 (line in Coconut source)
    _coconut_is_data = True  #423 (line in Coconut source)
    __match_args__ = ('route',)  #423 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #423 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #423 (line in Coconut source)
    def __eq__(self, other):  #423 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #423 (line in Coconut source)
    def __hash__(self):  #423 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #423 (line in Coconut source)
    if not TYPE_CHECKING:  #423 (line in Coconut source)
        route: AuthRoute  #423 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #423 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #423 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #423 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #423 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #423 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #423 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #423 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #423 (line in Coconut source)


if TYPE_CHECKING:  #420 (line in Coconut source)
    UserRoute: _coconut.typing.TypeAlias = UHomeR | MeR | UAuthR  #420 (line in Coconut source)
else:  #420 (line in Coconut source)
    _coconut_union_UserRoute.__union_variants__ = (UHomeR, MeR, UAuthR)  #420 (line in Coconut source)
    _coconut_union_UserRoute.__union__ = _coconut_union_UserRoute  #420 (line in Coconut source)
    UserRoute = _coconut_union_UserRoute  #420 (line in Coconut source)

if TYPE_CHECKING:  #426 (line in Coconut source)
    Sent = _coconut.TypeAliasType("Sent", '(_coconut.typing.Tuple[str, str, str])')  # type: _coconut.typing.TypeAlias  #426 (line in Coconut source)
else:  #426 (line in Coconut source)
    Sent = _coconut_type_alias('Sent', '(_coconut.typing.Tuple[str, str, str])', _coconut.globals())  #426 (line in Coconut source)



@mkYesodDispatch(UserRoute, globals())  #429 (line in Coconut source)
class Users(_coconut.NamedTuple("Users", [("pool", 'ConnectionPool'), ("sent", 'IORef[_coconut.typing.Sequence[Sent]]')]),  #430 (line in Coconut source)
    Keyed, YesodAuthEmail, YesodAuthPersist, YesodPersist, Yesod):  #433 (line in Coconut source)
    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ('pool', 'sent')  #430 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        pool: ConnectionPool  #430 (line in Coconut source)
        sent: IORef[_coconut.typing.Sequence[Sent]]  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pool, sent,) = _coconut.data_field_getters(2)  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #430 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #430 (line in Coconut source)
        __iter_getitem__ = None  #430 (line in Coconut source)
    if TYPE_CHECKING:  #434 (line in Coconut source)
        __coconut_type_expr_0__ = _coconut_sentinel  #434 (line in Coconut source)
    else:  #434 (line in Coconut source)
        __coconut_type_expr_0__ = _coconut_type_alias('__coconut_type_expr_0__', 'Key[User]', _coconut.globals(), _coconut.locals())  #434 (line in Coconut source)
    __authId__ = _coconut.Annotated['Key[User]', __coconut_type_expr_0__]  #434 (line in Coconut source)
    if TYPE_CHECKING:  #435 (line in Coconut source)
        __coconut_type_expr_1__ = _coconut_sentinel  #435 (line in Coconut source)
    else:  #435 (line in Coconut source)
        __coconut_type_expr_1__ = _coconut_type_alias('__coconut_type_expr_1__', 'Key[User]', _coconut.globals(), _coconut.locals())  #435 (line in Coconut source)
    __authEmailId__ = _coconut.Annotated['Key[User]', __coconut_type_expr_1__]  #435 (line in Coconut source)

    def __dbPool__(self) -> ConnectionPool:  #437 (line in Coconut source)
        return self.pool  #437 (line in Coconut source)

    @_coconut_tco  #438 (line in Coconut source)
    def __authRoute__(self) -> Maybe[UserRoute]:  #438 (line in Coconut source)
        return _coconut_tail_call_of(Just)(UAuthR(LoginR()))  #438 (line in Coconut source)

    @_coconut_tco  #439 (line in Coconut source)
    def __loginDest__(self) -> UserRoute:  #439 (line in Coconut source)
        return _coconut_tail_call_of(UHomeR)()  #439 (line in Coconut source)

    @_coconut_tco  #440 (line in Coconut source)
    def __logoutDest__(self) -> UserRoute:  #440 (line in Coconut source)
        return _coconut_tail_call_of(UHomeR)()  #440 (line in Coconut source)

    @_coconut_tco  #441 (line in Coconut source)
    def __afterPasswordRoute__(self) -> UserRoute:  #441 (line in Coconut source)
        return _coconut_tail_call_of(MeR)()  #441 (line in Coconut source)


    @_coconut_tco  #443 (line in Coconut source)
    def __yesodMiddleware__(self, handler: T.Any) -> T.Any:  #443 (line in Coconut source)
        return _coconut_tail_call_of(defaultCsrfSetCookieMiddleware)(handler)  #444 (line in Coconut source)


    def __authPlugins__(self) -> _coconut.typing.Sequence[AuthPlugin]:  #446 (line in Coconut source)
        return [authEmail,]  #446 (line in Coconut source)


    @_coconut_tco  #448 (line in Coconut source)
    def __getAuthId__(self, creds: Creds) -> HandlerFor[T.Any, Maybe[Key[User]]]:  #448 (line in Coconut source)
        return _coconut_tail_call_of(runDB(DB.getBy(unique(User, email=creds.credsIdent))).__fmap__)(  #449 (line in Coconut source)
            _coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.entityKey) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey"))))  #450 (line in Coconut source)


    @_coconut_tco  #453 (line in Coconut source)
    def __addUnverified__(self, email: str, key: str) -> HandlerFor[T.Any, Key[User]]:  #453 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(DB.insert(User(email, None, key, False)))  #454 (line in Coconut source)


    @_coconut_tco  #456 (line in Coconut source)
    def __addUnverifiedWithPass__(  #456 (line in Coconut source)
        self,  #457 (line in Coconut source)
        email: str,  #458 (line in Coconut source)
        key: str,  #459 (line in Coconut source)
        password: str  #460 (line in Coconut source)
        ) -> HandlerFor[T.Any, Key[User]]:  #461 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(DB.insert(User(email, password, key, False)))  #462 (line in Coconut source)


    @_coconut_tco  #464 (line in Coconut source)
    def __sendVerifyEmail__(  #464 (line in Coconut source)
        self,  #465 (line in Coconut source)
        email: str,  #466 (line in Coconut source)
        key: str,  #467 (line in Coconut source)
        url: str  #468 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #469 (line in Coconut source)
        return _coconut_tail_call_of(HandlerFor.__liftIO__)(modifyIORef(self.sent, lambda xs: [*xs, (email, key, url)]))  #470 (line in Coconut source)


    @_coconut_tco  #472 (line in Coconut source)
    def __getVerifyKey__(self, email_id: Key[User]) -> HandlerFor[T.Any, Maybe[str]]:  #472 (line in Coconut source)
        return _coconut_tail_call_of(_field)(((lambda _coconut_obj: _coconut_obj.verkey) if TYPE_CHECKING else _coconut.operator.attrgetter("verkey")), email_id)  #473 (line in Coconut source)


    @_coconut_tco  #475 (line in Coconut source)
    def __setVerifyKey__(  #475 (line in Coconut source)
        self,  #476 (line in Coconut source)
        email_id: Key[User],  #477 (line in Coconut source)
        key: str  #478 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #479 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(DB.update(email_id, [(_coconut_op_U3d_U2e)(UserF.verkey, key),]))  #480 (line in Coconut source)


    @_coconut_tco  #482 (line in Coconut source)
    def __verifyAccount__(  #482 (line in Coconut source)
        self,  #483 (line in Coconut source)
        email_id: Key[User]  #484 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[Key[User]]]:  #485 (line in Coconut source)
        return _coconut_tail_call_of(runDB(DB.update(  #486 (line in Coconut source)
            email_id, [(_coconut_op_U3d_U2e)(UserF.verkey, None), (_coconut_op_U3d_U2e)(UserF.verified, True)]  #487 (line in Coconut source)
            )).__fmap__)(const(Just(email_id)))  #488 (line in Coconut source)


    @_coconut_tco  #490 (line in Coconut source)
    def __getPassword__(self, auth_id: Key[User]) -> HandlerFor[T.Any, Maybe[str]]:  #490 (line in Coconut source)
        return _coconut_tail_call_of(_field)(((lambda _coconut_obj: _coconut_obj.password) if TYPE_CHECKING else _coconut.operator.attrgetter("password")), auth_id)  #491 (line in Coconut source)


    @_coconut_tco  #493 (line in Coconut source)
    def __setPassword__(  #493 (line in Coconut source)
        self,  #494 (line in Coconut source)
        auth_id: Key[User],  #495 (line in Coconut source)
        password: str  #496 (line in Coconut source)
        ) -> HandlerFor[T.Any, Unit]:  #497 (line in Coconut source)
        return _coconut_tail_call_of(runDB)(DB.update(auth_id, [(_coconut_op_U3d_U2e)(UserF.password, password),]))  #498 (line in Coconut source)


    @_coconut_tco  #500 (line in Coconut source)
    def __getEmail__(self, email_id: Key[User]) -> HandlerFor[T.Any, Maybe[str]]:  #500 (line in Coconut source)
        return _coconut_tail_call_of(_field)(((lambda _coconut_obj: _coconut_obj.email) if TYPE_CHECKING else _coconut.operator.attrgetter("email")), email_id)  #501 (line in Coconut source)


    @_coconut_tco  #503 (line in Coconut source)
    def __getEmailCreds__(  #503 (line in Coconut source)
        self,  #504 (line in Coconut source)
        identifier: str  #505 (line in Coconut source)
        ) -> HandlerFor[T.Any, Maybe[EmailCreds[T.Any, T.Any]]]:  #506 (line in Coconut source)
        return _coconut_tail_call_of(runDB(DB.getBy(unique(User, email=identifier))).__fmap__)(_coconut.operator.methodcaller("__fmap__", _creds))  #507 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pool', 'sent'))  #507 (line in Coconut source)

    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #507 (line in Coconut source)
        _coconut.hide_temp_vars(_coconut.locals())  #507 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #510 (line in Coconut source)

@_coconut_tco  #510 (line in Coconut source)
def _maybe(x: _coconut.typing.Optional[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #510 (line in Coconut source)
    if x is None:  #510 (line in Coconut source)
        return nothing  #510 (line in Coconut source)
    return _coconut_tail_call_of(Just)(x)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_maybe)  #510 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def _field(func: _coconut.typing.Callable[[User], _coconut.typing.Optional[str]], key: Key[User]) -> HandlerFor[T.Any, Maybe[str]]:  #513 (line in Coconut source)
    return _coconut_tail_call_of(runDB(DB.get(key)).__fmap__)(_coconut.operator.methodcaller("__bind__", _coconut_base_compose(func, (_maybe, 0, False))))  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #513 (line in Coconut source)


@_coconut_tco  #517 (line in Coconut source)
def _creds(found: Entity[User]) -> EmailCreds[T.Any, T.Any]:  #517 (line in Coconut source)
    return _coconut_tail_call_of(EmailCreds)(  #517 (line in Coconut source)
        found.entityKey,  #518 (line in Coconut source)
        Just(found.entityKey),  #519 (line in Coconut source)
        found.entityVal.verified,  #520 (line in Coconut source)
        _maybe(found.entityVal.verkey),  #521 (line in Coconut source)
        found.entityVal.email)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_creds)  #517 (line in Coconut source)


getUHomeR: HandlerFor[T.Any, Html] = maybeAuth.__bind__(  #526 (line in Coconut source)
    lambda found: _page(f'You are {maybe("nobody", ((lambda _coconut_obj: _coconut_obj.entityVal.email) if TYPE_CHECKING else _coconut.operator.attrgetter("entityVal.email")), found)}.'))  #527 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #526 (line in Coconut source)

if TYPE_CHECKING:  #530 (line in Coconut source)
    _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(_page(f"{user.email} ({key.unKey})")) for [key, user] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #531 (line in Coconut source)
else:  #530 (line in Coconut source)
    @_coconut_tco  #530 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #530 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #530 (line in Coconut source)
        if TYPE_CHECKING:  #530 (line in Coconut source)
            _coconut_match_set_name_key = _coconut.unmatched  #530 (line in Coconut source)
            _coconut_match_set_name_user = _coconut.unmatched  #530 (line in Coconut source)
            key = _coconut.unmatched  #531 (line in Coconut source)
            user = _coconut.unmatched  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #530 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, user))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_args[0]  #530 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2)):  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, user))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
        _coconut_match_set_name_key = _coconut_match_temp_6[0]  #530 (line in Coconut source)
        _coconut_match_set_name_user = _coconut_match_temp_6[1]  #530 (line in Coconut source)
        if _coconut_match_kwargs:  #530 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((key, user))', _coconut_match_args, _coconut_match_kwargs)  #530 (line in Coconut source)
        key = _coconut_match_set_name_key  #530 (line in Coconut source)
        user = _coconut_match_set_name_user  #530 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #530 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((key, user))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #530 (line in Coconut source)
        return _coconut_tail_call_of(_page)(f"{user.email} ({key.unKey})")  #531 (line in Coconut source)

getMeR: HandlerFor[T.Any, Html] = requireAuthPair.__bind__(  #530 (line in Coconut source)
    ((lambda _coconut_lambda_arg_0: ([(_page(f"{user.email} ({key.unKey})")) for [key, user] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0))  #531 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #530 (line in Coconut source)


@pytest.fixture  #535 (line in Coconut source)
@_coconut_lazy_annotated  #536 (line in Coconut source)
def users(tmp_path: T.Any) -> _coconut.typing.Iterable[Users]:  #536 (line in Coconut source)
    pool = unIO(createSqlitePool(str(tmp_path / "test.db"), 1))  #537 (line in Coconut source)
    unIO(runSqlPool(runMigrationSilent(migrate(User)), pool))  #538 (line in Coconut source)
    yield Users(pool, unIO(newIORef([])))  #539 (line in Coconut source)
    unIO(destroyAllResources(pool))  #540 (line in Coconut source)



@do  #543 (line in Coconut source)
@_coconut_lazy_annotated  #544 (line in Coconut source)
async def click_email(users: Users) -> YesodExample[Unit]:  #544 (line in Coconut source)
    sent = await liftIO(readIORef(users.sent))  #545 (line in Coconut source)
    return get(sent[-1][-1])  #546 (line in Coconut source)



REGISTER = "/auth/page/email/register"  #549 (line in Coconut source)
FORGOT = "/auth/page/email/forgot-password"  #550 (line in Coconut source)
LOGIN = "/auth/page/email/login"  #551 (line in Coconut source)
SET_PASSWORD = "/auth/page/email/set-password"  #552 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def _registered(users: Users) -> YesodExample[Unit]:  #555 (line in Coconut source)
    return _coconut_tail_call_of(do_)(  #555 (line in Coconut source)
        get(REGISTER),  #556 (line in Coconut source)
        statusIs(200),  #557 (line in Coconut source)
        htmlAllContain("title", "Register a new account"),  #558 (line in Coconut source)
        request(  #559 (line in Coconut source)
            setMethod(b"POST"),  #560 (line in Coconut source)
            setUrl(REGISTER),  #561 (line in Coconut source)
            addToken,  #562 (line in Coconut source)
            addPostParam("email", "Ada@Example.com")),  #563 (line in Coconut source)
        statusIs(200),  #565 (line in Coconut source)
        bodyContains("A confirmation e-mail has been sent to ada@example.com."),  #566 (line in Coconut source)
        click_email(users),  #567 (line in Coconut source)
        goes_to(SET_PASSWORD),  #568 (line in Coconut source)
        htmlAllContain(".message", "Email address verified, please set a new password"),  #569 (line in Coconut source)
        htmlCount("input[type=password]", 2),  #570 (line in Coconut source)
        request(  #571 (line in Coconut source)
            setMethod(b"POST"),  #572 (line in Coconut source)
            setUrl(SET_PASSWORD),  #573 (line in Coconut source)
            addToken,  #574 (line in Coconut source)
            addPostParam("new", "hunter2"),  #575 (line in Coconut source)
            addPostParam("confirm", "hunter2")),  #576 (line in Coconut source)
        goes_to("/me"),  #578 (line in Coconut source)
        bodyContains("ada@example.com (1)"),  #579 (line in Coconut source)
        htmlAllContain(".message", "Password updated"))  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_registered)  #555 (line in Coconut source)


def test_registering(users: Users) -> None:  #584 (line in Coconut source)
    passes(users, _registered(users))  #585 (line in Coconut source)
    [(email, key, url)] = unIO(readIORef(users.sent))  #586 (line in Coconut source)
    assert email == "ada@example.com", TYPE_CHECKING or _coconut_assert_msg('email == "ada@example.com"', 'email', email)  #587 (line in Coconut source)
    assert url.endswith(f"/auth/page/email/verify/1/{key}")  #588 (line in Coconut source)
    # (the link only works once)
    passes(  #590 (line in Coconut source)
        users,  #591 (line in Coconut source)
        click_email(users),  #592 (line in Coconut source)
        htmlAllContain("p", "I'm sorry, but that was an invalid verification key."),  #593 (line in Coconut source)
        get("/auth/page/email/verify/zzz/key"),  #594 (line in Coconut source)
        statusIs(404),  #595 (line in Coconut source)
        get_json("/auth/page/email/verify/1/"),  #596 (line in Coconut source)
        statusIs(404),  #597 (line in Coconut source)
        get_json("/auth/page/email/verify/9/key"),  #598 (line in Coconut source)
        statusIs(401))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_registering)  #584 (line in Coconut source)


def test_logging_in_by_email(users: Users) -> None:  #603 (line in Coconut source)
    passes(users, _registered(users))  #604 (line in Coconut source)
    passes(  #605 (line in Coconut source)
        users,  #606 (line in Coconut source)
        get("/auth/login"),  #607 (line in Coconut source)
        statusIs(200),  #608 (line in Coconut source)
        htmlCount("input[type=email]", 1),  #609 (line in Coconut source)
        post_form(LOGIN, email="ada@example.com", password="hunter3"),  #610 (line in Coconut source)
        goes_to("/auth/login"),  #611 (line in Coconut source)
        htmlAllContain(".message", "Invalid email/password combination"),  #612 (line in Coconut source)
        post_form(LOGIN, email="ada", password="hunter2"),  #613 (line in Coconut source)
        goes_to("/auth/login"),  #614 (line in Coconut source)
        htmlAllContain(".message", "Invalid username/password combination"),  #615 (line in Coconut source)
        post_form(LOGIN, email="ada@example.com", password="hunter2"),  #616 (line in Coconut source)
        goes_to("/"),  #617 (line in Coconut source)
        bodyContains("You are ada@example.com."),  #618 (line in Coconut source)
        # (now the old password is needed for another one)
        get(SET_PASSWORD),  #620 (line in Coconut source)
        htmlCount("input[type=password]", 3),  #621 (line in Coconut source)
        post_form(SET_PASSWORD, new="next", confirm="next", current="wrong"),  #622 (line in Coconut source)
        goes_to(SET_PASSWORD),  #623 (line in Coconut source)
        htmlAllContain(".message", "Invalid current password, please try again"),  #624 (line in Coconut source)
        post_form(SET_PASSWORD, new="next", confirm="text", current="hunter2"),  #625 (line in Coconut source)
        goes_to(SET_PASSWORD),  #626 (line in Coconut source)
        htmlAllContain(".message", "Passwords did not match, please try again"),  #627 (line in Coconut source)
        post_form(SET_PASSWORD, new="ne", confirm="ne", current="hunter2"),  #628 (line in Coconut source)
        goes_to(SET_PASSWORD),  #629 (line in Coconut source)
        htmlAllContain(".message", "Password must be at least three characters"),  #630 (line in Coconut source)
        post_form(SET_PASSWORD, new="next", confirm="next"),  #631 (line in Coconut source)
        goes_to("/auth/login"),  #632 (line in Coconut source)
        htmlAllContain(".message", "You must be logged in to set a password"),  #633 (line in Coconut source)
        post_form(SET_PASSWORD, new="next", confirm="next", current="hunter2"),  #634 (line in Coconut source)
        goes_to("/me"))  #635 (line in Coconut source)
    passes(  #637 (line in Coconut source)
        users,  #638 (line in Coconut source)
        post_json(LOGIN, b'{"email": "ada@example.com", "password": "next"}'),  #639 (line in Coconut source)
        statusIs(200),  #640 (line in Coconut source)
        get("/me"),  #641 (line in Coconut source)
        statusIs(200))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging_in_by_email)  #603 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def forgot(email: str) -> YesodExample[Unit]:  #646 (line in Coconut source)
    return _coconut_tail_call_of(request)(  #646 (line in Coconut source)
        setMethod(b"POST"), setUrl(FORGOT), addToken, addPostParam("email", email))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forgot)  #646 (line in Coconut source)


def test_forgetting_a_password(users: Users) -> None:  #651 (line in Coconut source)
    passes(users, _registered(users))  #652 (line in Coconut source)
    passes(  #653 (line in Coconut source)
        users,  #654 (line in Coconut source)
        get(FORGOT),  #655 (line in Coconut source)
        htmlAllContain("title", "Password Reset"),  #656 (line in Coconut source)
        forgot("bob@example.com"),  #657 (line in Coconut source)
        goes_to(FORGOT),  #658 (line in Coconut source)
        htmlAllContain(".message", "Login not found: bob@example.com"),  #659 (line in Coconut source)
        forgot("ada@example.com"),  #660 (line in Coconut source)
        statusIs(200),  #661 (line in Coconut source)
        click_email(users),  #662 (line in Coconut source)
        goes_to(SET_PASSWORD),  #663 (line in Coconut source)
        htmlCount("input[type=password]", 2),  #664 (line in Coconut source)
        post_form(SET_PASSWORD, new="other", confirm="other"),  #665 (line in Coconut source)
        goes_to("/me"))  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forgetting_a_password)  #651 (line in Coconut source)


def test_registering_with_json(users: Users) -> None:  #670 (line in Coconut source)
    sent = b'{"email": "a@b.cd", "password": "hunter2"}'  #671 (line in Coconut source)
    with_token = addTokenFromCookie  #672 (line in Coconut source)
    passes(  #673 (line in Coconut source)
        users,  #674 (line in Coconut source)
        post_json(REGISTER, sent),  #675 (line in Coconut source)
        statusIs(403),  #676 (line in Coconut source)
        get(REGISTER),  #677 (line in Coconut source)
        request(  #678 (line in Coconut source)
            setMethod(b"POST"),  #679 (line in Coconut source)
            setUrl(REGISTER),  #680 (line in Coconut source)
            with_token,  #681 (line in Coconut source)
            *JSON_HEADERS,  #682 (line in Coconut source)
            setRequestBody(sent)),  #683 (line in Coconut source)
        statusIs(200),  #685 (line in Coconut source)
        bodyEquals('{"message":"A confirmation e-mail has been sent to a@b.cd."}'),  #686 (line in Coconut source)
        # (since there's a password already, this goes on without asking for one)
        click_email(users),  #688 (line in Coconut source)
        goes_to("/me"),  #689 (line in Coconut source)
        request(  #690 (line in Coconut source)
            setMethod(b"POST"),  #691 (line in Coconut source)
            setUrl(REGISTER),  #692 (line in Coconut source)
            with_token,  #693 (line in Coconut source)
            *JSON_HEADERS,  #694 (line in Coconut source)
            setRequestBody(b'{"email": "not one"}')),  #695 (line in Coconut source)
        statusIs(401),  #697 (line in Coconut source)
        bodyEquals('{"message":"Invalid email address provided"}'))  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_registering_with_json)  #670 (line in Coconut source)


def test_people_who_are_gone(users: Users) -> None:  #702 (line in Coconut source)
    passes(  #703 (line in Coconut source)
        users,  #704 (line in Coconut source)
        _registered(users),  #705 (line in Coconut source)
        liftIO(runSqlPool(DB.deleteWhere(User, []), users.pool)),  #706 (line in Coconut source)
        get("/"),  #707 (line in Coconut source)
        bodyContains("You are nobody."),  #708 (line in Coconut source)
        get(SET_PASSWORD),  #709 (line in Coconut source)
        goes_to("/auth/login"))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_people_who_are_gone)  #702 (line in Coconut source)


def test_routes_of_emails() -> None:  #714 (line in Coconut source)
    assert verifyR("1", "k", True) == PluginR(  #715 (line in Coconut source)
        "email", ["verify", "1", "k", "has-set-pass"])  #716 (line in Coconut source)
    assert verifyR("1", "k", False) == PluginR("email", ["verify", "1", "k"])  #718 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes_of_emails)  #714 (line in Coconut source)
