#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2938268a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_yesod_static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Yesod.Static and prelude.Yesod.EmbeddedStatic."""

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


import os as _os  #3 (line in Coconut source)
import sys as _sys  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import ErrorCall  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Data.Default import def_  #12 (line in Coconut source)
from prelude.Text.Julius import julius  #13 (line in Coconut source)
from prelude.tests.helpers import raised  #14 (line in Coconut source)
from prelude.tests.yesod_helpers import Plain  #15 (line in Coconut source)
from prelude.tests.yesod_helpers import get  #15 (line in Coconut source)
from prelude.tests.yesod_helpers import header_of  #15 (line in Coconut source)
from prelude.Yesod.Core import Html  #16 (line in Coconut source)
from prelude.Yesod.Core import HandlerFor  #16 (line in Coconut source)
from prelude.Yesod.Core import defaultLayout  #16 (line in Coconut source)
from prelude.Yesod.Core import mkYesodData  #16 (line in Coconut source)
from prelude.Yesod.Core import mkYesodDispatch  #16 (line in Coconut source)
from prelude.Yesod.Core import toWidget  #16 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.EmbeddedStatic")  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Yesod.EmbeddedStatic import *  # NOQA (all of it is tested)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #25 (line in Coconut source)
from prelude.Yesod.Routes.Class import parseRoute  #26 (line in Coconut source)
from prelude.Yesod.Routes.Class import renderRoute  #26 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Static")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Yesod.Static import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)

FILES = _coconut_frozendict({"foo": "Bar\n",  #29 (line in Coconut source)
    "bar/baz-1.js": "1;",  #31 (line in Coconut source)
    "css/a.css": "p {background: url('/static/p.png')}",  #32 (line in Coconut source)
    "css/b.css": "b {color: red}",  #33 (line in Coconut source)
    "Upper.txt": "upper",  #34 (line in Coconut source)
    "tmp/ignored": "",  #35 (line in Coconut source)
    ".hidden": ""})  #36 (line in Coconut source)


def _write(folder: T.Any, path: str, text: str) -> None:  #40 (line in Coconut source)
    (folder / path).parent.mkdir(exist_ok=True)  #41 (line in Coconut source)
    (folder / path).write_bytes(text.encode())  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #40 (line in Coconut source)


@pytest.fixture  #45 (line in Coconut source)
@_coconut_tco  #46 (line in Coconut source)
@_coconut_lazy_annotated  #46 (line in Coconut source)
def folder(tmp_path: T.Any) -> str:  #46 (line in Coconut source)
    """A folder with these files in it."""  #47 (line in Coconut source)
    consume(starmap(_coconut_partial(_write, tmp_path), FILES.items()))  #48 (line in Coconut source)
    return _coconut_tail_call_of(str)(tmp_path)  #49 (line in Coconut source)



@mkYesodData("""
/         HomeR   GET
/static   StaticR Static files
""")  #55 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('SiteRoute'))  #56 (line in Coconut source)
class _coconut_union_SiteRoute(_coconut.union_base):  #56 (line in Coconut source)
    __slots__ = ()  #56 (line in Coconut source)
    if TYPE_CHECKING:  #56 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HomeR], _coconut.typing.Type[StaticR]], ...]]'  #56 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SiteRoute]]'  #56 (line in Coconut source)
    else:  #56 (line in Coconut source)
        _coconut_union_variants = ('HomeR', 'StaticR')  #56 (line in Coconut source)
