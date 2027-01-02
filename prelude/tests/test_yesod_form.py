#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2525de78

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_yesod_form.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Yesod.Form."""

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


import re as _re  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
from urllib.parse import urlencode  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.deriving import Bounded  #10 (line in Coconut source)
from prelude.base.deriving import Enum  #10 (line in Coconut source)
from prelude.base.deriving import deriving  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #13 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #13 (line in Coconut source)
from prelude.base.show import show  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #16 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #20 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #21 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #21 (line in Coconut source)
from prelude.tests.yesod_helpers import FORM  #22 (line in Coconut source)
from prelude.tests.yesod_helpers import Plain  #22 (line in Coconut source)
from prelude.tests.yesod_helpers import answers  #22 (line in Coconut source)
from prelude.tests.yesod_helpers import body_of  #22 (line in Coconut source)
from prelude.tests.yesod_helpers import get  #22 (line in Coconut source)
from prelude.tests.yesod_helpers import request  #22 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #23 (line in Coconut source)
from prelude.util import curried  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core")  # NOQA (used by the sites)  #25 (line in Coconut source)
from prelude.Yesod.Core import *  # NOQA (used by the sites)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (used by the sites)  #25 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #26 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form")  # NOQA (all of it is tested)  #27 (line in Coconut source)
from prelude.Yesod.Form import *  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #27 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form.Bootstrap3")  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Yesod.Form.Bootstrap3 import *  # NOQA (all of it is tested)  #28 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #28 (line in Coconut source)
from prelude.Yesod.Form.I18n.German import germanFormMessage  #29 (line in Coconut source)
_coconut_star_import_3 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form.Jquery")  # NOQA (all of it is tested)  #30 (line in Coconut source)
from prelude.Yesod.Form.Jquery import *  # NOQA (all of it is tested)  #30 (line in Coconut source)
_coconut_star_import_3.finish()  # NOQA (all of it is tested)  #30 (line in Coconut source)
_coconut_star_import_4 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form.MassInput")  # NOQA (all of it is tested)  #31 (line in Coconut source)
from prelude.Yesod.Form.MassInput import *  # NOQA (all of it is tested)  #31 (line in Coconut source)
_coconut_star_import_4.finish()  # NOQA (all of it is tested)  #31 (line in Coconut source)
_coconut_star_import_5 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form.Nic")  # NOQA (all of it is tested)  #32 (line in Coconut source)
from prelude.Yesod.Form.Nic import *  # NOQA (all of it is tested)  #32 (line in Coconut source)
_coconut_star_import_5.finish()  # NOQA (all of it is tested)  #32 (line in Coconut source)
_coconut_star_import_6 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form.Option")  # NOQA (all of it is tested)  #33 (line in Coconut source)
from prelude.Yesod.Form.Option import *  # NOQA (all of it is tested)  #33 (line in Coconut source)
_coconut_star_import_6.finish()  # NOQA (all of it is tested)  #33 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #36 (line in Coconut source)
    ("01:30:01", Right(TimeOfDay(1, 30, 1))),  #37 (line in Coconut source)
    ("1:30", Right(TimeOfDay(1, 30, 0))),  #38 (line in Coconut source)
    ("13:30", Right(TimeOfDay(13, 30, 0))),  #39 (line in Coconut source)
    ("1:30 PM", Right(TimeOfDay(13, 30, 0))),  #40 (line in Coconut source)
    ("12:30 PM", Right(TimeOfDay(12, 30, 0))),  #41 (line in Coconut source)
    ("12:30 am", Right(TimeOfDay(0, 30, 0))),  #42 (line in Coconut source)
    (" 1:30:05pm ", Right(TimeOfDay(13, 30, 5))),  #43 (line in Coconut source)
    ("13:30 PM", Left(MsgInvalidHour("13"))),  #44 (line in Coconut source)
    ("0:30 PM", Left(MsgInvalidHour("0"))),  #45 (line in Coconut source)
    ("24:00", Left(MsgInvalidHour("24"))),  #46 (line in Coconut source)
    ("1:60", Left(MsgInvalidMinute("60"))),  #47 (line in Coconut source)
    ("1:6", Left(MsgInvalidMinute("6"))),  #48 (line in Coconut source)
    ("1:00:61", Left(MsgInvalidSecond("61"))),  #49 (line in Coconut source)
    ("noon", Left(MsgInvalidTimeFormat())),  #50 (line in Coconut source)
    ("01:00:00AM", Right(TimeOfDay(1, 0, 0))),  #51 (line in Coconut source)
    ("1:00:64 am", Left(MsgInvalidSecond("64"))),  #52 (line in Coconut source)
    ("12:59:59am", Right(TimeOfDay(0, 59, 59))),  #53 (line in Coconut source)
    ("12:59:60pm", Left(MsgInvalidSecond("60"))),  #54 (line in Coconut source)
    ("12:7pm", Left(MsgInvalidMinute("7"))),  #55 (line in Coconut source)
    ("1:30 xm", Left(MsgInvalidTimeFormat()))])  #56 (line in Coconut source)
@_coconut_lazy_annotated  #58 (line in Coconut source)
def test_times(text: str, expected: T.Any) -> None:  #58 (line in Coconut source)
    assert parseTime(text) == expected  #59 (line in Coconut source)



def test_dates() -> None:  #62 (line in Coconut source)
    day = Right(fromGregorian(2020, 2, 29))  #63 (line in Coconut source)
    assert parseDate("2020-02-29") == parseDate("2020/02/29") == day  #64 (line in Coconut source)
    assert parseDate("2021-02-29") == parseDate("x") == Left(MsgInvalidDay())  #65 (line in Coconut source)


# A site for the tests, whose only page is for a form that they give it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dates)  #62 (line in Coconut source)


@mkYesodData("/ HomeR GET POST")  #71 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('AppRoute'))  #72 (line in Coconut source)
class _coconut_union_AppRoute(_coconut.union_base):  #72 (line in Coconut source)
    __slots__ = ()  #72 (line in Coconut source)
    if TYPE_CHECKING:  #72 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[HomeR], ...]]'  #72 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AppRoute]]'  #72 (line in Coconut source)
    else:  #72 (line in Coconut source)
        _coconut_union_variants = ('HomeR',)  #72 (line in Coconut source)
class HomeR(_coconut_union_AppRoute, _coconut.collections.namedtuple("HomeR", ()), _coconut.union_variant):  #73 (line in Coconut source)
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ()  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)



if TYPE_CHECKING:  #72 (line in Coconut source)
    AppRoute: _coconut.typing.TypeAlias = HomeR  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    _coconut_union_AppRoute.__union_variants__ = (HomeR,)  #72 (line in Coconut source)
    _coconut_union_AppRoute.__union__ = _coconut_union_AppRoute  #72 (line in Coconut source)
    AppRoute = _coconut_union_AppRoute  #72 (line in Coconut source)

@mkYesodDispatch(AppRoute, globals())  #76 (line in Coconut source)
class App(_coconut.NamedTuple("App", [("form", 'T.Any')]), Plain, YesodJquery, YesodNic):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('form',)  #77 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        form: T.Any  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (form,) = _coconut.data_field_getters(1)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #77 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #77 (line in Coconut source)
        __iter_getitem__ = None  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('form',))  #77 (line in Coconut source)


@mkYesodDispatch(AppRoute, globals())  #80 (line in Coconut source)
class TokenApp(_coconut.NamedTuple("TokenApp", [("form", 'T.Any')]), Yesod):  #81 (line in Coconut source)
    """App, with sessions."""  #82 (line in Coconut source)

    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('form',)  #81 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        form: T.Any  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (form,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #81 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #81 (line in Coconut source)
        __iter_getitem__ = None  #81 (line in Coconut source)

    @_coconut_tco  #84 (line in Coconut source)
    def __makeSessionBackend__(self) -> IO[Maybe[SessionBackend]]:  #84 (line in Coconut source)
        return _coconut_tail_call_of(envClientSessionBackend(10, "YESOD_FORM_TEST_KEY").__fmap__)(Just)  #85 (line in Coconut source)


    @_coconut_tco  #87 (line in Coconut source)
    def __shouldLogIO__(self, source: str, level: LogLevel) -> IO[T.Any]:  #87 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(False)  #88 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('form',))  #88 (line in Coconut source)

@pytest.fixture(autouse=True)  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
def session_key(monkeypatch: pytest.MonkeyPatch) -> None:  #92 (line in Coconut source)
    monkeypatch.setenv("YESOD_FORM_TEST_KEY", encode(bytes(range(96))).decode())  #93 (line in Coconut source)



def _shown(result: FormResult[T.Any]) -> str:  #96 (line in Coconut source)
    _coconut_case_match_to_0 = result  #97 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
    if TYPE_CHECKING:  #98 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #98 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #98 (line in Coconut source)
        x = _coconut.unmatched  #98 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess)):  #98 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #98 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #98 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #98 (line in Coconut source)
            _coconut_case_match_check_0 = True  #98 (line in Coconut source)
    if _coconut_case_match_check_0:  #98 (line in Coconut source)
        x = _coconut_match_set_name_x  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #98 (line in Coconut source)
        return "OK " + show(x)  #98 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #99 (line in Coconut source)
        if TYPE_CHECKING:  #99 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #99 (line in Coconut source)
            _coconut_match_set_name_errors = _coconut.unmatched  #99 (line in Coconut source)
            errors = _coconut.unmatched  #99 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FormFailure if TYPE_CHECKING or _coconut_type(FormFailure) is _coconut_type else _coconut_checkable(FormFailure)):  #99 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, FormFailure, 'FormFailure', 1)  # type: _coconut_matched_fields  #99 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #99 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_match_temp_1[0]  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)
        if _coconut_case_match_check_0:  #99 (line in Coconut source)
            errors = _coconut_match_set_name_errors  #99 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
            return "BAD " + "; ".join(errors)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #100 (line in Coconut source)
        if TYPE_CHECKING:  #100 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #100 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FormMissing if TYPE_CHECKING or _coconut_type(FormMissing) is _coconut_type else _coconut_checkable(FormMissing)):  #100 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, FormMissing, 'FormMissing', 0)  # type: _coconut_matched_fields  #100 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #100 (line in Coconut source)
                _coconut_case_match_check_0 = True  #100 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #100 (line in Coconut source)
            return "NONE"  #100 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING:  #97 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FormSuccess, 1)[0] or FormSuccess) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FormFailure, 1)[0] or FormFailure) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FormMissing, 0)[0] or FormMissing):  #97 (line in Coconut source)
                _coconut.match_already_handled()  #97 (line in Coconut source)
            else:  #97 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #97 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #97 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_0)  #97 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #96 (line in Coconut source)


@do  #103 (line in Coconut source)
@_coconut_lazy_annotated  #104 (line in Coconut source)
async def _answer() -> HandlerFor[App, TypedContent]:  #104 (line in Coconut source)
    run, form = (await getYesod).form  #105 (line in Coconut source)
    (result, widget), enctype = await run(form)  #106 (line in Coconut source)
    page = await widgetToPageContent(widget)  #107 (line in Coconut source)
    body = await withUrlRenderer(page.pageBody)  #108 (line in Coconut source)
    head = await withUrlRenderer(page.pageHead)  #109 (line in Coconut source)
    return HandlerFor.__pure__(toTypedContent(  #110 (line in Coconut source)
        f"{_shown(result)}|{enctype}|{renderHtml(head)}|{renderHtml(body)}"))  #111 (line in Coconut source)



getHomeR = postHomeR = _answer  #115 (line in Coconut source)


def _post(form: T.Any, run: T.Any=runFormPostNoToken, **values: T.Any) -> (_coconut.typing.Tuple[str, str]):  #118 (line in Coconut source)
    """The result of sending values to a form, and the HTML of its page's body."""  #119 (line in Coconut source)
    found = body_of(  #120 (line in Coconut source)
        App((run, form)),  #121 (line in Coconut source)
        "/",  #122 (line in Coconut source)
        method=b"POST",  #123 (line in Coconut source)
        headers=FORM,  #124 (line in Coconut source)
        body=urlencode(values, doseq=True).encode())  #125 (line in Coconut source)
    return found.split("|")[0], found.split("|", 3)[3]  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_post)  #118 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def _divs(form: AForm[T.Any, T.Any], **values: T.Any) -> (_coconut.typing.Tuple[str, str]):  #130 (line in Coconut source)
    return _coconut_tail_call_of(_post)(_coconut_partial(renderDivs, form), **values)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divs)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _page(form: T.Any, run: T.Any=runFormPost) -> _coconut.typing.Sequence[str]:  #134 (line in Coconut source)
    return _coconut_tail_call_of(body_of(App((run, form)), "/").split)("|", 3)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_page)  #134 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def one(field: Field[T.Any, _coconut_typevar_A_0], default: Maybe[_coconut_typevar_A_0]=nothing) -> AForm[T.Any, _coconut_typevar_A_0]:  #138 (line in Coconut source)
    return _coconut_tail_call_of(areq)(field, FieldSettings("L", fsId=Just("i"), fsName=Just("n")), default)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(one)  #138 (line in Coconut source)


