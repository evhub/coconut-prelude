#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xab7a3531

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_yesod_default.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Yesod, prelude.Yesod.Default.Config2, and prelude.Yesod.Default.Util."""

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
from pathlib import Path  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude.base.types import ErrorCall  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #11 (line in Coconut source)
from prelude.Data.Default import def_  #12 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #13 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import getPort  #13 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setPort  #13 (line in Coconut source)
from prelude.System.Log.FastLogger import newFileLoggerSet  #14 (line in Coconut source)
from prelude.System.Log.FastLogger import rmLoggerSet  #14 (line in Coconut source)
from prelude.tests.helpers import posix  #15 (line in Coconut source)
from prelude.tests.helpers import raised  #15 (line in Coconut source)
from prelude.tests.yesod_helpers import Plain  #16 (line in Coconut source)
from prelude.tests.yesod_helpers import body_of  #16 (line in Coconut source)
import prelude.Yesod as Y  #17 (line in Coconut source)
from prelude.Yesod import HandlerFor  #18 (line in Coconut source)
from prelude.Yesod import Html  #18 (line in Coconut source)
from prelude.Yesod import defaultLayout  #18 (line in Coconut source)
from prelude.Yesod import getYesod  #18 (line in Coconut source)
from prelude.Yesod import mkYesodData  #18 (line in Coconut source)
from prelude.Yesod import mkYesodDispatch  #18 (line in Coconut source)
from prelude.Yesod.Core.Types import loggerPutStr  #26 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Default.Config2")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Yesod.Default.Config2 import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Default.Util")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Yesod.Default.Util import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Yesod.Static import StaticRoute  #29 (line in Coconut source)
from prelude.Yesod.Static import base64md5  #29 (line in Coconut source)


def test_reexports() -> None:  #32 (line in Coconut source)
    assert Y.ireq and Y.runDB and Y.Yesod  #33 (line in Coconut source)
    assert len(set(Y.__all__)) == len(Y.__all__)  #34 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reexports)  #32 (line in Coconut source)


def test_merged_values() -> None:  #40 (line in Coconut source)
    first = MergedValue(toJSON({"a": 1, "b": {"c": 2}}))  #41 (line in Coconut source)
    second = MergedValue(toJSON({"a": 3, "b": {"c": 4, "d": 5}, "e": 6}))  #42 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(first, second) == MergedValue(  #43 (line in Coconut source)
        toJSON({"a": 1, "b": {"c": 2, "d": 5}, "e": 6}))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_merged_values)  #40 (line in Coconut source)


def test_settings(tmp_path: Path) -> None:  #48 (line in Coconut source)
    path = tmp_path / "settings.yml"  #49 (line in Coconut source)
    path.write_text('port: "_env:SOME_PORT:3000"\nhost: here\n', encoding="utf-8")  #50 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and T.Dict[str, T.Any]  #51 (line in Coconut source)
    found = unIO(loadAppSettings(_coconut.Annotated['T.Dict[str, T.Any]', _coconut_type_expr_0],  #51 (line in Coconut source)
        [str(path),],  #53 (line in Coconut source)
        [{"host": "there", "more": True},],  #54 (line in Coconut source)
        ignoreEnv))  #55 (line in Coconut source)
    assert found == {"port": 3000, "host": "here", "more": True}  #57 (line in Coconut source)
    assert posix(configSettingsYml) == "config/settings.yml"  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_settings)  #48 (line in Coconut source)


def test_settings_of_warp(  #61 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #62 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #63 (line in Coconut source)
    ) -> None:  #64 (line in Coconut source)
    settings = setPort(3000, defaultSettings)  #65 (line in Coconut source)
    monkeypatch.delenv("PORT", raising=False)  #66 (line in Coconut source)
    monkeypatch.delenv("DISPLAY_PORT", raising=False)  #67 (line in Coconut source)
    assert getPort(unIO(getDevSettings(settings))) == 3000  #68 (line in Coconut source)
    monkeypatch.setenv("PORT", "4000")  #69 (line in Coconut source)
    monkeypatch.setenv("DISPLAY_PORT", "80")  #70 (line in Coconut source)
    assert getPort(unIO(getDevSettings(settings))) == 4000  #71 (line in Coconut source)
    assert capsys.readouterr().out == (  #72 (line in Coconut source)
        "Devel application launched: http://localhost:3000\n"  #73 (line in Coconut source)
        + "Devel application launched: http://localhost:80\n")  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_settings_of_warp)  #61 (line in Coconut source)


def test_devel_main(  #78 (line in Coconut source)
    tmp_path: Path,  #79 (line in Coconut source)
    monkeypatch: pytest.MonkeyPatch,  #80 (line in Coconut source)
    capsys: pytest.CaptureFixture[str]  #81 (line in Coconut source)
    ) -> None:  #82 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #83 (line in Coconut source)
    (tmp_path / "yesod-devel").mkdir()  #84 (line in Coconut source)
    (tmp_path / "yesod-devel" / "devel-terminate").touch()  #85 (line in Coconut source)
    app = Y.toWaiAppPlain(Site())  #86 (line in Coconut source)
    unIO(develMainHelper(app.__fmap__(_coconut_partial((_coconut_comma_op), setPort(0, defaultSettings)))))  #87 (line in Coconut source)
    assert capsys.readouterr().out == "Starting devel application\n"  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_devel_main)  #78 (line in Coconut source)


def test_loggers(tmp_path: Path) -> None:  #91 (line in Coconut source)
    logs = unIO(newFileLoggerSet(4096, str(tmp_path / "log")))  #92 (line in Coconut source)
    unIO(loggerPutStr(unIO(makeYesodLogger(logs)), "hello\n"))  #93 (line in Coconut source)
    unIO(rmLoggerSet(logs))  #94 (line in Coconut source)
    assert (tmp_path / "log").read_text(encoding="utf-8") == "hello\n"  #95 (line in Coconut source)


# Widgets from files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_loggers)  #91 (line in Coconut source)


@mkYesodData("""
/         HomeR   GET
/static   StaticR Static files
""")  #104 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SiteRoute'))  #105 (line in Coconut source)
class _coconut_union_SiteRoute(_coconut.union_base):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HomeR], _coconut.typing.Type[StaticR]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SiteRoute]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('HomeR', 'StaticR')  #105 (line in Coconut source)
class HomeR(_coconut_union_SiteRoute, _coconut.collections.namedtuple("HomeR", ()), _coconut.union_variant):  #106 (line in Coconut source)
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

class StaticR(_coconut_union_SiteRoute, _coconut.NamedTuple("StaticR", [("route", 'StaticRoute')]), _coconut.union_variant):  #107 (line in Coconut source)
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
        route: StaticRoute  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #107 (line in Coconut source)


if TYPE_CHECKING:  #105 (line in Coconut source)
    SiteRoute: _coconut.typing.TypeAlias = HomeR | StaticR  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_SiteRoute.__union_variants__ = (HomeR, StaticR)  #105 (line in Coconut source)
    _coconut_union_SiteRoute.__union__ = _coconut_union_SiteRoute  #105 (line in Coconut source)
    SiteRoute = _coconut_union_SiteRoute  #105 (line in Coconut source)

@mkYesodDispatch(SiteRoute, globals())  #110 (line in Coconut source)
class Site(_coconut.NamedTuple("Site", [("files", 'T.Any'), ("widget", 'T.Any')]), Plain):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('files', 'widget')  #111 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        files: T.Any  #111 (line in Coconut source)
        widget: T.Any  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (files, widget,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #111 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #111 (line in Coconut source)
        __iter_getitem__ = None  #111 (line in Coconut source)
    def __new__(cls, files: T.Any=None, widget: T.Any=None):  #111 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (files, widget))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #111 (line in Coconut source)
        _field_defaults = {"files": __new__.__defaults__[0], "widget": __new__.__defaults__[1]}  #111 (line in Coconut source)

    @_coconut_tco  #112 (line in Coconut source)
    def __addStaticContent__(  #112 (line in Coconut source)
        self,  #113 (line in Coconut source)
        extension: str,  #114 (line in Coconut source)
        mime_type: str,  #115 (line in Coconut source)
        content: bytes  #116 (line in Coconut source)
        ) -> T.Any:  #117 (line in Coconut source)
        return _coconut_tail_call_of(addStaticContentExternal)(  #117 (line in Coconut source)
            lambda source: Right(source.strip()) if b"Ann" in source else Left("no"),  #118 (line in Coconut source)
            base64md5,  #119 (line in Coconut source)
            "static",  #120 (line in Coconut source)
            lambda pieces: StaticR(StaticRoute(pieces, [])),  #121 (line in Coconut source)
            extension,  #122 (line in Coconut source)
            mime_type,  #123 (line in Coconut source)
            content)  #124 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('files', 'widget'))  #112 (line in Coconut source)

getHomeR: HandlerFor[T.Any, Html] = getYesod.__bind__(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.widget) if TYPE_CHECKING else _coconut.operator.attrgetter("widget")), (defaultLayout, 0, False)))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


@pytest.fixture  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
def templates(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:  #132 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #133 (line in Coconut source)
    (tmp_path / "templates").mkdir()  #134 (line in Coconut source)
    files = {  #135 (line in Coconut source)
        "home.hamlet": "<p>Hello, #{name}!",  #136 (line in Coconut source)
        "home.lucius": "p { color: #{color}}",  #137 (line in Coconut source)
        "home.julius": "  greet(#{rawJS(name)});",  #138 (line in Coconut source)
        "about.cassius": "b\n    margin: 0"}  #139 (line in Coconut source)
    consume(  #141 (line in Coconut source)
        ((tmp_path / "templates" / file).write_text(text, encoding="utf-8")  #142 (line in Coconut source)
        for file, text in files.items()))  #143 (line in Coconut source)
    return tmp_path  #145 (line in Coconut source)



WAYS = [widgetFileNoReload, widgetFileReload]  #148 (line in Coconut source)


@pytest.mark.parametrize("widget_file", WAYS)  #151 (line in Coconut source)
@_coconut_lazy_annotated  #152 (line in Coconut source)
def test_widget_files(templates: Path, widget_file: T.Any) -> None:  #152 (line in Coconut source)
    from prelude.Text.Julius import rawJS  #153 (line in Coconut source)
    widget = widget_file(  #154 (line in Coconut source)
        def_(WidgetFileSettings), "home", {"color": "red", "rawJS": rawJS}, name="Ann")  #155 (line in Coconut source)
    page = body_of(Site(widget=widget), "/")  #157 (line in Coconut source)
    assert "<p>Hello, Ann!</p>" in page, TYPE_CHECKING or _coconut_assert_msg('"<p>Hello, Ann!</p>" in page', 'page', page)  #158 (line in Coconut source)
    [css] = (templates / "static" / "tmp").glob("*.css")  #159 (line in Coconut source)
    [js] = (templates / "static" / "tmp").glob("*.js")  #160 (line in Coconut source)
    # (styles that are read again each time keep their spaces)
    assert (  #162 (line in Coconut source)
        "".join(css.read_text(encoding="utf-8").split()).replace(";", "")  #163 (line in Coconut source)
        == "p{color:red}")  #164 (line in Coconut source)
    assert js.read_text(encoding="utf-8") == "greet(Ann);"  #166 (line in Coconut source)
    assert f'href="/static/tmp/{css.name}"' in page, TYPE_CHECKING or _coconut_assert_msg('f\'href="/static/tmp/{css.name}"\' in page', 'page', page)  #167 (line in Coconut source)
    assert f'src="/static/tmp/{js.name}"' in page, TYPE_CHECKING or _coconut_assert_msg('f\'src="/static/tmp/{js.name}"\' in page', 'page', page)  #168 (line in Coconut source)
    # (the same content is the same file)
    assert body_of(Site(widget=widget), "/") == page  #170 (line in Coconut source)



def test_some_widget_files(templates: Path) -> None:  #173 (line in Coconut source)
    page = body_of(Site(widget=widgetFileNoReload(WidgetFileSettings(), "about")), "/")  #174 (line in Coconut source)
    [css] = (templates / "static" / "tmp").glob("*")  #175 (line in Coconut source)
    assert css.read_text(encoding="utf-8") == "b{margin:0}"  #176 (line in Coconut source)
    assert css.name in page, TYPE_CHECKING or _coconut_assert_msg('css.name in page', 'css.name', css.name, 'page', page)  #177 (line in Coconut source)
    wrong = raised(lambda: widgetFileReload(WidgetFileSettings(), "nothing"))  #178 (line in Coconut source)
    assert (isinstance)(wrong, ErrorCall)  #179 (line in Coconut source)
    assert "Called widgetFileReload on 'nothing', but no templates" in str(wrong)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_some_widget_files)  #173 (line in Coconut source)


def test_scripts_that_cannot_be_smaller(templates: Path) -> None:  #183 (line in Coconut source)
    from prelude.Text.Julius import julius  #184 (line in Coconut source)
    body_of(Site(widget=Y.toWidget(julius(" bob(); "))), "/")  #185 (line in Coconut source)
    [js] = (templates / "static" / "tmp").glob("*.js")  #186 (line in Coconut source)
    assert js.read_text(encoding="utf-8") == " bob(); "  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_scripts_that_cannot_be_smaller)  #183 (line in Coconut source)


def test_globs() -> None:  #190 (line in Coconut source)
    assert globFile("hamlet", "home") == "templates/home.hamlet"  #191 (line in Coconut source)
    languages = defaultTemplateLanguages(WidgetFileSettings().wfsHamletSettings)  #192 (line in Coconut source)
    assert [x.tlExtension for x in languages] == [  #193 (line in Coconut source)
        "hamlet",  #194 (line in Coconut source)
        "cassius",  #195 (line in Coconut source)
        "julius",  #196 (line in Coconut source)
        "lucius"]  #197 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_globs)  #190 (line in Coconut source)