class HomeR(_coconut_union_SiteRoute, _coconut.collections.namedtuple("HomeR", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class StaticR(_coconut_union_SiteRoute, _coconut.NamedTuple("StaticR", [("route", 'StaticRoute')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('route',)  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        route: StaticRoute  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #58 (line in Coconut source)


if TYPE_CHECKING:  #56 (line in Coconut source)
    SiteRoute: _coconut.typing.TypeAlias = HomeR | StaticR  #56 (line in Coconut source)
else:  #56 (line in Coconut source)
    _coconut_union_SiteRoute.__union_variants__ = (HomeR, StaticR)  #56 (line in Coconut source)
    _coconut_union_SiteRoute.__union__ = _coconut_union_SiteRoute  #56 (line in Coconut source)
    SiteRoute = _coconut_union_SiteRoute  #56 (line in Coconut source)

@mkYesodDispatch(SiteRoute, globals())  #61 (line in Coconut source)
class Site(_coconut.NamedTuple("Site", [("files", 'T.Any'), ("widget", 'T.Any')]), Plain):  #62 (line in Coconut source)
    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('files', 'widget')  #62 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        files: T.Any  #62 (line in Coconut source)
        widget: T.Any  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (files, widget,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #62 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #62 (line in Coconut source)
        __iter_getitem__ = None  #62 (line in Coconut source)
    def __new__(cls, files: T.Any=None, widget: T.Any=None):  #62 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (files, widget))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #62 (line in Coconut source)
        _field_defaults = {"files": __new__.__defaults__[0], "widget": __new__.__defaults__[1]}  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('files', 'widget'))  #62 (line in Coconut source)


getHomeR: HandlerFor[T.Any, Html] = getYesod.__bind__(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.widget) if TYPE_CHECKING else _coconut.operator.attrgetter("widget")), (defaultLayout, 0, False)))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


# Files:


def test_lists_of_files(folder: str) -> None:  #71 (line in Coconut source)
    assert unIO(getFileListPieces(folder)) == [  #72 (line in Coconut source)
        ["Upper.txt",], ["foo",], ["bar", "baz-1.js"], ["css", "a.css"], ["css", "b.css"]]  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists_of_files)  #71 (line in Coconut source)


def test_routes_of_files(folder: str) -> None:  #77 (line in Coconut source)
    files = staticFiles(folder)  #78 (line in Coconut source)
    assert files.foo == StaticRoute(["foo",], [("etag", base64md5(b"Bar\n")),])  #79 (line in Coconut source)
    assert files.bar_baz_1_js.pieces == ["bar", "baz-1.js"]  #80 (line in Coconut source)
    assert files._Upper_txt.pieces == ["Upper.txt",]  #81 (line in Coconut source)
    assert sorted(files.routes) == [  #82 (line in Coconut source)
        "_Upper_txt",  #83 (line in Coconut source)
        "bar_baz_1_js",  #84 (line in Coconut source)
        "css_a_css",  #85 (line in Coconut source)
        "css_b_css",  #86 (line in Coconut source)
        "foo"]  #87 (line in Coconut source)
    assert "foo" in dir(files)  #89 (line in Coconut source)
    assert "called nothing" in str(raised(lambda: files.nothing))  #90 (line in Coconut source)
    assert publicFiles(folder).foo == StaticRoute(["foo",], [])  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes_of_files)  #77 (line in Coconut source)


def test_routes_of_some_files(folder: str) -> None:  #94 (line in Coconut source)
    some = staticFilesList(folder, ["foo", "css/a.css"])  #95 (line in Coconut source)
    assert sorted(some.routes) == ["css_a_css", "foo"]  #96 (line in Coconut source)
    renames = _coconut_frozendict({"js/baz.js": "bar/baz-1.js"})  #97 (line in Coconut source)
    renamed = staticFilesMap(folder, renames)  #98 (line in Coconut source)
    assert renamed.routes == _coconut_frozendict({"js_baz_js": staticFiles(folder).bar_baz_1_js})  #99 (line in Coconut source)
    merged = staticFilesMergeMap(folder, renames)  #100 (line in Coconut source)
    assert sorted(merged.routes) == [  #101 (line in Coconut source)
        "_Upper_txt",  #102 (line in Coconut source)
        "css_a_css",  #103 (line in Coconut source)
        "css_b_css",  #104 (line in Coconut source)
        "foo",  #105 (line in Coconut source)
        "js_baz_js"]  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes_of_some_files)  #94 (line in Coconut source)


def test_hashes() -> None:  #110 (line in Coconut source)
    assert base64md5(b"") == "1B2M2Y8A"  #111 (line in Coconut source)
    assert (len)(base64md5(b"\xfb")) == 8  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hashes)  #110 (line in Coconut source)


def test_routes() -> None:  #115 (line in Coconut source)
    route = StaticR(StaticRoute(["a", "b"], [("etag", "x"),]))  #116 (line in Coconut source)
    assert renderRoute(route) == (["static", "a", "b"], [("etag", "x"),])  #117 (line in Coconut source)
    assert parseRoute(SiteRoute, renderRoute(route)) == Just(route)  #118 (line in Coconut source)