def html_of(field: Field[T.Any, T.Any], default: Maybe[T.Any]=nothing) -> str:  #142 (line in Coconut source)
    """Just the field, as it is in an empty form."""  #143 (line in Coconut source)
    page = _page(_coconut_partial(renderDivsNoLabels, one(field, default)), runFormPostNoToken)  #144 (line in Coconut source)
    return page[3].partition('<div class="required ">')[2].rpartition("</div>")[0]  #145 (line in Coconut source)


# Kinds of fields:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html_of)  #142 (line in Coconut source)


@pytest.mark.parametrize("field, sent, expected", [  #151 (line in Coconut source)
    (textField, "a <b>", 'OK "a <b>"'),  #152 (line in Coconut source)
    (textField, "", "BAD Value is required"),  #153 (line in Coconut source)
    (intField, "-42", "OK -42"),  #154 (line in Coconut source)
    (intField, "4x", "BAD Invalid integer: 4x"),  #155 (line in Coconut source)
    (doubleField, "1.5", "OK 1.5"),  #156 (line in Coconut source)
    (doubleField, ".5", "OK 0.5"),  #157 (line in Coconut source)
    (doubleField, " -.5e1", "OK -5.0"),  #158 (line in Coconut source)
    (doubleField, "1.", "BAD Invalid number: 1."),  #159 (line in Coconut source)
    (doubleField, "nan", "BAD Invalid number: nan"),  #160 (line in Coconut source)
    (dayField, "2020/01/02", "OK 2020-01-02"),  #161 (line in Coconut source)
    (dayField, "x", "BAD Invalid day, must be in YYYY-MM-DD format"),  #162 (line in Coconut source)
    (timeField, "1:02", "OK 01:02:00"),  #163 (line in Coconut source)
    (timeField, "1:0", "BAD Invalid minute: 0"),  #164 (line in Coconut source)
    (datetimeLocalField, "2020-01-02T03:04", "OK 2020-01-02 03:04:00"),  #165 (line in Coconut source)
    (datetimeLocalField, "2020-01-02 03:04:05", "OK 2020-01-02 03:04:05"),  #166 (line in Coconut source)
    (emailField, "a (x) @ b.com", 'OK "a@b.com"'),  #167 (line in Coconut source)
    (emailField, "a", "BAD Invalid e-mail address: a"),  #168 (line in Coconut source)
    (multiEmailField, "a@b.com, c@d.com", 'OK ["a@b.com","c@d.com"]'),  #169 (line in Coconut source)
    (urlField, "http://x.com/", 'OK "http://x.com/"'),  #170 (line in Coconut source)
    (urlField, "x.com", "BAD Invalid URL: x.com"),  #171 (line in Coconut source)
    (colorField, "#00ffAA", 'OK "#00ffAA"'),  #172 (line in Coconut source)
    (colorField, "red", "BAD Invalid color, must be in #rrggbb hexadecimal format: red"),  #173 (line in Coconut source)
    (hiddenField(int), "7", "OK 7"),  #174 (line in Coconut source)
    (hiddenField(int), "x", "BAD Value is required"),  #175 (line in Coconut source)
    (boolField, "yes", "OK True"),  #176 (line in Coconut source)
    (boolField, "no", "OK False"),  #177 (line in Coconut source)
    (boolField, "none", "BAD Value is required"),  #178 (line in Coconut source)
    (boolField, "maybe", "BAD Invalid boolean: maybe"),  #179 (line in Coconut source)
    (checkBoxField, "yes", "OK True"),  #180 (line in Coconut source)
    (checkBoxField, "what", "OK False"),  #181 (line in Coconut source)
    (jqueryDayField(), "2020-01-02", "OK 2020-01-02")])  #182 (line in Coconut source)
