#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12222b12

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Yesod/Form/Jquery.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.Jquery: fields that jQuery UI helps with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import bind  #7 (line in Coconut source)
from prelude.base.classes import mconcat  #7 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.show import show  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import either  #10 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #11 (line in Coconut source)
from prelude.Data.Default import def_  #12 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #13 (line in Coconut source)
from prelude.Text.Julius import julius  #14 (line in Coconut source)
from prelude.Text.Julius import rawJS  #14 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #15 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #16 (line in Coconut source)
from prelude.Yesod.Core.Widget import addScriptEither  #17 (line in Coconut source)
from prelude.Yesod.Core.Widget import addStylesheetEither  #17 (line in Coconut source)
from prelude.Yesod.Core.Widget import toWidget  #17 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamlet  #17 (line in Coconut source)
from prelude.Yesod.Form.Fields import parseDate  #23 (line in Coconut source)
from prelude.Yesod.Form.Functions import parseHelper  #24 (line in Coconut source)
from prelude.Yesod.Form.Types import Field  #25 (line in Coconut source)


def googleHostedJqueryUiCss(theme: str) -> str:  #28 (line in Coconut source)
    """
    googleHostedJqueryUiCss :: Text -> Text
    """  #31 (line in Coconut source)
    return f"//ajax.googleapis.com/ajax/libs/jqueryui/1.8/themes/{theme}/jquery-ui.css"  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(googleHostedJqueryUiCss)  #28 (line in Coconut source)


class YesodJquery():  #35 (line in Coconut source)
    """
    class YesodJquery a where
        urlJqueryJs :: a -> Either (Route a) Text
        urlJqueryUiJs :: a -> Either (Route a) Text
        urlJqueryUiCss :: a -> Either (Route a) Text
        urlJqueryUiDateTimePicker :: a -> Either (Route a) Text
    -- a base class for sites, which say where jQuery is: at one of their own
    --  routes, if it's not to be from elsewhere
    """  #44 (line in Coconut source)

    @_coconut_tco  #46 (line in Coconut source)
    def __urlJqueryJs__(self) -> Either[T.Any, str]:  #46 (line in Coconut source)
        return _coconut_tail_call_of(Right)("//ajax.googleapis.com/ajax/libs/jquery/1.7/jquery.min.js")  #47 (line in Coconut source)


    @_coconut_tco  #49 (line in Coconut source)
    def __urlJqueryUiJs__(self) -> Either[T.Any, str]:  #49 (line in Coconut source)
        return _coconut_tail_call_of(Right)("//ajax.googleapis.com/ajax/libs/jqueryui/1.8/jquery-ui.min.js")  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __urlJqueryUiCss__(self) -> Either[T.Any, str]:  #52 (line in Coconut source)
        return _coconut_tail_call_of(Right)(googleHostedJqueryUiCss("cupertino"))  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __urlJqueryUiDateTimePicker__(self) -> Either[T.Any, str]:  #55 (line in Coconut source)
        return _coconut_tail_call_of(Right)(  #55 (line in Coconut source)
            "http://github.com/gregwebs/jquery.ui.datetimepicker/raw/master/jquery.ui.datetimepicker.js")  #56 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #55 (line in Coconut source)

_jquery: WidgetFor[T.Any, Unit] = (bind)(T.cast(T.Any, getYesod), (lambda site: mconcat([  #60 (line in Coconut source)
    addScriptEither(method(site, "__urlJqueryJs__")()),  #61 (line in Coconut source)
    addScriptEither(method(site, "__urlJqueryUiJs__")()),  #62 (line in Coconut source)
    addStylesheetEither(method(site, "__urlJqueryUiCss__")())])))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


class JqueryDaySettings(_coconut.NamedTuple("JqueryDaySettings", [("jdsChangeMonth", 'bool'), ("jdsChangeYear", 'bool'), ("jdsYearRange", 'str'), ("jdsNumberOfMonths", 'Either[int, (_coconut.typing.Tuple[int, int])]')])):  #67 (line in Coconut source)
    """
    data JqueryDaySettings = JqueryDaySettings
        { jdsChangeMonth :: Bool
        , jdsChangeYear :: Bool
        , jdsYearRange :: String
        , jdsNumberOfMonths :: Either Int (Int, Int)
        }
    """  #80 (line in Coconut source)

    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('jdsChangeMonth', 'jdsChangeYear', 'jdsYearRange', 'jdsNumberOfMonths')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        jdsChangeMonth: bool  #67 (line in Coconut source)
        jdsChangeYear: bool  #67 (line in Coconut source)
        jdsYearRange: str  #67 (line in Coconut source)
        jdsNumberOfMonths: Either[int, (_coconut.typing.Tuple[int, int])]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jdsChangeMonth, jdsChangeYear, jdsYearRange, jdsNumberOfMonths,) = _coconut.data_field_getters(4)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    def __new__(cls,  #67 (line in Coconut source)
        jdsChangeMonth: bool=False,  #68 (line in Coconut source)
        jdsChangeYear: bool=False,  #69 (line in Coconut source)
        jdsYearRange: str="c-10:c+10",  #70 (line in Coconut source)
        jdsNumberOfMonths: Either[int, (_coconut.typing.Tuple[int, int])]=Left(1)):  #71 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (jdsChangeMonth, jdsChangeYear, jdsYearRange, jdsNumberOfMonths))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #67 (line in Coconut source)
        _field_defaults = {"jdsChangeMonth": __new__.__defaults__[0], "jdsChangeYear": __new__.__defaults__[1], "jdsYearRange": __new__.__defaults__[2], "jdsNumberOfMonths": __new__.__defaults__[3]}  #67 (line in Coconut source)

    @staticmethod  #82 (line in Coconut source)
    def __def__() -> JqueryDaySettings:  #83 (line in Coconut source)
        return JqueryDaySettings()  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jdsChangeMonth', 'jdsChangeYear', 'jdsYearRange', 'jdsNumberOfMonths'))  #83 (line in Coconut source)