# The subsite:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes)  #115 (line in Coconut source)


def _get_twice(site: T.Any, path: str) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #124 (line in Coconut source)
    """A file, and what there is to say about it when the browser has it already."""  #125 (line in Coconut source)
    first = get(site, path)  #126 (line in Coconut source)
    etag = (b"" if (__coconut_none_coalesce_0__ := header_of("ETag", first)) is None else __coconut_none_coalesce_0__)  #127 (line in Coconut source)
    return (first, get(site, path, headers={"If-None-Match": etag}))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_twice)  #124 (line in Coconut source)


@pytest.mark.parametrize("make", [static, staticDevel, _coconut_base_compose(embed, (IO.__pure__, 0, False))])  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
def test_serving_files(folder: str, make: _coconut.typing.Callable[[str], IO[Static]]) -> None:  #132 (line in Coconut source)
    site = Site(unIO(make(folder)))  #133 (line in Coconut source)
    first, again = _get_twice(site, "/static/foo")  #134 (line in Coconut source)
    assert (first.simpleStatus.statusCode, first.simpleBody) == (200, b"Bar\n")  #135 (line in Coconut source)
    assert again.simpleStatus.statusCode == 304, TYPE_CHECKING or _coconut_assert_msg('again.simpleStatus.statusCode == 304', 'again.simpleStatus.statusCode', again.simpleStatus.statusCode)  #136 (line in Coconut source)
    css = get(site, "/static/css/b.css")  #137 (line in Coconut source)
    assert header_of("Content-Type", css) == b"text/css"  #138 (line in Coconut source)
    assert get(site, "/static/none").simpleStatus.statusCode == 404  #139 (line in Coconut source)
    assert get(site, "/static/.hidden").simpleStatus.statusCode in (403, 404)  #140 (line in Coconut source)



def test_files_that_change(folder: str) -> None:  #143 (line in Coconut source)
    def etags(make: _coconut.typing.Callable[[str], IO[Static]]) -> _coconut.typing.Sequence[(_coconut.typing.Optional[bytes])]:  #144 (line in Coconut source)
        site = Site(unIO(make(folder)))  #145 (line in Coconut source)
        path = _os.path.join(folder, "foo")  #146 (line in Coconut source)
        _os.utime(path, (1000, 1000))  #147 (line in Coconut source)
        before = header_of("ETag", get(site, "/static/foo"))  #148 (line in Coconut source)
        _os.utime(path, (2000, 2000))  #149 (line in Coconut source)
        return [before, header_of("ETag", get(site, "/static/foo"))]  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(etags, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "IO": lambda: IO, "Static": lambda: Static, "bytes": lambda: bytes})  #144 (line in Coconut source)


    contents = b"Bar\n"  #152 (line in Coconut source)
    tag = f'"{base64md5(contents)}"'.encode()  #153 (line in Coconut source)
    assert etags(static) == [tag, tag]  #154 (line in Coconut source)
    assert etags(staticDevel) == [tag, None]  #155 (line in Coconut source)


# Combining them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files_that_change)  #143 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _page_with(widget: T.Any) -> str:  #161 (line in Coconut source)
    return _coconut_tail_call_of(get(Site(widget=widget), "/").simpleBody.decode)()  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page_with)  #161 (line in Coconut source)


def _combined(folder: str, name: str) -> bytes:  #164 (line in Coconut source)
    with open(_os.path.join(folder, "combined", name), "rb") as file:  #165 (line in Coconut source)
        return file.read()  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_combined)  #164 (line in Coconut source)