@_coconut_lazy_annotated  #184 (line in Coconut source)
def test_what_fields_read(field: Field[T.Any, T.Any], sent: str, expected: str) -> None:  #184 (line in Coconut source)
    assert _divs(one(field), n=sent)[0] == expected  #185 (line in Coconut source)



def test_fields_of_html() -> None:  #188 (line in Coconut source)
    form = one(htmlField).__fmap__(renderHtml)  #189 (line in Coconut source)
    assert (  #190 (line in Coconut source)
        _divs(form, n="<b onclick='x'>hi<script>evil()</script>")[0] == 'OK "<b>hi</b>"')  #191 (line in Coconut source)
    assert renderHtml(toHtml(Textarea("a<b\r\nc"))) == "a&lt;b<br>c"  #193 (line in Coconut source)
    assert _divs(one(textareaField), n="a\nb")[0] == 'OK Textarea "a\\nb"'  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fields_of_html)  #188 (line in Coconut source)


@pytest.mark.parametrize("field, default, expected", [  #197 (line in Coconut source)
    (textField, nothing, '<input id="i" name="n" type="text" required="" value="">'), (  #198 (line in Coconut source)
        textField,  #200 (line in Coconut source)
        Just('"q"'),  #201 (line in Coconut source)
        '<input id="i" name="n" type="text" required="" value="&quot;q&quot;">'), (  #202 (line in Coconut source)
        intField,  #205 (line in Coconut source)
        Just(3),  #206 (line in Coconut source)
        '<input id="i" name="n" type="number" step="1" required="" value="3">'), (  #207 (line in Coconut source)
        doubleField,  #210 (line in Coconut source)
        Just(0.5),  #211 (line in Coconut source)
        '<input id="i" name="n" type="number" step="any" required="" value="0.5">'), (  #212 (line in Coconut source)
        passwordField,  #215 (line in Coconut source)
        Just("secret"),  #216 (line in Coconut source)
        '<input id="i" name="n" type="password" required="">'), (  #217 (line in Coconut source)
        dayField,  #220 (line in Coconut source)
        Just(fromGregorian(2020, 1, 2)),  #221 (line in Coconut source)
        '<input id="i" name="n" type="date" required="" value="2020-01-02">'), (  #222 (line in Coconut source)
        timeField,  #225 (line in Coconut source)
        Just(TimeOfDay(1, 2, 3.5)),  #226 (line in Coconut source)
        '<input id="i" name="n" type="time" required="" value="01:02:03">'), (  #227 (line in Coconut source)
        timeFieldTypeText,  #230 (line in Coconut source)
        nothing,  #231 (line in Coconut source)
        '<input id="i" name="n" type="text" required="" value="">'), (  #232 (line in Coconut source)
        datetimeLocalField,  #235 (line in Coconut source)
        Just(LocalTime(fromGregorian(2020, 1, 2), TimeOfDay(3, 4, 5))),  #236 (line in Coconut source)
        '<input type="datetime-local" id="i" name="n" value="2020-01-02 03:04:05" required>'), (  #237 (line in Coconut source)
        textareaField,  #240 (line in Coconut source)
        Just(Textarea("a<")),  #241 (line in Coconut source)
        '<textarea id="i" name="n" required="">a&lt;</textarea>'), (  #242 (line in Coconut source)
        htmlField,  #245 (line in Coconut source)
        Just(toHtml("a<")),  #246 (line in Coconut source)
        '<textarea required="" id="i" name="n">a&amp;lt;</textarea>'),  #247 (line in Coconut source)
    (hiddenField(int), Just(3), '<input type="hidden" id="i" name="n" value="3">'), (  #249 (line in Coconut source)
        multiEmailField,  #251 (line in Coconut source)
        Just(["a@b", "c@d"]),  #252 (line in Coconut source)
        '<input id="i" name="n" type="email" multiple required="" value="a@b, c@d">'), (  #253 (line in Coconut source)
        colorField,  #256 (line in Coconut source)
        Just("#123456"),  #257 (line in Coconut source)
        '<input id="i" name="n" type="color" value="#123456">'), (  #258 (line in Coconut source)
        checkBoxField,  #261 (line in Coconut source)
        Just(True),  #262 (line in Coconut source)
        '<input id="i" type="checkbox" name="n" value="yes" checked>'),  #263 (line in Coconut source)
    (checkBoxField, Just(False), '<input id="i" type="checkbox" name="n" value="yes">'),  #265 (line in Coconut source)
    (fileField, nothing, '<input id="i" name="n" type="file" required>'), (  #266 (line in Coconut source)
        boolField,  #268 (line in Coconut source)
        Just(False),  #269 (line in Coconut source)
        '<input id="i-yes" type="radio" name="n" value="yes"><label for="i-yes">Yes</label>'  #270 (line in Coconut source)
        + '<input id="i-no" type="radio" name="n" value="no" checked><label for="i-no">No</label>')])  #271 (line in Coconut source)
@_coconut_lazy_annotated  #274 (line in Coconut source)
def test_what_fields_look_like(  #274 (line in Coconut source)
    field: Field[T.Any, T.Any],  #275 (line in Coconut source)
    default: Maybe[T.Any],  #276 (line in Coconut source)
    expected: str  #277 (line in Coconut source)
    ) -> None:  #278 (line in Coconut source)
    assert html_of(field, default) == expected  #279 (line in Coconut source)