_DAY = """
$(function(){
    var i = document.getElementById("#{theId}");
    if (i.type != "date") {
        $(i).datepicker({
            dateFormat:'yy-mm-dd',
            changeMonth:#{changeMonth},
            changeYear:#{changeYear},
            numberOfMonths:#{months},
            yearRange:#{yearRange}
        });
    }
});
"""  #99 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _day_field(kind: str, settings: JqueryDaySettings) -> Field[T.Any, Day]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(Field)(_coconut_partial(  #102 (line in Coconut source)
        parseHelper, parseDate),  #103 (line in Coconut source)
        lambda theId, name, attrs, value, isReq: mconcat([  #104 (line in Coconut source)
            whamlet(  #105 (line in Coconut source)
                '$newline never\n<input id="#{theId}" name="#{name}" *{attrs} type="#{kind}"'  #106 (line in Coconut source)
                + ' :isReq:required="" value="#{value}">',  #107 (line in Coconut source)
                theId=theId,  #108 (line in Coconut source)
                name=name,  #109 (line in Coconut source)
                attrs=attrs,  #110 (line in Coconut source)
                kind=kind,  #111 (line in Coconut source)
                value=either(ident, show, value),  #112 (line in Coconut source)
                isReq=isReq),  #113 (line in Coconut source)
            _jquery,  #115 (line in Coconut source)
            toWidget(julius(  #116 (line in Coconut source)
                _DAY,  #117 (line in Coconut source)
                theId=rawJS(theId),  #118 (line in Coconut source)
                changeMonth=toJSON(settings.jdsChangeMonth),  #119 (line in Coconut source)
                changeYear=toJSON(settings.jdsChangeYear),  #120 (line in Coconut source)
                months=rawJS(  #121 (line in Coconut source)
                    either(str, lambda pair: str(list(pair)), settings.jdsNumberOfMonths)),  #122 (line in Coconut source)
                yearRange=toJSON(settings.jdsYearRange)))]))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_day_field)  #102 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def jqueryDayField(  #130 (line in Coconut source)
    settings: JqueryDaySettings=JqueryDaySettings()  #131 (line in Coconut source)
    ) -> Field[T.Any, Day]:  #132 (line in Coconut source)
    """
    jqueryDayField :: (RenderMessage site FormMessage, YesodJquery site) => JqueryDaySettings -> Field (HandlerFor site) Day
    -- a date, which jQuery only helps with if the browser doesn't
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_day_field)("date", settings)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jqueryDayField)  #130 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def jqueryDatePickerDayField(  #140 (line in Coconut source)
    settings: JqueryDaySettings=JqueryDaySettings()  #141 (line in Coconut source)
    ) -> Field[T.Any, Day]:  #142 (line in Coconut source)
    """
    jqueryDatePickerDayField :: (RenderMessage site FormMessage, YesodJquery site) => JqueryDaySettings -> Field (HandlerFor site) Day
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_day_field)("text", settings)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jqueryDatePickerDayField)  #140 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def jqueryAutocompleteField_(min_length: int, source: T.Any) -> Field[T.Any, str]:  #149 (line in Coconut source)
    """
    jqueryAutocompleteField' ::
        (RenderMessage site FormMessage, YesodJquery site)
        => Int -> Route site -> Field (HandlerFor site) Text
    -- text that a route completes, after at least so many letters
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(Field)(_coconut_partial(  #156 (line in Coconut source)
        parseHelper, Right),  #157 (line in Coconut source)
        lambda theId, name, attrs, value, isReq: mconcat([  #158 (line in Coconut source)
            whamlet(  #159 (line in Coconut source)
                '$newline never\n<input id="#{theId}" name="#{name}" *{attrs} type="text"'  #160 (line in Coconut source)
                + ' :isReq:required="" value="#{value}" .autocomplete>',  #161 (line in Coconut source)
                theId=theId,  #162 (line in Coconut source)
                name=name,  #163 (line in Coconut source)
                attrs=attrs,  #164 (line in Coconut source)
                value=either(ident, ident, value),  #165 (line in Coconut source)
                isReq=isReq),  #166 (line in Coconut source)
            _jquery,  #168 (line in Coconut source)
            toWidget(julius(  #169 (line in Coconut source)
                '$(function(){$("##{theId}").autocomplete({source:"@{src}",minLength:#{minLen}})});',  #170 (line in Coconut source)
                theId=rawJS(theId),  #171 (line in Coconut source)
                src=source,  #172 (line in Coconut source)
                minLen=toJSON(min_length)))]))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jqueryAutocompleteField_)  #149 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def jqueryAutocompleteField(source: T.Any) -> Field[T.Any, str]:  #179 (line in Coconut source)
    """
    jqueryAutocompleteField :: (RenderMessage site FormMessage, YesodJquery site) => Route site -> Field (HandlerFor site) Text
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(jqueryAutocompleteField_)(2, source)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jqueryAutocompleteField)  #179 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "YesodJquery",  #187 (line in Coconut source)
    "jqueryDayField",  #188 (line in Coconut source)
    "jqueryDatePickerDayField",  #189 (line in Coconut source)
    "jqueryAutocompleteField",  #190 (line in Coconut source)
    "jqueryAutocompleteField_",  #191 (line in Coconut source)
    "googleHostedJqueryUiCss",  #192 (line in Coconut source)
    "JqueryDaySettings",  #193 (line in Coconut source)
    "def_"]  #194 (line in Coconut source)