def test_combining_stylesheets(folder: str) -> None:  #169 (line in Coconut source)
    settings = CombineSettings(  #170 (line in Coconut source)
        csStaticDir=folder,  #171 (line in Coconut source)
        csCssPostProcess=lambda paths, css: IO.__pure__(css + f"/*{len(paths)}*/".encode()))  #172 (line in Coconut source)
    files = staticFiles(folder)  #174 (line in Coconut source)
    both = [files.css_a_css, files.css_b_css]  #175 (line in Coconut source)
    contents = b"p {background: url('../p.png')}b {color: red}/*2*/"  #176 (line in Coconut source)
    name = base64md5(contents) + ".css"  #177 (line in Coconut source)
    page = _page_with(combineStylesheets_(False, settings, StaticR, both))  #178 (line in Coconut source)
    assert f'<link rel="stylesheet" href="/static/combined/{name}">' in page, TYPE_CHECKING or _coconut_assert_msg('f\'<link rel="stylesheet" href="/static/combined/{name}">\' in page', 'page', page)  #179 (line in Coconut source)
    assert _combined(folder, name) == contents  #180 (line in Coconut source)
    separately = _page_with(combineStylesheets_(True, settings, StaticR, both))  #181 (line in Coconut source)
    assert separately.count('rel="stylesheet"') == 2  #182 (line in Coconut source)
    assert "combined" not in separately, TYPE_CHECKING or _coconut_assert_msg('"combined" not in separately', 'separately', separately)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combining_stylesheets)  #169 (line in Coconut source)


def test_combining_scripts(folder: str) -> None:  #186 (line in Coconut source)
    settings = CombineSettings(  #187 (line in Coconut source)
        csStaticDir=folder,  #188 (line in Coconut source)
        csJsPreProcess=lambda js: IO.__pure__(js.replace("1", "2")),  #189 (line in Coconut source)
        csCombinedFolder="made/here")  #190 (line in Coconut source)
    scripts = [staticFiles(folder).bar_baz_1_js,] * 2  #192 (line in Coconut source)
    name = base64md5(b"2;2;") + ".js"  #193 (line in Coconut source)
    page = _page_with(combineScripts_(False, settings, StaticR, scripts))  #194 (line in Coconut source)
    assert f'<script src="/static/made/here/{name}">' in page, TYPE_CHECKING or _coconut_assert_msg('f\'<script src="/static/made/here/{name}">\' in page', 'page', page)  #195 (line in Coconut source)
    assert def_(CombineSettings).csCombinedFolder == "combined"  #196 (line in Coconut source)


# Embedded ones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combining_scripts)  #186 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def _extra(pieces: _coconut.typing.Sequence[str]) -> IO[T.Any]:  #202 (line in Coconut source)
    _coconut_case_match_to_0 = [*pieces,]  #203 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #204 (line in Coconut source)
    if not TYPE_CHECKING:  #204 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #204 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #204 (line in Coconut source)
        if TYPE_CHECKING:  #204 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #204 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #204 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "dev1"):  #204 (line in Coconut source)
            _coconut_case_match_check_0 = True  #204 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #204 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["dev1"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #204 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #204 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Just((b"mime", b"dev1 content")))  #204 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #205 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "dir") and (_coconut_case_match_to_0[1] == "dev2"):  #205 (line in Coconut source)
                _coconut_case_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #205 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["dir", "dev2"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(Just((b"mime2", b"dev2 content")))  #205 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(nothing)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extra)  #202 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _entry(name: str, location: str, mime_type: bytes, **more: T.Any) -> Entry:  #209 (line in Coconut source)
    return _coconut_tail_call_of(Entry)(  #210 (line in Coconut source)
        Just(name) if name else nothing,  #211 (line in Coconut source)
        location,  #212 (line in Coconut source)
        mime_type,  #213 (line in Coconut source)
        IO.__pure__(f"{location} production".encode()),  #214 (line in Coconut source)
        IO.__pure__(f"{location} devel".encode()),  #215 (line in Coconut source)
        **more)  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #209 (line in Coconut source)


ENTRIES: Generator = IO.__pure__([  #220 (line in Coconut source)
    _entry("e1", "e1", b"text/plain"),  #221 (line in Coconut source)
    _entry("e2", "dir/e2", b"abcdef"),  #222 (line in Coconut source)
    _entry("", "xxxx/e3", b"yyy"),  #223 (line in Coconut source)
    _entry("e4", "e4", b"text/plain", ebDevelExtraFiles=Just(_extra))])  #224 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)