def test_search_fields() -> None:  #282 (line in Coconut source)
    assert html_of(searchField(False)) == (  #283 (line in Coconut source)
        '<input id="i" name="n" type="search" required="" value="">')  #284 (line in Coconut source)
    head, body = _page(_coconut_partial(renderDivs, one(searchField(True))), runFormPostNoToken)[2:]  #286 (line in Coconut source)
    assert 'autofocus="" value=""' in body, TYPE_CHECKING or _coconut_assert_msg('\'autofocus="" value=""\' in body', 'body', body)  #287 (line in Coconut source)
    assert "document.getElementById('i').focus();" in body, TYPE_CHECKING or _coconut_assert_msg('"document.getElementById(\'i\').focus();" in body', 'body', body)  #288 (line in Coconut source)


# Choices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_search_fields)  #282 (line in Coconut source)


@deriving(Enum, Bounded)  #294 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Color'))  #295 (line in Coconut source)
class _coconut_union_Color(_coconut.union_base):  #295 (line in Coconut source)
    __slots__ = ()  #295 (line in Coconut source)
    if TYPE_CHECKING:  #295 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[Green], _coconut.typing.Type[Blue]], ...]]'  #295 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #295 (line in Coconut source)
    else:  #295 (line in Coconut source)
        _coconut_union_variants = ('Red', 'Green', 'Blue')  #295 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #296 (line in Coconut source)
    __slots__ = ()  #296 (line in Coconut source)
    _coconut_is_data = True  #296 (line in Coconut source)
    __match_args__ = ()  #296 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #296 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #296 (line in Coconut source)
    def __eq__(self, other):  #296 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #296 (line in Coconut source)
    def __hash__(self):  #296 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #296 (line in Coconut source)
    if not TYPE_CHECKING:  #296 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #296 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #296 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #296 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #296 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #296 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #296 (line in Coconut source)

class Green(_coconut_union_Color, _coconut.collections.namedtuple("Green", ()), _coconut.union_variant):  #297 (line in Coconut source)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ()  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)

class Blue(_coconut_union_Color, _coconut.collections.namedtuple("Blue", ()), _coconut.union_variant):  #298 (line in Coconut source)
    __slots__ = ()  #298 (line in Coconut source)
    _coconut_is_data = True  #298 (line in Coconut source)
    __match_args__ = ()  #298 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #298 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #298 (line in Coconut source)
    def __eq__(self, other):  #298 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #298 (line in Coconut source)
    def __hash__(self):  #298 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #298 (line in Coconut source)
    if not TYPE_CHECKING:  #298 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #298 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #298 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #298 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #298 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #298 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #298 (line in Coconut source)



if TYPE_CHECKING:  #295 (line in Coconut source)
    Color: _coconut.typing.TypeAlias = Red | Green | Blue  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, Green, Blue)  #295 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #295 (line in Coconut source)
    Color = _coconut_union_Color  #295 (line in Coconut source)

COLORS = selectField(optionsEnum(Color))  #301 (line in Coconut source)


def test_select() -> None:  #304 (line in Coconut source)
    options = [  #305 (line in Coconut source)
        f'<option value="{i}"{chosen}>{name}</option>'  #306 (line in Coconut source)
        for i, name, chosen in [  #307 (line in Coconut source)
            (1, "Red", ""), (2, "Green", " selected"), (3, "Blue", "")]]  #308 (line in Coconut source)
    assert html_of(COLORS, Just(Green())) == (  #311 (line in Coconut source)
        f'<select id="i" name="n">{"".join(options)}</select>')  #312 (line in Coconut source)
    assert _divs(one(COLORS), n="3")[0] == "OK Blue"  #314 (line in Coconut source)
    assert _divs(one(COLORS), n="4")[0] == "BAD Invalid entry: 4"  #315 (line in Coconut source)
    assert _divs(one(COLORS), n="none")[0] == "BAD Value is required"  #316 (line in Coconut source)
    result, html = _divs(aopt(COLORS, "Color"), f1="none")  #317 (line in Coconut source)
    assert result == "OK Nothing", TYPE_CHECKING or _coconut_assert_msg('result == "OK Nothing"', 'result', result)  #318 (line in Coconut source)
    assert '<option value="none" selected>&lt;None&gt;</option>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<option value="none" selected>&lt;None&gt;</option>\' in html', 'html', html)  #319 (line in Coconut source)
    # what was chosen still is, when something else is wrong
    _, again = _divs((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried((_coconut_comma_op)), one(COLORS)), areq(intField, "N")), n="2", f2="x")  #321 (line in Coconut source)
    assert '<option value="2" selected>Green</option>' in again, TYPE_CHECKING or _coconut_assert_msg('\'<option value="2" selected>Green</option>\' in again', 'again', again)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select)  #304 (line in Coconut source)


def test_select_in_groups() -> None:  #325 (line in Coconut source)
    field = selectFieldListGrouped([  #326 (line in Coconut source)
        ("warm", [("red", "r"), ("orange", "o")]), ("cold", [("blue", "b"),])])  #327 (line in Coconut source)
    assert _divs(one(field), n="3")[0] == 'OK "b"'  #329 (line in Coconut source)
    assert html_of(field).replace("\n", "") == (  #330 (line in Coconut source)
        '<select id="i" name="n"><optgroup label="warm"></optgroup>'  #331 (line in Coconut source)
        + '<option value="1">red</option><option value="2">orange</option>'  #332 (line in Coconut source)
        + '<optgroup label="cold"></optgroup><option value="3">blue</option></select>')  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_select_in_groups)  #325 (line in Coconut source)


def test_radio_buttons() -> None:  #337 (line in Coconut source)
    field = radioFieldList([("a", 10), ("b", 20)])  #338 (line in Coconut source)
    assert _divs(one(field), n="2")[0] == "OK 20"  #339 (line in Coconut source)
    assert html_of(field, Just(20)).replace("\n", "") == (  #340 (line in Coconut source)
        '<div id="i"><div class="radio"><label for="i-1"><div>'  #341 (line in Coconut source)
        + '<input id="i-1" type="radio" name="n" value="1" required="required">a</div></label></div>'  #342 (line in Coconut source)
        + '<div class="radio"><label for="i-2"><div>'  #343 (line in Coconut source)
        + '<input id="i-2" type="radio" name="n" value="2" checked required="required">b</div></label></div></div>')  #344 (line in Coconut source)
    other = radioField_(optionsPairs([("a", 10),]))  #346 (line in Coconut source)
    _, html = _divs(aopt(other, FieldSettings("", fsId=Just("i"))))  #347 (line in Coconut source)
    assert '<label for="i-none">&lt;None&gt;</label>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<label for="i-none">&lt;None&gt;</label>\' in html', 'html', html)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_radio_buttons)  #337 (line in Coconut source)


def test_several_choices() -> None:  #351 (line in Coconut source)
    pairs = [("a", 10), ("b", 20), ("c", 30)]  #352 (line in Coconut source)
    for_all = [  #353 (line in Coconut source)
        multiSelectFieldList(pairs),  #354 (line in Coconut source)
        checkboxesFieldList(pairs),  #355 (line in Coconut source)
        checkboxesField_(optionsPairs(pairs))]  #356 (line in Coconut source)
    assert [_divs(one(f), n=["1", "3"])[0] for f in for_all] == ["OK [10,30]",] * 3  #358 (line in Coconut source)
    assert (  #359 (line in Coconut source)
        [_divs(one(f), n=["1", "x"])[0] for f in for_all]  #360 (line in Coconut source)
        == ["BAD Error parsing values",] * 3)  #361 (line in Coconut source)
    assert [_divs(aopt(f, "L"))[0] for f in for_all] == ["OK Nothing",] * 3  #363 (line in Coconut source)
    assert '<option value="2" selected>b</option>' in html_of(for_all[0], Just([20,]))  #364 (line in Coconut source)
    assert 'value="2" checked>' in html_of(for_all[1], Just([20,]))  #365 (line in Coconut source)
    assert '<label for="i-2">' in html_of(for_all[2], Just([20,]))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_several_choices)  #351 (line in Coconut source)


def test_options_by_path_piece() -> None:  #369 (line in Coconut source)
    field = selectField(optionsFromList_([5, 7], lambda x: f"no. {x}"))  #370 (line in Coconut source)
    assert _divs(one(field), n="7")[0] == "OK 7"  #371 (line in Coconut source)
    assert '<option value="7">no. 7</option>' in html_of(field)  #372 (line in Coconut source)


# Forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options_by_path_piece)  #369 (line in Coconut source)


class Person(_coconut.NamedTuple("Person", [("name", 'str'), ("age", 'int')])):  #378 (line in Coconut source)
    __slots__ = ()  #378 (line in Coconut source)
    _coconut_is_data = True  #378 (line in Coconut source)
    __match_args__ = ('name', 'age')  #378 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #378 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #378 (line in Coconut source)
    def __eq__(self, other):  #378 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #378 (line in Coconut source)
    def __hash__(self):  #378 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #378 (line in Coconut source)
    if not TYPE_CHECKING:  #378 (line in Coconut source)
        name: str  #378 (line in Coconut source)
        age: int  #378 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #378 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #378 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #378 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #378 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #378 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #378 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #378 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #378 (line in Coconut source)


PERSON = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(Person), areq(textField, "Name")), areq(intField, "Age"))  #381 (line in Coconut source)


def test_applicative_forms() -> None:  #384 (line in Coconut source)
    result, html = _divs(PERSON, f1="Ann", f2="40")  #385 (line in Coconut source)
    assert result == 'OK Person "Ann" 40', TYPE_CHECKING or _coconut_assert_msg('result == \'OK Person "Ann" 40\'', 'result', result)  #386 (line in Coconut source)
    assert html == (  #387 (line in Coconut source)
        '<div class="required "><label for="hident2">Name</label>'  #388 (line in Coconut source)
        + '<input id="hident2" name="f1" type="text" required="" value="Ann"></div>'  #389 (line in Coconut source)
        + '<div class="required "><label for="hident3">Age</label>'  #390 (line in Coconut source)
        + '<input id="hident3" name="f2" type="number" step="1" required="" value="40"></div>')  #391 (line in Coconut source)
    result2, html2 = _divs(PERSON, f2="x")  #393 (line in Coconut source)
    assert result2 == "BAD Value is required; Invalid integer: x", TYPE_CHECKING or _coconut_assert_msg('result2 == "BAD Value is required; Invalid integer: x"', 'result2', result2)  #394 (line in Coconut source)
    assert '<div class="errors">Invalid integer: x</div>' in html2, TYPE_CHECKING or _coconut_assert_msg('\'<div class="errors">Invalid integer: x</div>\' in html2', 'html2', html2)  #395 (line in Coconut source)
    assert 'value="x"' in html2, TYPE_CHECKING or _coconut_assert_msg('\'value="x"\' in html2', 'html2', html2)  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_applicative_forms)  #384 (line in Coconut source)


def test_forms_before_they_are_sent() -> None:  #399 (line in Coconut source)
    page = _page(_coconut_partial(renderDivs, PERSON))  #400 (line in Coconut source)
    assert page[:2] == ["NONE", "application/x-www-form-urlencoded"]  #401 (line in Coconut source)
    assert _page(_coconut_partial(renderDivs, PERSON), runFormPostNoToken)[0] == "NONE"  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forms_before_they_are_sent)  #399 (line in Coconut source)


def test_optional_fields() -> None:  #405 (line in Coconut source)
    form = aopt(intField, FieldSettings("N", fsTooltip=Just("any")), Just(Just(3)))  #406 (line in Coconut source)
    assert _divs(form, f1="")[0] == "OK Nothing"  #407 (line in Coconut source)
    assert _divs(form, f1="5")[0] == "OK Just 5"  #408 (line in Coconut source)
    html = _page(_coconut_partial(renderDivs, form), runFormPostNoToken)[3]  #409 (line in Coconut source)
    assert '<div class="optional">' in html, TYPE_CHECKING or _coconut_assert_msg('\'<div class="optional">\' in html', 'html', html)  #410 (line in Coconut source)
    assert '<div class="tooltip">any</div>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<div class="tooltip">any</div>\' in html', 'html', html)  #411 (line in Coconut source)
    assert 'step="1" value="3">' in html, TYPE_CHECKING or _coconut_assert_msg('\'step="1" value="3">\' in html', 'html', html)  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_optional_fields)  #405 (line in Coconut source)


def test_forms_in_do_blocks() -> None:  #415 (line in Coconut source)
    @do  #416 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"AForm": lambda: not TYPE_CHECKING and AForm, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "_coconut": lambda: not TYPE_CHECKING and _coconut, "int": lambda: not TYPE_CHECKING and int})  #417 (line in Coconut source)
    async def form() -> AForm[HandlerFor, (_coconut.typing.Tuple[int, int])]:  #417 (line in Coconut source)
        n = await areq(intField, "N")  #418 (line in Coconut source)
        m = await areq(intField, f"More than {n}", Just(n + 1))  #419 (line in Coconut source)
        return AForm.__pure__((n, m))  #420 (line in Coconut source)


    assert _divs(form(), f1="1", f2="2")[0] == "OK (1,2)"  #422 (line in Coconut source)
    assert _divs(form(), f1="1", f2="x")[1].count("<input") == 2  #423 (line in Coconut source)
    assert _divs(form(), f1="x", f2="2")[1].count("<input") == 1  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forms_in_do_blocks)  #415 (line in Coconut source)


def test_monadic_forms() -> None:  #427 (line in Coconut source)
    @do  #428 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Html": lambda: not TYPE_CHECKING and  #429 (line in Coconut source)
        Html, "MForm": lambda: not TYPE_CHECKING and  #430 (line in Coconut source)
        MForm, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "_coconut": lambda: not TYPE_CHECKING and _coconut, "FormResult": lambda: not TYPE_CHECKING and FormResult, "Person": lambda: not TYPE_CHECKING and Person, "WidgetFor": lambda: not TYPE_CHECKING and WidgetFor, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #431 (line in Coconut source)
    async def form(  #429 (line in Coconut source)
        fragment: Html  #430 (line in Coconut source)
        ) -> MForm[HandlerFor, (_coconut.typing.Tuple[FormResult[Person], WidgetFor[T.Any, Unit]])]:  #431 (line in Coconut source)
        name, name_view = await mreq(textField, "unused")  #432 (line in Coconut source)
        age, age_view = await mreq(intField, "unused")  #433 (line in Coconut source)
        return RWST.__pure__(((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #434 (line in Coconut source)
            curried(Person), name), age),  #435 (line in Coconut source)
            whamlet(  #436 (line in Coconut source)
                "#{fragment}I am ^{fvInput n}, and ^{fvInput a} years old",  #437 (line in Coconut source)
                fragment=fragment,  #438 (line in Coconut source)
                n=name_view,  #439 (line in Coconut source)
                a=age_view)))  #440 (line in Coconut source)


    result, html = _post(form, f1="Ann", f2="40")  #444 (line in Coconut source)
    assert result == 'OK Person "Ann" 40', TYPE_CHECKING or _coconut_assert_msg('result == \'OK Person "Ann" 40\'', 'result', result)  #445 (line in Coconut source)
    assert _re.fullmatch("I am <input [^>]*>, and <input [^>]*> years old\n?", html)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_monadic_forms)  #427 (line in Coconut source)