@mkYesodData("""
/         MyHomeR   GET
/static   MyStaticR EmbeddedStatic getStatic
""")  #231 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('MyRoute'))  #232 (line in Coconut source)
class _coconut_union_MyRoute(_coconut.union_base):  #232 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[MyHomeR], _coconut.typing.Type[MyStaticR]], ...]]'  #232 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MyRoute]]'  #232 (line in Coconut source)
    else:  #232 (line in Coconut source)
        _coconut_union_variants = ('MyHomeR', 'MyStaticR')  #232 (line in Coconut source)
class MyHomeR(_coconut_union_MyRoute, _coconut.collections.namedtuple("MyHomeR", ()), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ()  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)

class MyStaticR(_coconut_union_MyRoute, _coconut.NamedTuple("MyStaticR", [("route", 'EmbeddedStaticRoute')]), _coconut.union_variant):  #234 (line in Coconut source)
    __slots__ = ()  #234 (line in Coconut source)
    _coconut_is_data = True  #234 (line in Coconut source)
    __match_args__ = ('route',)  #234 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #234 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #234 (line in Coconut source)
    def __eq__(self, other):  #234 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #234 (line in Coconut source)
    def __hash__(self):  #234 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #234 (line in Coconut source)
    if not TYPE_CHECKING:  #234 (line in Coconut source)
        route: EmbeddedStaticRoute  #234 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #234 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #234 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #234 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #234 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #234 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (route,) = _coconut.data_field_getters(1)  #234 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #234 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('route',))  #234 (line in Coconut source)


if TYPE_CHECKING:  #232 (line in Coconut source)
    MyRoute: _coconut.typing.TypeAlias = MyHomeR | MyStaticR  #232 (line in Coconut source)
else:  #232 (line in Coconut source)
    _coconut_union_MyRoute.__union_variants__ = (MyHomeR, MyStaticR)  #232 (line in Coconut source)
    _coconut_union_MyRoute.__union__ = _coconut_union_MyRoute  #232 (line in Coconut source)
    MyRoute = _coconut_union_MyRoute  #232 (line in Coconut source)

@mkYesodDispatch(MyRoute, globals())  #237 (line in Coconut source)
class MyApp(_coconut.NamedTuple("MyApp", [("getStatic", 'EmbeddedStatic')]), Plain):  #238 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    _coconut_is_data = True  #238 (line in Coconut source)
    __match_args__ = ('getStatic',)  #238 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #238 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #238 (line in Coconut source)
    def __eq__(self, other):  #238 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #238 (line in Coconut source)
    def __hash__(self):  #238 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #238 (line in Coconut source)
    if not TYPE_CHECKING:  #238 (line in Coconut source)
        getStatic: EmbeddedStatic  #238 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #238 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #238 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #238 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #238 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #238 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getStatic,) = _coconut.data_field_getters(1)  #238 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #238 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #238 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #238 (line in Coconut source)
        __iter_getitem__ = None  #238 (line in Coconut source)

    @_coconut_tco  #239 (line in Coconut source)
    def __addStaticContent__(  #239 (line in Coconut source)
        self,  #240 (line in Coconut source)
        extension: str,  #241 (line in Coconut source)
        mime_type: str,  #242 (line in Coconut source)
        content: bytes  #243 (line in Coconut source)
        ) -> T.Any:  #244 (line in Coconut source)
        return _coconut_tail_call_of(embedStaticContent(((lambda _coconut_obj: _coconut_obj.getStatic) if TYPE_CHECKING else _coconut.operator.attrgetter("getStatic")), MyStaticR, lambda js: Right(js + b"//small")))(  #245 (line in Coconut source)
            extension, mime_type, content)  #246 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getStatic',))  #245 (line in Coconut source)

getMyHomeR: HandlerFor[T.Any, Html] = defaultLayout(  #250 (line in Coconut source)
    toWidget(julius('console.log("Hello World");')))  #251 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #250 (line in Coconut source)