def test_writer_forms() -> None:  #449 (line in Coconut source)
    @do  #450 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"WForm": lambda: not TYPE_CHECKING and WForm, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "FormResult": lambda: not TYPE_CHECKING and FormResult, "Person": lambda: not TYPE_CHECKING and Person})  #451 (line in Coconut source)
    async def form() -> WForm[HandlerFor, FormResult[Person]]:  #451 (line in Coconut source)
        name = await wreq(textField, "Name")  #452 (line in Coconut source)
        name_ = await wopt(textField, "Again", Just(listToMaybe(name.__toList__())))  #453 (line in Coconut source)
        age = await wreq(intField, "Age")  #454 (line in Coconut source)
        return RWST.__pure__((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)((lambda n: lambda _: lambda a: Person(n, a)), name), name_), age))  #455 (line in Coconut source)


    result, html = _divs(wFormToAForm(form()), f1="Ann", f3="40")  #457 (line in Coconut source)
    assert result == 'OK Person "Ann" 40', TYPE_CHECKING or _coconut_assert_msg('result == \'OK Person "Ann" 40\'', 'result', result)  #458 (line in Coconut source)
    assert html.count("<input") == 3  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_writer_forms)  #449 (line in Coconut source)


def test_checked_fields() -> None:  #462 (line in Coconut source)
    small = checkBool((_coconut_complex_partial(_coconut.operator.lt, {1: 10}, 2, ())), "too big", intField)  #463 (line in Coconut source)
    assert _divs(one(small), n="5")[0] == "OK 5"  #464 (line in Coconut source)
    assert _divs(one(small), n="50")[0] == "BAD too big"  #465 (line in Coconut source)
    assert _divs(one(small), n="x")[0] == "BAD Invalid integer: x"  #466 (line in Coconut source)

    @do  #468 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "App": lambda: not TYPE_CHECKING and App, "T": lambda: not TYPE_CHECKING and T})  #469 (line in Coconut source)
    async def doubled(n: int) -> HandlerFor[App, T.Any]:  #469 (line in Coconut source)
        site = await getYesod  #470 (line in Coconut source)
        return pure(Right((n, n * 2)) if (isinstance)(site, App) else Left("no"))  #471 (line in Coconut source)


    def _coconut_lambda_0(pair: (_coconut.typing.Tuple[int, int])):  #473 (line in Coconut source)
        return pair[0]  #473 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "int": lambda: int})  #473 (line in Coconut source)



    both = checkMMap(doubled, (_coconut_lambda_0), intField)  #473 (line in Coconut source)
    assert _divs(one(both), n="5")[0] == "OK (5,10)"  #474 (line in Coconut source)
    assert 'value="5"' in html_of(both, Just((5, 10)))  #475 (line in Coconut source)
    assert _divs(one(customErrorMessage("eh?", intField)), n="x")[0] == "BAD eh?"  #476 (line in Coconut source)
    as_str = convertField(str, int, intField)  #477 (line in Coconut source)
    assert _divs(one(as_str), n="5")[0] == 'OK "5"'  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_checked_fields)  #462 (line in Coconut source)


def test_messages_in_another_language() -> None:  #481 (line in Coconut source)
    @mkYesodDispatch(AppRoute, globals())  #482 (line in Coconut source)
    class German(_coconut.NamedTuple("German", [("form", 'T.Any')]), Plain):  #483 (line in Coconut source)
        __slots__ = ()  #483 (line in Coconut source)
        _coconut_is_data = True  #483 (line in Coconut source)
        __match_args__ = ('form',)  #483 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #483 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #483 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #483 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #483 (line in Coconut source)
        def __eq__(self, other):  #483 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #483 (line in Coconut source)
        def __hash__(self):  #483 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #483 (line in Coconut source)
        if not TYPE_CHECKING:  #483 (line in Coconut source)
            form: T.Any  #483 (line in Coconut source)
            _coconut_data_hide_base_types = _coconut.data_hide_base_types()  #483 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #483 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #483 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #483 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #483 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #483 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (form,) = _coconut.data_field_getters(1)  #483 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #483 (line in Coconut source)
            __reduce_ex__ = _coconut.object.__reduce_ex__  #483 (line in Coconut source)
            __reversed__ = _coconut.data_reversed  #483 (line in Coconut source)
            __iter_getitem__ = None  #483 (line in Coconut source)

        @_coconut_tco  #484 (line in Coconut source)
        def __renderFormMessage__(self, langs: _coconut.typing.Sequence[str], msg: FormMessage) -> str:  #484 (line in Coconut source)
            if "de" in langs:  #485 (line in Coconut source)
                return _coconut_tail_call_of(germanFormMessage)(msg)  #485 (line in Coconut source)
            return _coconut_tail_call_of(defaultFormMessage)(msg)  #485 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"_coconut": lambda: _coconut, "str": lambda: str, "FormMessage": lambda: FormMessage, "T": lambda: T}, data_fields=('form',))  #485 (line in Coconut source)

    site = German((runFormPostNoToken, _coconut_partial(renderDivs, one(intField))))  #487 (line in Coconut source)
    found = [  #488 (line in Coconut source)
        body_of(site, "/?_LANG=" + lang, method=b"POST", headers=FORM, body=b"n=x")  #489 (line in Coconut source)
        for lang in ("de", "en")]  #490 (line in Coconut source)
    assert [s.split("|")[0] for s in found] == [  #492 (line in Coconut source)
        "BAD Ungültige Ganzzahl: x", "BAD Invalid integer: x"]  #493 (line in Coconut source)


# Ways of showing them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_in_another_language)  #481 (line in Coconut source)


def test_tables() -> None:  #500 (line in Coconut source)
    html = _post(_coconut_partial(renderTable, PERSON), f1="Ann")[1]  #501 (line in Coconut source)
    assert html.startswith(  #502 (line in Coconut source)
        '<tr class="required "><td><label for="hident2">Name</label></td><td><input')  #503 (line in Coconut source)
    assert html.endswith('</td><td class="errors">Value is required</td></tr>')  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tables)  #500 (line in Coconut source)


def test_bootstrap_2() -> None:  #508 (line in Coconut source)
    html = _post(_coconut_partial(renderBootstrap2, PERSON), f1="Ann")[1]  #509 (line in Coconut source)
    assert html.count('<div class="control-group clearfix required error">') == 1  #510 (line in Coconut source)
    assert '<span class="help-block">Value is required</span>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<span class="help-block">Value is required</span>\' in html', 'html', html)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bootstrap_2)  #508 (line in Coconut source)


def test_bootstrap_3() -> None:  #514 (line in Coconut source)
    form = ((_coconut_op_U3c_U2a)((_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(  #515 (line in Coconut source)
        curried(Person),  #516 (line in Coconut source)
        areq(textField, withPlaceholder("Ann", bfs("Name")))),  #517 (line in Coconut source)
        areq(intField, withAutofocus(withLargeInput(bfs("Age"))))),  #518 (line in Coconut source)
        bootstrapSubmit("Go")))  #519 (line in Coconut source)
    result, html = _post(  #521 (line in Coconut source)
        _coconut_partial(renderBootstrap3, BootstrapBasicForm(), form), f1="Ann", f2="40")  #522 (line in Coconut source)
    assert result == 'OK Person "Ann" 40', TYPE_CHECKING or _coconut_assert_msg('result == \'OK Person "Ann" 40\'', 'result', result)  #524 (line in Coconut source)
    assert 'placeholder="Ann"' in html, TYPE_CHECKING or _coconut_assert_msg('\'placeholder="Ann"\' in html', 'html', html)  #525 (line in Coconut source)
    assert 'class="form-control input-lg"' in html, TYPE_CHECKING or _coconut_assert_msg('\'class="form-control input-lg"\' in html', 'html', html)  #526 (line in Coconut source)
    assert '<button class="btn  btn-default " type="submit">Go</button>' in html, TYPE_CHECKING or _coconut_assert_msg('\'<button class="btn  btn-default " type="submit">Go</button>\' in html', 'html', html)  #527 (line in Coconut source)
    assert html.count("<label") == 2  #528 (line in Coconut source)
    _, inline = _post(_coconut_partial(renderBootstrap3, BootstrapInlineForm(), form))  #529 (line in Coconut source)
    assert '<label class="sr-only " for="hident2">Name</label>' in inline, TYPE_CHECKING or _coconut_assert_msg('\'<label class="sr-only " for="hident2">Name</label>\' in inline', 'inline', inline)  #530 (line in Coconut source)
    assert '<span class="help-block error-block">Value is required</span>' in inline, TYPE_CHECKING or _coconut_assert_msg('\'<span class="help-block error-block">Value is required</span>\' in inline', 'inline', inline)  #531 (line in Coconut source)
    layout = BootstrapHorizontalForm(ColSm(0), ColSm(4), ColSm(0), ColSm(6))  #532 (line in Coconut source)
    _, grid = _post(_coconut_partial(renderBootstrap3, layout, form))  #533 (line in Coconut source)
    assert 'class="control-label col-sm-4"' in _re.sub(" +", " ", grid).replace(  #534 (line in Coconut source)
        ' "', '"')  #535 (line in Coconut source)
    assert "col-sm-offset-4" in grid, TYPE_CHECKING or _coconut_assert_msg('"col-sm-offset-4" in grid', 'grid', grid)  #537 (line in Coconut source)


# Protection, and ways to run them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bootstrap_3)  #514 (line in Coconut source)


def test_tokens() -> None:  #543 (line in Coconut source)
    site = TokenApp((runFormPost, _coconut_partial(renderDivs, PERSON)))  #544 (line in Coconut source)
    shown, = answers(site, request("/"))  #545 (line in Coconut source)
    page = shown.simpleBody.decode()  #546 (line in Coconut source)
    token = _re.search('name="_token" value="([^"]*)"', page)  #547 (line in Coconut source)
    assert token is not None, TYPE_CHECKING or _coconut_assert_msg('token is not None', 'token', token)  #548 (line in Coconut source)
    cookie = next((v for k, v in shown.simpleHeaders if k == mk(b"Set-Cookie"))).partition(  #549 (line in Coconut source)
        b";"  #550 (line in Coconut source)
        )[0]  #551 (line in Coconut source)
    post = lambda values: get(  #552 (line in Coconut source)
        site,  #553 (line in Coconut source)
        "/",  #554 (line in Coconut source)
        method=b"POST",  #555 (line in Coconut source)
        headers={**FORM, "Cookie": cookie},  #556 (line in Coconut source)
        body=urlencode(values).encode()  #557 (line in Coconut source)
        ).simpleBody.decode().split("|")[0]  #558 (line in Coconut source)
    person = {"f1": "Ann", "f2": "40"}  #559 (line in Coconut source)
    assert post({**person, "_token": token[1]}) == 'OK Person "Ann" 40'  #560 (line in Coconut source)
    assert post(person).startswith("BAD As a protection against")  #561 (line in Coconut source)
    assert post({**person, "_token": "wrong"}).startswith("BAD As a protection against")  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens)  #543 (line in Coconut source)


def test_get_forms() -> None:  #565 (line in Coconut source)
    site = App((runFormGet, _coconut_partial(renderDivs, PERSON)))  #566 (line in Coconut source)
    assert body_of(site, "/").startswith("NONE|")  #567 (line in Coconut source)
    assert body_of(site, "/?f1=Ann&f2=40").startswith("NONE|")  #568 (line in Coconut source)
    assert body_of(site, "/?_hasdata=&f1=Ann&f2=40").startswith('OK Person "Ann" 40|')  #569 (line in Coconut source)
    assert '<input type="hidden" name="_hasdata">' in body_of(site, "/")  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_forms)  #565 (line in Coconut source)


def test_identified_forms() -> None:  #573 (line in Coconut source)
    form = lambda name: _coconut_partial(identifyForm, name, _coconut_partial(renderDivs, PERSON))  #574 (line in Coconut source)
    values = {"f1": "Ann", "f2": "40", "_formid": "identify-a"}  #575 (line in Coconut source)
    assert _post(form("a"), **values)[0] == 'OK Person "Ann" 40'  #576 (line in Coconut source)
    result, html = _post(form("b"), **values)  #577 (line in Coconut source)
    assert result == "NONE", TYPE_CHECKING or _coconut_assert_msg('result == "NONE"', 'result', result)  #578 (line in Coconut source)
    assert 'name="_formid" value="identify-b"' in html, TYPE_CHECKING or _coconut_assert_msg('\'name="_formid" value="identify-b"\' in html', 'html', html)  #579 (line in Coconut source)
    assert "Ann" not in html, TYPE_CHECKING or _coconut_assert_msg('"Ann" not in html', 'html', html)  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_identified_forms)  #573 (line in Coconut source)


def test_post_redirect_get() -> None:  #583 (line in Coconut source)
    site = TokenApp((runFormPRG, _coconut_partial(renderDivs, PERSON)))  #584 (line in Coconut source)
    found = answers(  #585 (line in Coconut source)
        site,  #586 (line in Coconut source)
        request("/", method=b"POST", headers=FORM, body=b"f1=Ann&f2=x"),  #587 (line in Coconut source)
        request("/"),  #588 (line in Coconut source)
        request("/"))  #589 (line in Coconut source)
    texts = [res.simpleBody.decode() for res in found]  #591 (line in Coconut source)
    assert texts[0].startswith("BAD")  #592 (line in Coconut source)
    assert texts[1].startswith("BAD Invalid integer: x|")  #593 (line in Coconut source)
    assert 'value="Ann"' in texts[1], TYPE_CHECKING or _coconut_assert_msg('\'value="Ann"\' in texts[1]', 'texts[1]', texts[1])  #594 (line in Coconut source)
    assert texts[2].startswith("NONE|")  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_post_redirect_get)  #583 (line in Coconut source)