@pytest.mark.parametrize("development", [False, True])  #255 (line in Coconut source)
@_coconut_lazy_annotated  #256 (line in Coconut source)
def test_embedded_entries(development: bool) -> None:  #256 (line in Coconut source)
    site = MyApp(mkEmbeddedStatic(development, [ENTRIES,]))  #257 (line in Coconut source)
    files = site.getStatic.files  #258 (line in Coconut source)
    kind = "devel" if development else "production"  #259 (line in Coconut source)
    assert sorted(files.routes) == ["e1", "e2", "e4"]  #260 (line in Coconut source)
    assert files.e2 == EmbeddedResourceR(  #261 (line in Coconut source)
        ["dir", "e2"], [] if development else [("etag", base64md5(b"dir/e2 production")),])  #262 (line in Coconut source)

    def shown(path: str) -> T.Any:  #265 (line in Coconut source)
        """A file, which is the same if it's asked for again."""  #266 (line in Coconut source)
        first, again = _get_twice(site, path)  #267 (line in Coconut source)
        assert first.simpleStatus.statusCode == 200, TYPE_CHECKING or _coconut_assert_msg('first.simpleStatus.statusCode == 200', 'first.simpleStatus.statusCode', first.simpleStatus.statusCode)  #268 (line in Coconut source)
        assert again.simpleStatus.statusCode == 304, TYPE_CHECKING or _coconut_assert_msg('again.simpleStatus.statusCode == 304', 'again.simpleStatus.statusCode', again.simpleStatus.statusCode)  #269 (line in Coconut source)
        assert (header_of("Cache-Control", first) is None) == development  #270 (line in Coconut source)
        return (header_of("Content-Type", first), first.simpleBody.decode())  #271 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"str": lambda: str, "T": lambda: T})  #265 (line in Coconut source)


    assert shown("/static/res/e1") == (b"text/plain", f"e1 {kind}")  #273 (line in Coconut source)
    assert shown("/static/res/dir/e2") == (b"abcdef", f"dir/e2 {kind}")  #274 (line in Coconut source)
    assert shown("/static/res/xxxx/e3") == (b"yyy", f"xxxx/e3 {kind}")  #275 (line in Coconut source)
    extra = get(site, "/static/res/dev1")  #276 (line in Coconut source)
    if development:  #277 (line in Coconut source)
        assert shown("/static/res/dev1") == (b"mime", "dev1 content")  #278 (line in Coconut source)
        assert shown("/static/res/dir/dev2") == (b"mime2", "dev2 content")  #279 (line in Coconut source)
    else:  #280 (line in Coconut source)
        assert extra.simpleStatus.statusCode == 404, TYPE_CHECKING or _coconut_assert_msg('extra.simpleStatus.statusCode == 404', 'extra.simpleStatus.statusCode', extra.simpleStatus.statusCode)  #281 (line in Coconut source)
    for_none = ["/static/res/none", "/static/none", "/static/widget/none", "/static"]  #282 (line in Coconut source)
    statuses = [get(site, path).simpleStatus.statusCode for path in for_none]  #283 (line in Coconut source)
    assert statuses == [404,] * 4  #284 (line in Coconut source)



def test_embedded_content_of_pages() -> None:  #287 (line in Coconut source)
    site = MyApp(mkEmbeddedStatic(False, []))  #288 (line in Coconut source)
    page = get(site, "/").simpleBody.decode()  #289 (line in Coconut source)
    src = page.partition('<script src="')[2].partition('"')[0]  #290 (line in Coconut source)
    assert "Hello World" not in page, TYPE_CHECKING or _coconut_assert_msg('"Hello World" not in page', 'page', page)  #291 (line in Coconut source)
    script = get(site, src)  #292 (line in Coconut source)
    assert src.startswith("/static/widget/")  #293 (line in Coconut source)
    assert script.simpleBody == b'console.log("Hello World");//small', TYPE_CHECKING or _coconut_assert_msg('script.simpleBody == b\'console.log("Hello World");//small\'', 'script.simpleBody', script.simpleBody)  #294 (line in Coconut source)
    assert header_of("Content-Type", script) in (  #295 (line in Coconut source)
        b"text/javascript",  #296 (line in Coconut source)
        b"application/javascript")  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embedded_content_of_pages)  #287 (line in Coconut source)


def test_embedded_routes() -> None:  #301 (line in Coconut source)
    routes = [  #302 (line in Coconut source)
        MyStaticR(embeddedResourceR(["a",], [("b", "c"),])),  #303 (line in Coconut source)
        MyStaticR(EmbeddedWidgetR("w"))]  #304 (line in Coconut source)
    paths = list(map(renderRoute, routes))  #306 (line in Coconut source)
    assert paths == [  #307 (line in Coconut source)
        (["static", "res", "a"], [("b", "c"),]), (["static", "widget", "w"], [])]  #308 (line in Coconut source)
    assert list(map(_coconut_partial(parseRoute, MyRoute), paths)) == list(map(Just, routes))  #310 (line in Coconut source)
    assert parseRoute(MyRoute, (["static", "x"], [])) == nothing  #311 (line in Coconut source)