def test_generated_forms() -> None:  #598 (line in Coconut source)
    @do  #599 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "App": lambda: not TYPE_CHECKING and App})  #600 (line in Coconut source)
    async def run(form: T.Any) -> HandlerFor[App, T.Any]:  #600 (line in Coconut source)
        widget, enctype = await generateFormPost(form)  #601 (line in Coconut source)
        return pure(((FormMissing(), widget), enctype))  #602 (line in Coconut source)


    assert _post(_coconut_partial(renderDivs, PERSON), run, f1="Ann")[1].count('value=""') == 2  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generated_forms)  #598 (line in Coconut source)


def test_files() -> None:  #607 (line in Coconut source)
    body = (  #608 (line in Coconut source)
        b'--x\r\nContent-Disposition: form-data; name="f1"; filename="a.txt"\r\n'  #609 (line in Coconut source)
        + b"Content-Type: text/plain\r\n\r\nhello\r\n--x--\r\n")  #610 (line in Coconut source)
    form = fileAFormReq("File").__fmap__(((lambda _coconut_obj: _coconut_obj.fileName) if TYPE_CHECKING else _coconut.operator.attrgetter("fileName")))  #612 (line in Coconut source)
    found = body_of(  #613 (line in Coconut source)
        App((runFormPostNoToken, _coconut_partial(renderDivs, form))),  #614 (line in Coconut source)
        "/",  #615 (line in Coconut source)
        method=b"POST",  #616 (line in Coconut source)
        headers={"Content-Type": b"multipart/form-data; boundary=x"},  #617 (line in Coconut source)
        body=body)  #618 (line in Coconut source)
    assert found.startswith('OK "a.txt"|multipart/form-data|')  #620 (line in Coconut source)
    assert _divs(form)[0] == "BAD Value is required"  #621 (line in Coconut source)
    assert _divs(fileAFormOpt("File").__fmap__(_coconut.operator.methodcaller("__fmap__", ((lambda _coconut_obj: _coconut_obj.fileName) if TYPE_CHECKING else _coconut.operator.attrgetter("fileName")))))[0] == "OK Nothing"  #622 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_files)  #607 (line in Coconut source)


def test_raw_input() -> None:  #625 (line in Coconut source)
    @do  #626 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Html": lambda: not TYPE_CHECKING and  #627 (line in Coconut source)
        Html, "MForm": lambda: not TYPE_CHECKING and  #628 (line in Coconut source)
        MForm, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "_coconut": lambda: not TYPE_CHECKING and _coconut, "FormResult": lambda: not TYPE_CHECKING and FormResult, "str": lambda: not TYPE_CHECKING and str, "WidgetFor": lambda: not TYPE_CHECKING and WidgetFor, "T": lambda: not TYPE_CHECKING and T, "Unit": lambda: not TYPE_CHECKING and Unit})  #629 (line in Coconut source)
    async def form(  #627 (line in Coconut source)
        fragment: Html  #628 (line in Coconut source)
        ) -> MForm[HandlerFor, (_coconut.typing.Tuple[FormResult[_coconut.typing.Sequence[str]], WidgetFor[T.Any, Unit]])]:  #629 (line in Coconut source)
        await mreq(intField, FieldSettings("", fsName=Just("n")))  #630 (line in Coconut source)
        sent = await liftHandler(lookupRawFieldInput("n"))  #631 (line in Coconut source)
        return RWST.__pure__((FormSuccess(sent), toWidget(fragment)))  #632 (line in Coconut source)


    assert _post(form, n=["x", "y"])[0] == 'OK ["x","y"]'  #634 (line in Coconut source)


# Other pages' forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_raw_input)  #625 (line in Coconut source)


def _input(form: T.Any, query: str) -> str:  #640 (line in Coconut source)
    @do  #641 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "HandlerFor": lambda: not TYPE_CHECKING and HandlerFor, "App": lambda: not TYPE_CHECKING and App})  #642 (line in Coconut source)
    async def run(_form: T.Any) -> HandlerFor[App, T.Any]:  #642 (line in Coconut source)
        result = await runInputGetResult(form)  #643 (line in Coconut source)
        strict = await runInputGet(form)  #644 (line in Coconut source)
        return pure(((FormSuccess((result, strict)), toWidget("")), UrlEncoded()))  #645 (line in Coconut source)


    return body_of(App((run, None)), "/?" + query).split("|")[0]  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #640 (line in Coconut source)


def test_input() -> None:  #650 (line in Coconut source)
    form = (_coconut_op_U3c_U2a_U3e)((_coconut_op_U3c_U24_U3e)(curried(Person), ireq(textField, "name")), ireq(intField, "age"))  #651 (line in Coconut source)
    assert _input(form, "name=Ann&age=40") == (  #652 (line in Coconut source)
        'OK (FormSuccess (Person "Ann" 40),Person "Ann" 40)')  #653 (line in Coconut source)
    page = _input(form, "age=x")  #655 (line in Coconut source)
    assert "<li>Input not found: name</li>" in page, TYPE_CHECKING or _coconut_assert_msg('"<li>Input not found: name</li>" in page', 'page', page)  #656 (line in Coconut source)
    assert "<li>Invalid integer: x</li>" in page, TYPE_CHECKING or _coconut_assert_msg('"<li>Invalid integer: x</li>" in page', 'page', page)  #657 (line in Coconut source)
    assert _input(iopt(intField, "n"), "") == "OK (FormSuccess Nothing,Nothing)"  #658 (line in Coconut source)


# Lists of things:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input)  #650 (line in Coconut source)


def test_lists() -> None:  #664 (line in Coconut source)
    form = inputList(  #665 (line in Coconut source)
        "Numbers", massDivs, lambda default: areq(intField, "N", default), Just([1, 2]))  #666 (line in Coconut source)
    page = _page(_coconut_partial(renderDivs, form), runFormPostNoToken)[3]  #668 (line in Coconut source)
    assert _re.findall(r'name="([^"]*)"', page) == [  #669 (line in Coconut source)
        "f2-2-0", "f1-2-0", "f2-3-0", "f1-3-0", "f1-0", "f2-0"]  #670 (line in Coconut source)
    # another row, and without the first one
    sent = {"f1-0": "2", "f2-0": "on", "f2-2-0": "1", "f2-3-0": "5", "f1-2-0": "yes"}  #673 (line in Coconut source)
    result, html = _post(_coconut_partial(renderDivs, form), **sent)  #674 (line in Coconut source)
    assert result == "BAD Value is required", TYPE_CHECKING or _coconut_assert_msg('result == "BAD Value is required"', 'result', result)  #675 (line in Coconut source)
    assert '<input type="hidden" name="f1-2-0" value="yes">' in html, TYPE_CHECKING or _coconut_assert_msg('\'<input type="hidden" name="f1-2-0" value="yes">\' in html', 'html', html)  #676 (line in Coconut source)
    assert 'name="f1-0" value="3"' in html, TYPE_CHECKING or _coconut_assert_msg('\'name="f1-0" value="3"\' in html', 'html', html)  #677 (line in Coconut source)
    more = {**sent, "f1-0": "3", "f2-4-0": "6"}  #678 (line in Coconut source)
    del more["f2-0"]  # NOQA (only this test has it)  #679 (line in Coconut source)
    assert _post(_coconut_partial(renderDivs, form), **more)[0] == "OK [5,6]"  #680 (line in Coconut source)
    assert _post(_coconut_partial(renderDivs, form), **{"f1-0": "0"})[0] == "OK []"  #681 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lists)  #664 (line in Coconut source)