# Generators:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embedded_routes)  #301 (line in Coconut source)


def _made(generator: Generator) -> T.Any:  #317 (line in Coconut source)
    return [(e.ebName.x, e.ebLocation, unIO(e.ebProductionContent), unIO(e.ebDevelReload))  #318 (line in Coconut source)
        for e in T.cast(T.Any, unIO(generator))]  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made)  #317 (line in Coconut source)


def test_embedding_files(folder: str) -> None:  #323 (line in Coconut source)
    path = _os.path.join(folder, "foo")  #324 (line in Coconut source)
    assert _made(embedFileAt("abc.txt", path)) == [  #325 (line in Coconut source)
        ("abc_txt", "abc.txt", b"Bar\n", b"Bar\n"),]  #326 (line in Coconut source)
    assert unIO(embedFile(path))[0].ebLocation == path  #328 (line in Coconut source)
    names = [  #329 (line in Coconut source)
        "__hidden",  #330 (line in Coconut source)
        "_Upper_txt",  #331 (line in Coconut source)
        "bar_baz_1_js",  #332 (line in Coconut source)
        "css_a_css",  #333 (line in Coconut source)
        "css_b_css",  #334 (line in Coconut source)
        "foo",  #335 (line in Coconut source)
        "tmp_ignored"]  #336 (line in Coconut source)
    assert [name for name, _, _, _ in _made(embedDir(folder))] == names  #338 (line in Coconut source)
    inside = _made(embedDirAt("x/y", _os.path.join(folder, "css")))  #339 (line in Coconut source)
    assert [place for _, place, _, _ in inside] == ["x/y/a.css", "x/y/b.css"]  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embedding_files)  #323 (line in Coconut source)


def test_joining_files(folder: str, capsys: pytest.CaptureFixture[str]) -> None:  #343 (line in Coconut source)
    paths = [_os.path.join(folder, name) for name in ("foo", "Upper.txt")]  #344 (line in Coconut source)
    assert _made(concatFiles("out.txt", paths)) == [  #345 (line in Coconut source)
        ("out_txt", "out.txt", b"Bar\nupper", b"Bar\nupper"),]  #346 (line in Coconut source)
    assert capsys.readouterr().out == "Creating out.txt\n"  #348 (line in Coconut source)
    more = concatFilesWith("o.txt", lambda contents: IO.__pure__(contents + b"!"), paths)  #349 (line in Coconut source)
    assert _made(more)[0][2:] == (b"Bar\nupper!", b"Bar\nupper")  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_joining_files)  #343 (line in Coconut source)


def test_programs_that_compress() -> None:  #353 (line in Coconut source)
    code = "import sys; print(sys.stdin.read().upper())"  #354 (line in Coconut source)
    upper = _coconut_partial(compressTool, _sys.executable, ["-c", code])  #355 (line in Coconut source)
    fails = lambda _: throwIO(ErrorCall("An expected error"))  #356 (line in Coconut source)
    assert unIO(upper(b"abc")).strip() == b"ABC"  #357 (line in Coconut source)
    assert (  #358 (line in Coconut source)
        unIO(tryCompressTools([fails, lambda _: IO.__pure__(b"foo"), fails], b"x")) == b"foo")  #359 (line in Coconut source)
    assert unIO(tryCompressTools([fails,], b"abc")) == b"abc"  #361 (line in Coconut source)
    missing = raised(lambda: unIO(compressTool("no-such-program", [], b"")))  #362 (line in Coconut source)
    assert "Unable to find" in str(missing)  #363 (line in Coconut source)
    failed = compressTool(_sys.executable, ["-c", "raise SystemExit(1)"], b"")  #364 (line in Coconut source)
    assert "compression failed" in str(raised(lambda: unIO(failed)))  #365 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_programs_that_compress)  #353 (line in Coconut source)
