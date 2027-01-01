#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2a07563

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Yesod/Form/Fields.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Yesod.Form.Fields: the fields of HTML, and how what's sent for each is read.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import mconcat  #8 (line in Coconut source)
from prelude.base.classes import pure  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.enum import enumFromTo  #10 (line in Coconut source)
from prelude.base.enum import maxBound  #10 (line in Coconut source)
from prelude.base.enum import minBound  #10 (line in Coconut source)
from prelude.base.deriving import Ord  #11 (line in Coconut source)
from prelude.base.deriving import Read  #11 (line in Coconut source)
from prelude.base.deriving import deriving  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #12 (line in Coconut source)
from prelude.base.operators import _coconut_op_U2a_U3e  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Either  #14 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import maybe  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Aeson import Value  #25 (line in Coconut source)
from prelude.Data.Aeson import String  #25 (line in Coconut source)
from prelude.Data.Aeson import parseJSON  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Text import Parser  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import char  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import choice  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import digit  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import endOfInput  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import option  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import parseOnly  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import skipSpace  #26 (line in Coconut source)
from prelude.Data.Attoparsec.Text import string  #26 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #37 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #38 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #39 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #40 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #40 (line in Coconut source)
from prelude.Database.Persist import Entity  #41 (line in Coconut source)
from prelude.Database.Persist import Filter  #41 (line in Coconut source)
from prelude.Database.Persist import Key  #41 (line in Coconut source)
from prelude.Database.Persist import PersistText  #41 (line in Coconut source)
from prelude.Database.Persist import PersistValue  #41 (line in Coconut source)
from prelude.Database.Persist import SelectOpt  #41 (line in Coconut source)
from prelude.Database.Persist import SqlString  #41 (line in Coconut source)
from prelude.Database.Persist import SqlType  #41 (line in Coconut source)
from prelude.Database.Persist import fromPersistValue  #41 (line in Coconut source)
from prelude.Database.Persist import selectList  #41 (line in Coconut source)
from prelude.Network.URI import parseURI  #53 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #54 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #54 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #54 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #55 (line in Coconut source)
from prelude.Text.Email.Validate import canonicalizeEmail  #56 (line in Coconut source)
from prelude.Text.Email.Validate import toByteString  #56 (line in Coconut source)
from prelude.Text.Email.Validate import validate  #56 (line in Coconut source)
from prelude.Text.HTML.SanitizeXSS import sanitizeBalance  #57 (line in Coconut source)
from prelude.Text.Read import readMaybe  #58 (line in Coconut source)
from prelude.Text.Lucius import lucius  #59 (line in Coconut source)
from prelude.Web.PathPieces import fromPathPiece  #60 (line in Coconut source)
from prelude.Web.PathPieces import toPathPiece  #60 (line in Coconut source)
from prelude.Yesod.Core.Handler import getMessageRender  #61 (line in Coconut source)
from prelude.Yesod.Core.Types import FileInfo  #62 (line in Coconut source)
from prelude.Yesod.Core.Types import HandlerFor  #62 (line in Coconut source)
from prelude.Yesod.Core.Types import WidgetFor  #62 (line in Coconut source)
from prelude.Yesod.Core.Widget import handlerToWidget  #63 (line in Coconut source)
from prelude.Yesod.Core.Widget import toWidget  #63 (line in Coconut source)
from prelude.Yesod.Core.Widget import whamlet  #63 (line in Coconut source)
from prelude.Yesod.Form.Functions import areq  #64 (line in Coconut source)
from prelude.Yesod.Form.Functions import aopt  #64 (line in Coconut source)
from prelude.Yesod.Form.Functions import parseHelper  #64 (line in Coconut source)
from prelude.Yesod.Form.I18n.English import englishFormMessage  #65 (line in Coconut source)
from prelude.Yesod.Form.Types import AForm  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import Field  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import FieldViewFunc  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import FormMessage  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgBoolNo  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgBoolYes  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidBool  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidDatetimeFormat  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidDay  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidEmail  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidEntry  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidHexColorFormat  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidHour  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidInteger  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidMinute  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidNumber  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidSecond  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidTimeFormat  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgInvalidUrl  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgSelectNone  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import MsgValueRequired  #66 (line in Coconut source)
from prelude.Yesod.Form.Types import Multipart  #66 (line in Coconut source)
from prelude.Yesod.Persist.Core import runDB  #90 (line in Coconut source)
from prelude.typevars import TypeForm  #91 (line in Coconut source)

#: defaultFormMessage :: FormMessage -> Text
defaultFormMessage = englishFormMessage  #94 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #97 (line in Coconut source)

def _view(  #97 (line in Coconut source)
    template: str,  #98 (line in Coconut source)
    shown: _coconut.typing.Callable[[_coconut_typevar_A_0], str],  #99 (line in Coconut source)
    **names: T.Any  #100 (line in Coconut source)
    ) -> FieldViewFunc[_coconut_typevar_A_0]:  #101 (line in Coconut source)
    """
    How a field is shown, from a template with the field's theId, name, and
    attrs, what to show as its value, and whether it isReq.
    """  #105 (line in Coconut source)
    return lambda theId, name, attrs, value, isReq: whamlet(  #106 (line in Coconut source)
        "$newline never\n" + template,  #107 (line in Coconut source)
        names,  #108 (line in Coconut source)
        theId=theId,  #109 (line in Coconut source)
        name=name,  #110 (line in Coconut source)
        attrs=attrs,  #111 (line in Coconut source)
        value=either(ident, shown, value),  #112 (line in Coconut source)
        isReq=isReq)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_view)  #97 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #117 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def _input(kind: str, shown: _coconut.typing.Callable[[_coconut_typevar_A_1], str]) -> FieldViewFunc[_coconut_typevar_A_1]:  #117 (line in Coconut source)
    """An <input> of a type, which can have more attributes after it."""  #118 (line in Coconut source)
    return _coconut_tail_call_of(_view)(  #119 (line in Coconut source)
        '<input id="#{theId}" name="#{name}" *{attrs} type=' + kind  #120 (line in Coconut source)
        + ' :isReq:required="" value="#{value}">',  #121 (line in Coconut source)
        shown)  #122 (line in Coconut source)


# Fields of text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #117 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #129 (line in Coconut source)

@_coconut_tco  #129 (line in Coconut source)
def _parsed_as(  #129 (line in Coconut source)
    parsed: Maybe[_coconut_typevar_A_2],  #130 (line in Coconut source)
    msg: FormMessage  #131 (line in Coconut source)
    ) -> Either[FormMessage, _coconut_typevar_A_2]:  #132 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(msg), Right, parsed)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed_as)  #129 (line in Coconut source)


_integer = _re.compile(r"[+-]?[0-9]+", _re.ASCII)  #135 (line in Coconut source)

#: intField :: (Monad m, Integral i, RenderMessage (HandlerSite m) FormMessage) => Field m i
intField: Field[T.Any, int] = Field(  #138 (line in Coconut source)
    _coconut_lambda_partial(parseHelper,  #139 (line in Coconut source)
        lambda s: Right(int(s)) if _integer.fullmatch(s) else Left(MsgInvalidInteger(s))),  #140 (line in Coconut source)
    _input('"number" step=1', str))  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)

_decimal = _re.compile(  #145 (line in Coconut source)
    r" *[+-]?([0-9]+(\.[0-9]+)?|\.[0-9]+)([eE][+-]?[0-9]+)?", _re.ASCII)  #146 (line in Coconut source)

#: doubleField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Double
doubleField: Field[T.Any, float] = Field(  #150 (line in Coconut source)
    _coconut_lambda_partial(parseHelper,  #151 (line in Coconut source)
        lambda s: Right(float(s)) if _decimal.fullmatch(s) else Left(MsgInvalidNumber(s))),  #152 (line in Coconut source)
    _input('"number" step=any', show))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def parseDate(s: str) -> Either[FormMessage, Day]:  #158 (line in Coconut source)
    """
    parseDate :: String -> Either FormMessage Day
    -- as YYYY-MM-DD or YYYY/MM/DD
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(_parsed_as)(readMaybe(s.replace("/", "-"), Day), MsgInvalidDay())  #163 (line in Coconut source)


#: dayField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Day
if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseDate)  #158 (line in Coconut source)


dayField: Field[T.Any, Day] = Field(_coconut_partial(parseHelper, parseDate), _input('"date"', show))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


# a time's parser gives back what's wrong with one, rather than failing with it
#  as text, as Haskell's does
_digits = ((_coconut_op_U3c_U2a)(digit, pure(()))).__bind__(  #172 (line in Coconut source)
    lambda x: option(x, digit.__fmap__(lambda y: x + y)))  #173 (line in Coconut source)


@do  #177 (line in Coconut source)
@_coconut_lazy_annotated  #178 (line in Coconut source)
async def _time() -> Parser[Either[FormMessage, TimeOfDay]]:  #178 (line in Coconut source)
    await skipSpace  #179 (line in Coconut source)
    hours = await _digits  #180 (line in Coconut source)
    if int(hours) >= 24:  #181 (line in Coconut source)
        return pure(Left(MsgInvalidHour(hours)))  #182 (line in Coconut source)
    await char(":")  #183 (line in Coconut source)
    minutes = await _digits  #184 (line in Coconut source)
    if len(minutes) < 2 or int(minutes) >= 60:  #185 (line in Coconut source)
        return pure(Left(MsgInvalidMinute(minutes)))  #186 (line in Coconut source)
    seconds = await option("00", (_coconut_op_U2a_U3e)(char(":"), _digits))  #187 (line in Coconut source)
    if len(seconds) < 2 or int(seconds) >= 60:  #188 (line in Coconut source)
        return pure(Left(MsgInvalidSecond(seconds)))  #189 (line in Coconut source)
    await skipSpace  #190 (line in Coconut source)
    half = await option("", choice([string(s) for s in ("am", "AM", "pm", "PM")]))  #191 (line in Coconut source)
    await ((_coconut_op_U2a_U3e)(skipSpace, endOfInput))  #192 (line in Coconut source)
    return pure(  #193 (line in Coconut source)
        Left(MsgInvalidHour(str(int(hours))))  #194 (line in Coconut source)
        if half and not 1 <= int(hours) <= 12  #195 (line in Coconut source)
        else Right(  #196 (line in Coconut source)
            TimeOfDay(_hour_of(int(hours), half.lower()), int(minutes), int(seconds))))  #197 (line in Coconut source)



if TYPE_CHECKING:  #202 (line in Coconut source)
    def _hour_of(hour: int, half: str) -> int:  #202 (line in Coconut source)

        if half == "":  #204 (line in Coconut source)
            return hour  #204 (line in Coconut source)
        if half == "am":  #205 (line in Coconut source)
            return hour % 12  #205 (line in Coconut source)
        return hour % 12 + 12  #206 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_match_params('2 hour, half', {"hour": 'int', "half": 'str', "return": 'int'})  #202 (line in Coconut source)
    def _hour_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        if not _coconut_match_check_0:  #204 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("hour" not in _coconut_match_kwargs):  #204 (line in Coconut source)
                if _coconut_match_args[1] == "":  #204 (line in Coconut source)
                    _coconut_match_set_name_hour = _coconut_match_args[0]  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  #204 (line in Coconut source)
                        _coconut_match_check_0 = True  #204 (line in Coconut source)
            if _coconut_match_check_0:  #204 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #204 (line in Coconut source)

                return hour  #204 (line in Coconut source)

        if not _coconut_match_check_0:  #205 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("hour" not in _coconut_match_kwargs):  #205 (line in Coconut source)
                if _coconut_match_args[1] == "am":  #205 (line in Coconut source)
                    _coconut_match_set_name_hour = _coconut_match_args[0]  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  #205 (line in Coconut source)
                        _coconut_match_check_0 = True  #205 (line in Coconut source)
            if _coconut_match_check_0:  #205 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #205 (line in Coconut source)

                return hour % 12  #205 (line in Coconut source)

        if not _coconut_match_check_0:  #206 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("hour" not in _coconut_match_kwargs):  #206 (line in Coconut source)
                _coconut_match_set_name_hour = _coconut_match_args[0]  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_match_check_0:  #206 (line in Coconut source)
                hour = _coconut_match_set_name_hour  #206 (line in Coconut source)

                return hour % 12 + 12  #206 (line in Coconut source)



        if _coconut_match_check_0 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hour_of', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




@_coconut_tco  #209 (line in Coconut source)
def parseTime(s: str) -> Either[FormMessage, TimeOfDay]:  #209 (line in Coconut source)
    """
    parseTime :: Text -> Either FormMessage TimeOfDay
    -- as HH:MM, with :SS and am or pm after it if they're needed
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(Left(MsgInvalidTimeFormat())), ident, parseOnly(_time(), s))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseTime)  #209 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _time_field(kind: str) -> Field[T.Any, TimeOfDay]:  #217 (line in Coconut source)
    return _coconut_tail_call_of(Field)(_coconut_partial(  #217 (line in Coconut source)
        parseHelper, parseTime),  #218 (line in Coconut source)
        _input(kind, lambda time: show(time._replace(todSec=int(time.todSec)))))  #219 (line in Coconut source)


#: timeField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m TimeOfDay
#: -- which the browser helps with
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_time_field)  #217 (line in Coconut source)


timeField = timeFieldTypeTime = _time_field('"time"')  #225 (line in Coconut source)

#: timeFieldTypeText :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m TimeOfDay
#: -- which is just text
timeFieldTypeText = _time_field('"text"')  #229 (line in Coconut source)


# HTML, and other kinds of text:


#: htmlField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Html
#: -- HTML that someone wrote, without anything that could run scripts, and
#: --  with all of its tags closed
htmlField: Field[T.Any, Html] = Field(  #238 (line in Coconut source)
    _coconut_lambda_partial(parseHelper, lambda s: Right(preEscapedToHtml(sanitizeBalance(s)))),  #239 (line in Coconut source)
    _view(  #240 (line in Coconut source)
        '<textarea :isReq:required="" id="#{theId}" name="#{name}" *{attrs}>#{value}',  #241 (line in Coconut source)
        renderHtml))  #242 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)


@deriving(Ord, Read)  #247 (line in Coconut source)
class Textarea(_coconut.NamedTuple("Textarea", [("unTextarea", 'str')])):  #248 (line in Coconut source)
    """
    newtype Textarea = Textarea { unTextarea :: Text }
    -- text of several lines, which has a <br> at each one's end as HTML
    """  #252 (line in Coconut source)

    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('unTextarea',)  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        unTextarea: str  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unTextarea,) = _coconut.data_field_getters(1)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)

    @_coconut_tco  #254 (line in Coconut source)
    def __toMarkup__(self) -> Html:  #254 (line in Coconut source)
        return _coconut_tail_call_of(preEscapedToHtml)(  #254 (line in Coconut source)
            _escape(self.unTextarea).replace("\r", "").replace("\n", "<br>"))  #255 (line in Coconut source)


    @_coconut_tco  #258 (line in Coconut source)
    def __toJSON__(self) -> Value:  #258 (line in Coconut source)
        return _coconut_tail_call_of(String)(self.unTextarea)  #258 (line in Coconut source)


    @staticmethod  #260 (line in Coconut source)
    @_coconut_tco  #261 (line in Coconut source)
    def __parseJSON__(value: Value) -> Either[str, Textarea]:  #261 (line in Coconut source)
        return _coconut_tail_call_of(parseJSON(str, value).__fmap__)(lambda s: Textarea(s))  #262 (line in Coconut source)


    @_coconut_tco  #264 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #264 (line in Coconut source)
        return _coconut_tail_call_of(PersistText)(self.unTextarea)  #264 (line in Coconut source)


    @staticmethod  #266 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    def __fromPersistValue__(value: PersistValue) -> Either[str, Textarea]:  #267 (line in Coconut source)
        return _coconut_tail_call_of(fromPersistValue(str, value).__fmap__)(lambda s: Textarea(s))  #268 (line in Coconut source)


    @staticmethod  #270 (line in Coconut source)
    @_coconut_tco  #271 (line in Coconut source)
    def __sqlType__() -> SqlType:  #271 (line in Coconut source)
        return _coconut_tail_call_of(SqlString)()  #271 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unTextarea',))  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def _escape(s: str) -> str:  #274 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(toHtml(s))  #274 (line in Coconut source)


#: textareaField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Textarea
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escape)  #274 (line in Coconut source)


textareaField: Field[T.Any, Textarea] = Field(  #278 (line in Coconut source)
    _coconut_lambda_partial(parseHelper, lambda s: Right(Textarea(s))),  #279 (line in Coconut source)
    _view(  #280 (line in Coconut source)
        '<textarea id="#{theId}" name="#{name}" :isReq:required="" *{attrs}>#{value}',  #281 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.unTextarea) if TYPE_CHECKING else _coconut.operator.attrgetter("unTextarea"))))  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #287 (line in Coconut source)

@_coconut_tco  #291 (line in Coconut source)
def hiddenField(tp: TypeForm[_coconut_typevar_A_3]) -> Field[T.Any, _coconut_typevar_A_3]:  #287 (line in Coconut source)
    """
    hiddenField :: (Monad m, PathPiece p, RenderMessage (HandlerSite m) FormMessage) => Field m p
    -- a field that isn't shown, for anything that can be a piece of a path
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(Field)(_coconut_lambda_partial(  #292 (line in Coconut source)
        parseHelper, lambda s: _parsed_as(fromPathPiece(tp, s), MsgValueRequired())),  #293 (line in Coconut source)
        _view(  #294 (line in Coconut source)
            '<input type="hidden" id="#{theId}" name="#{name}" *{attrs} value="#{value}">',  #295 (line in Coconut source)
            toPathPiece))  #296 (line in Coconut source)


#: textField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Text
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hiddenField)  #287 (line in Coconut source)


textField: Field[T.Any, str] = Field(_coconut_partial(parseHelper, Right), _input('"text"', ident))  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)

#: passwordField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Text
#: -- which never shows what was sent
passwordField: Field[T.Any, str] = Field(  #306 (line in Coconut source)
    _coconut_partial(parseHelper, Right),  #307 (line in Coconut source)
    _view(  #308 (line in Coconut source)
        '<input id="#{theId}" name="#{name}" *{attrs} type="password" :isReq:required="">',  #309 (line in Coconut source)
        str))  #310 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _as_text(address: bytes) -> str:  #315 (line in Coconut source)
    return _coconut_tail_call_of(address.decode)("utf-8", "replace")  #315 (line in Coconut source)


#: emailField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Text
#: -- one e-mail address, without any comments or spaces
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_text)  #315 (line in Coconut source)


emailField: Field[T.Any, str] = Field(  #320 (line in Coconut source)
    _coconut_lambda_partial(parseHelper,  #321 (line in Coconut source)
        lambda s: _parsed_as(canonicalizeEmail(s).__fmap__(_as_text), MsgInvalidEmail(s))),  #322 (line in Coconut source)
    _input('"email"', ident))  #324 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #320 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def _emails(s: str) -> Either[FormMessage, _coconut.typing.Sequence[str]]:  #328 (line in Coconut source)
    _coconut_where_bad_0, _coconut_where_good_0 = partitionEithers([  #330 (line in Coconut source)
        either(  #331 (line in Coconut source)
            lambda e: Left(f"{one} ({e})"),  #332 (line in Coconut source)
            lambda address: Right(_as_text(toByteString(address))),  #333 (line in Coconut source)
            validate(one))  #334 (line in Coconut source)
        for one in s.split(",")])  #336 (line in Coconut source)


    #: multiEmailField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m [Text]
    #: -- any number of addresses, with commas between them
    if _coconut_where_bad_0:  #329 (line in Coconut source)
        return _coconut_tail_call_of(Left)(MsgInvalidEmail(", ".join(_coconut_where_bad_0)))  #329 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_coconut_where_good_0)  #329 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_emails)  #328 (line in Coconut source)


multiEmailField: Field[T.Any, _coconut.typing.Sequence[str]] = Field(  #342 (line in Coconut source)
    _coconut_partial(parseHelper, _emails), _input('"email" multiple', ", ".join))  #343 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #342 (line in Coconut source)

#: type AutoFocus = Bool
if TYPE_CHECKING:  #347 (line in Coconut source)
    AutoFocus = _coconut.TypeAliasType("AutoFocus", 'bool')  # type: _coconut.typing.TypeAlias  #347 (line in Coconut source)
else:  #347 (line in Coconut source)
    AutoFocus = _coconut_type_alias('AutoFocus', 'bool', _coconut.globals())  #347 (line in Coconut source)


_FOCUS = """
$newline never
<script>if (!('autofocus' in document.createElement('input'))) {document.getElementById('#{theId}').focus();}
"""  #352 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def searchField(auto_focus: AutoFocus) -> Field[T.Any, str]:  #355 (line in Coconut source)
    """
    searchField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => AutoFocus -> Field m Text
    -- whether it has the focus once the page is there
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(Field)(_coconut_partial(  #360 (line in Coconut source)
        parseHelper, Right),  #361 (line in Coconut source)
        lambda theId, name, attrs, value, isReq: mconcat([  #362 (line in Coconut source)
            _view(  #363 (line in Coconut source)
                '<input id="#{theId}" name="#{name}" *{attrs} type="search"'  #364 (line in Coconut source)
                + ' :isReq:required="" :autoFocus:autofocus="" value="#{value}">',  #365 (line in Coconut source)
                str,  #366 (line in Coconut source)
                autoFocus=auto_focus  #367 (line in Coconut source)
            )(theId, name, attrs, value, isReq), *([  #368 (line in Coconut source)
                whamlet(_FOCUS, theId=theId),  #370 (line in Coconut source)
                toWidget(lucius(  #371 (line in Coconut source)
                    "##{theId} { -webkit-appearance: textfield }", theId=theId))  #372 (line in Coconut source)
            ] if auto_focus else [])]))  #374 (line in Coconut source)


#: urlField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Text
#: -- a whole URL, with its scheme
if not TYPE_CHECKING: _coconut_lazy_annotate_def(searchField)  #355 (line in Coconut source)


urlField: Field[T.Any, str] = Field(  #381 (line in Coconut source)
    _coconut_lambda_partial(parseHelper, lambda s: maybe(Left(MsgInvalidUrl(s)), const(Right(s)), parseURI(s))),  #382 (line in Coconut source)
    _input("url", ident))  #383 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #381 (line in Coconut source)

_color = _re.compile(r"#[0-9a-fA-F]{6}")  #386 (line in Coconut source)

#: colorField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Text
#: -- as #rrggbb
colorField: Field[T.Any, str] = Field(  #390 (line in Coconut source)
    _coconut_lambda_partial(parseHelper,  #391 (line in Coconut source)
        lambda s: Right(s) if _color.fullmatch(s) else Left(MsgInvalidHexColorFormat(s))),  #392 (line in Coconut source)
    _view(  #394 (line in Coconut source)
        "<input ##{theId} name=#{name} *{attrs} type=color value=#{value}>", ident))  #395 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


if TYPE_CHECKING:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def _local_time(text: str, parts: _coconut.typing.Sequence[str]) -> Either[FormMessage, LocalTime]:  #400 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #402 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 2:  #402 (line in Coconut source)
            day = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            time = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #402 (line in Coconut source)
            return parseDate(day).__bind__(  #402 (line in Coconut source)
                lambda d: parseTime(time).__fmap__(_coconut_partial(LocalTime, d)))  #403 (line in Coconut source)
        return Left(MsgInvalidDatetimeFormat(text))  #405 (line in Coconut source)


#: datetimeLocalField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m LocalTime
else:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    @_coconut_match_params('2 text, parts', {"text": 'str', "parts": '_coconut.typing.Sequence[str]', "return": 'Either[FormMessage, LocalTime]'})  #400 (line in Coconut source)
    def _local_time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #400 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #400 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #400 (line in Coconut source)
        if not _coconut_match_check_1:  #402 (line in Coconut source)
            if _coconut_match_args_len == 2:  #402 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #402 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #402 (line in Coconut source)
                    _coconut_match_set_name_day = _coconut_match_temp_0[0]  #402 (line in Coconut source)
                    _coconut_match_set_name_time = _coconut_match_temp_0[1]  #402 (line in Coconut source)
                    if not _coconut_match_kwargs:  #402 (line in Coconut source)
                        _coconut_match_check_1 = True  #402 (line in Coconut source)
            if _coconut_match_check_1:  #402 (line in Coconut source)
                day = _coconut_match_set_name_day  #402 (line in Coconut source)
                time = _coconut_match_set_name_time  #402 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #402 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [day, time])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #402 (line in Coconut source)

                return _coconut_tail_call_of(parseDate(day).__bind__)(  #402 (line in Coconut source)
                    lambda d: parseTime(time).__fmap__(_coconut_partial(LocalTime, d)))  #403 (line in Coconut source)

        if not _coconut_match_check_1:  #405 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("text" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_args[0]  #405 (line in Coconut source)
                if not _coconut_match_kwargs:  #405 (line in Coconut source)
                    _coconut_match_check_1 = True  #405 (line in Coconut source)
            if _coconut_match_check_1:  #405 (line in Coconut source)
                text = _coconut_match_set_name_text  #405 (line in Coconut source)

                return _coconut_tail_call_of(Left)(MsgInvalidDatetimeFormat(text))  #405 (line in Coconut source)




        if _coconut_match_check_1 is False:  #400 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _local_time', _coconut_match_args, _coconut_match_kwargs)  #400 (line in Coconut source)




datetimeLocalField: Field[T.Any, LocalTime] = Field(  #409 (line in Coconut source)
    _coconut_lambda_partial(parseHelper, lambda s: _local_time(s, _re.split("[T ]", s))),  #410 (line in Coconut source)
    _view(  #411 (line in Coconut source)
        "<input type=datetime-local ##{theId} name=#{name} value=#{value} *{attrs} :isReq:required>",  #412 (line in Coconut source)
        show))  #413 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #409 (line in Coconut source)


# Yes or no:


_YES = _coconut_frozendict({"yes": True, "on": True, "true": True, "no": False, "false": False})  #421 (line in Coconut source)


if TYPE_CHECKING:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    def _bool(values: _coconut.typing.Sequence[str]) -> Either[FormMessage, Maybe[bool]]:  #424 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #426 (line in Coconut source)
        _coconut_case_item_0 = values  #426 (line in Coconut source)
        if _coconut.bool():  #426 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_0) == 0 or _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_0) >= 1)  #426 (line in Coconut source)
            return Right(nothing)  #426 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #427 (line in Coconut source)
        _coconut_case_item_1 = values  #427 (line in Coconut source)
        if _coconut.bool():  #427 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #427 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) >= 1  #427 (line in Coconut source)
            x = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #427 (line in Coconut source)
            return Right(Just(_YES[x])) if x in _YES else Left(MsgInvalidBool(x))  #428 (line in Coconut source)


        raise _coconut.NotImplementedError  #424 (line in Coconut source)
else:  #424 (line in Coconut source)
    @_coconut_tco  #424 (line in Coconut source)
    @_coconut_match_params('1 values', {"values": '_coconut.typing.Sequence[str]', "return": 'Either[FormMessage, Maybe[bool]]'})  #424 (line in Coconut source)
    def _bool(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #424 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #424 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #424 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #424 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #424 (line in Coconut source)
        if not _coconut_match_check_2:  #426 (line in Coconut source)
            if _coconut_match_args_len == 1:  #426 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #426 (line in Coconut source)
                if not _coconut_match_kwargs:  #426 (line in Coconut source)
                    _coconut_match_check_2 = True  #426 (line in Coconut source)
            _coconut_match_temp_2 = False  #426 (line in Coconut source)
            _coconut_match_temp_3 = False  #426 (line in Coconut source)
            if _coconut_match_check_2:  #426 (line in Coconut source)
                _coconut_match_check_2 = False  #426 (line in Coconut source)
                if not _coconut_match_check_2:  #426 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 0):  #426 (line in Coconut source)
                        _coconut_match_check_2 = True  #426 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #426 (line in Coconut source)
                        _coconut_match_temp_2 = True  #426 (line in Coconut source)

                if not _coconut_match_check_2:  #426 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_1) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0)):  #426 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_temp_1), _coconut_match_temp_1)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_1) is not _coconut.list else _coconut_match_temp_1  #426 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_4) >= 1:  #426 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_4[0]  #426 (line in Coconut source)
                            _coconut_match_check_2 = True  #426 (line in Coconut source)
                    if _coconut_match_check_2:  #426 (line in Coconut source)
                        _coconut_match_check_2 = False  #426 (line in Coconut source)
                        if not _coconut_match_check_2:  #426 (line in Coconut source)
                            if _coconut_match_temp_5 == "":  #426 (line in Coconut source)
                                _coconut_match_check_2 = True  #426 (line in Coconut source)

                        if not _coconut_match_check_2:  #426 (line in Coconut source)
                            if _coconut_match_temp_5 == "none":  #426 (line in Coconut source)
                                _coconut_match_check_2 = True  #426 (line in Coconut source)

                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types))):  #426 (line in Coconut source)
                        _coconut_match_temp_3 = True  #426 (line in Coconut source)

            if _coconut_match_check_2:  #426 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #426 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #426 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (_coconut_match_temp_2 or _coconut_match_temp_3):  #426 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] | ["" | "none", *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #426 (line in Coconut source)

                return _coconut_tail_call_of(Right)(nothing)  #426 (line in Coconut source)

        if not _coconut_match_check_2:  #427 (line in Coconut source)
            if _coconut_match_args_len == 1:  #427 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #427 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #427 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_6) >= 1:  #427 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #427 (line in Coconut source)
                        if not _coconut_match_kwargs:  #427 (line in Coconut source)
                            _coconut_match_check_2 = True  #427 (line in Coconut source)
            if _coconut_match_check_2:  #427 (line in Coconut source)
                x = _coconut_match_set_name_x  #427 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #427 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #427 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types))):  #427 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([x, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #427 (line in Coconut source)

                if x in _YES:  #428 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(Just(_YES[x]))  #428 (line in Coconut source)
                return _coconut_tail_call_of(Left)(MsgInvalidBool(x))  #428 (line in Coconut source)



        if _coconut_match_check_2 is False:  #424 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bool', _coconut_match_args, _coconut_match_kwargs)  #424 (line in Coconut source)




_BOOL = """
$if not isReq
    <input id=#{theId}-none *{attrs} type=radio name=#{name} value=none checked>
    <label for=#{theId}-none>_{none}
<input id=#{theId}-yes *{attrs} type=radio name=#{name} value=yes :isYes:checked>
<label for=#{theId}-yes>_{yes}
<input id=#{theId}-no *{attrs} type=radio name=#{name} value=no :isNo:checked>
<label for=#{theId}-no>_{no}
"""  #439 (line in Coconut source)


#: boolField :: (Monad m, RenderMessage (HandlerSite m) FormMessage) => Field m Bool
#: -- radio buttons for yes and no
boolField: Field[T.Any, bool] = Field(  #444 (line in Coconut source)
    lambda values, _files: pure(_bool(values)),  #445 (line in Coconut source)
    lambda theId, name, attrs, value, isReq: _view(  #446 (line in Coconut source)
        _BOOL,  #447 (line in Coconut source)
        str,  #448 (line in Coconut source)
        none=MsgSelectNone(),  #449 (line in Coconut source)
        yes=MsgBoolYes(),  #450 (line in Coconut source)
        no=MsgBoolNo(),  #451 (line in Coconut source)
        isYes=value == Right(True),  #452 (line in Coconut source)
        isNo=value == Right(False)  #453 (line in Coconut source)
    )(theId, name, attrs, value, isReq))  #454 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #444 (line in Coconut source)

#: checkBoxField :: Monad m => Field m Bool
#: -- where nothing is sent unless it's checked, so it can't be told from a form
#: --  without the field
checkBoxField: Field[T.Any, bool] = Field(  #460 (line in Coconut source)
    lambda values, _files: pure(Right(Just(list(values[:1]) in (["yes",], ["on",])))),  #461 (line in Coconut source)
    lambda theId, name, attrs, value, isReq: _view(  #462 (line in Coconut source)
        "<input id=#{theId} *{attrs} type=checkbox name=#{name} value=yes :isYes:checked>",  #463 (line in Coconut source)
        str,  #464 (line in Coconut source)
        isYes=value == Right(True)  #465 (line in Coconut source)
    )(theId, name, attrs, value, isReq))  #466 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #460 (line in Coconut source)


# Choices:


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #473 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #487 (line in Coconut source)
if TYPE_CHECKING:  #473 (line in Coconut source)
    class _coconut_data_fields_Option(_coconut.typing.Tuple['str', '_coconut_typevar_A_4', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_4]):  #473 (line in Coconut source)
        __match_args__ = ('optionDisplay', 'optionInternalValue', 'optionExternalValue')  #473 (line in Coconut source)
        def __new__(cls,  #473 (line in Coconut source)
            optionDisplay: 'str',  #474 (line in Coconut source)
            optionInternalValue: '_coconut_typevar_A_4',  #475 (line in Coconut source)
            optionExternalValue: 'str'):  #476 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #473 (line in Coconut source)
        @_coconut.property  #473 (line in Coconut source)
        def optionDisplay(self) -> 'str':  #473 (line in Coconut source)
            raise _coconut.NotImplementedError()  #473 (line in Coconut source)
        @_coconut.property  #473 (line in Coconut source)
        def optionInternalValue(self) -> '_coconut_typevar_A_4':  #473 (line in Coconut source)
            raise _coconut.NotImplementedError()  #473 (line in Coconut source)
        @_coconut.property  #473 (line in Coconut source)
        def optionExternalValue(self) -> 'str':  #473 (line in Coconut source)
            raise _coconut.NotImplementedError()  #473 (line in Coconut source)
else:  #473 (line in Coconut source)
    class _coconut_data_fields_Option(_coconut.NamedTuple("Option", [("optionDisplay", 'str'), ("optionInternalValue", '_coconut_typevar_A_4'), ("optionExternalValue", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_4]):  #473 (line in Coconut source)
        __slots__ = ()  #473 (line in Coconut source)
class Option(_coconut_data_fields_Option[_coconut_typevar_A_4], _coconut.typing.Generic[_coconut_typevar_A_4]):  #473 (line in Coconut source)
    """
    data Option a = Option
        { optionDisplay :: Text
        , optionInternalValue :: a
        , optionExternalValue :: Text
        }
    -- something to choose: what it says, its value, and what's sent for it
    """  #485 (line in Coconut source)

    __slots__ = ()  #473 (line in Coconut source)
    _coconut_is_data = True  #473 (line in Coconut source)
    __match_args__ = ('optionDisplay', 'optionInternalValue', 'optionExternalValue')  #473 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #473 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #473 (line in Coconut source)
    def __eq__(self, other):  #473 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #473 (line in Coconut source)
    def __hash__(self):  #473 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #473 (line in Coconut source)
    if not TYPE_CHECKING:  #473 (line in Coconut source)
        optionDisplay: str  #473 (line in Coconut source)
        optionInternalValue: _coconut_typevar_A_4  #473 (line in Coconut source)
        optionExternalValue: str  #473 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #473 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #473 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #473 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #473 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #473 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #473 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optionDisplay, optionInternalValue, optionExternalValue,) = _coconut.data_field_getters(3)  #473 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #473 (line in Coconut source)

    def __fmap__(self,  #487 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_0]) -> Option[_coconut_typevar_B_0]:  #489 (line in Coconut source)
        return Option(  #487 (line in Coconut source)
            self.optionDisplay,  #488 (line in Coconut source)
            func(self.optionInternalValue),  #489 (line in Coconut source)
            self.optionExternalValue)  #490 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optionDisplay', 'optionInternalValue', 'optionExternalValue'))  #487 (line in Coconut source)

_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #494 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #516 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_AnyOptionList: 'AnyOptionList[_coconut.typing.Any]'  #494 (line in Coconut source)
class _coconut_union_AnyOptionList(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_5]):  #494 (line in Coconut source)
    """
    data OptionList a
        = OptionList
            { olOptions :: [Option a]
            , olReadExternal :: Text -> Maybe a
            }
        | OptionListGrouped
            { olOptionsGrouped :: [(Text, [Option a])]
            , olReadExternalGrouped :: Text -> Maybe a
            }
    -- all that can be chosen, perhaps in groups with a label each, and a
    --  function from what's sent
    """  #507 (line in Coconut source)
    __slots__ = ()  #494 (line in Coconut source)
    if TYPE_CHECKING:  #494 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_AnyOptionList[_coconut.typing.Any]], ...]]'  #494 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_AnyOptionList[_coconut.typing.Any]]]'  #494 (line in Coconut source)
    else:  #494 (line in Coconut source)
        _coconut_union_variants = ('OptionList', 'OptionListGrouped')  #494 (line in Coconut source)

    if TYPE_CHECKING:  #516 (line in Coconut source)
        def __fmap__(self: _coconut.typing.Union[OptionList[_coconut_typevar_A_5], OptionListGrouped[_coconut_typevar_A_5]], func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_1]) -> AnyOptionList[_coconut_typevar_B_1]:  # pyright: ignore[reportGeneralTypeIssues]  #516 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #516 (line in Coconut source)
                if _coconut.isinstance(self, OptionList) or _coconut.isinstance(self, OptionListGrouped):  #516 (line in Coconut source)
                    pass  #516 (line in Coconut source)
                else:  #516 (line in Coconut source)
                    _coconut.match_must_be_total(self)  #516 (line in Coconut source)
            if _coconut.isinstance(self, OptionList):  #518 (line in Coconut source)
                _coconut_case_options_0 = self.olOptions  #518 (line in Coconut source)
                _coconut_case_read_0 = self.olReadExternal  #518 (line in Coconut source)
                return OptionList(  #518 (line in Coconut source)
                    [o.__fmap__(func) for o in _coconut_case_options_0],  #519 (line in Coconut source)
                    lambda s: _coconut_case_read_0(s).__fmap__(func))  #520 (line in Coconut source)
            if _coconut.isinstance(self, OptionListGrouped):  #522 (line in Coconut source)
                groups = self.olOptionsGrouped  #522 (line in Coconut source)
                _coconut_case_read_1 = self.olReadExternalGrouped  #522 (line in Coconut source)
                return OptionListGrouped([  #522 (line in Coconut source)
                        (name, [o.__fmap__(func) for o in options])  #524 (line in Coconut source)
                        for name, options in groups],  #525 (line in Coconut source)
                    lambda s: _coconut_case_read_1(s).__fmap__(func))  #527 (line in Coconut source)


            raise _coconut.NotImplementedError  #516 (line in Coconut source)
    else:  #516 (line in Coconut source)
        @_coconut_match_params('1 self, func')  #516 (line in Coconut source)
        def __fmap__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #516 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #516 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #516 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #516 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #516 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #516 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #516 (line in Coconut source)
            if not _coconut_match_check_3:  #518 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #518 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #518 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #518 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #518 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, OptionList):  #518 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is OptionList and _coconut.len(_coconut_match_temp_7) == 2 else _coconut_match_data_fields(_coconut_match_temp_7, OptionList, 'OptionList', 2)  #518 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_8  #518 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #518 (line in Coconut source)
                            _coconut_match_set_name_options = _coconut_match_temp_9[0]  #518 (line in Coconut source)
                            _coconut_match_set_name_read = _coconut_match_temp_9[1]  #518 (line in Coconut source)
                            if not _coconut_match_kwargs:  #518 (line in Coconut source)
                                _coconut_match_check_3 = True  #518 (line in Coconut source)
                if _coconut_match_check_3:  #518 (line in Coconut source)
                    options = _coconut_match_set_name_options  #518 (line in Coconut source)
                    read = _coconut_match_set_name_read  #518 (line in Coconut source)
                    func = _coconut_match_set_name_func  #518 (line in Coconut source)

                    return OptionList(  #518 (line in Coconut source)
                        [o.__fmap__(func) for o in options],  #519 (line in Coconut source)
                        lambda s: read(s).__fmap__(func))  #520 (line in Coconut source)

            if not _coconut_match_check_3:  #522 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #522 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)):  #522 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #522 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #522 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, OptionListGrouped):  #522 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is OptionListGrouped and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, OptionListGrouped, 'OptionListGrouped', 2)  #522 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_11  #522 (line in Coconut source)
                        if _coconut_match_temp_12 is not None:  #522 (line in Coconut source)
                            _coconut_match_set_name_groups = _coconut_match_temp_12[0]  #522 (line in Coconut source)
                            _coconut_match_set_name_read = _coconut_match_temp_12[1]  #522 (line in Coconut source)
                            if not _coconut_match_kwargs:  #522 (line in Coconut source)
                                _coconut_match_check_3 = True  #522 (line in Coconut source)
                if _coconut_match_check_3:  #522 (line in Coconut source)
                    groups = _coconut_match_set_name_groups  #522 (line in Coconut source)
                    read = _coconut_match_set_name_read  #522 (line in Coconut source)
                    func = _coconut_match_set_name_func  #522 (line in Coconut source)

                    return OptionListGrouped([  #522 (line in Coconut source)
                            (name, [o.__fmap__(func) for o in options])  #524 (line in Coconut source)
                            for name, options in groups],  #525 (line in Coconut source)
                        lambda s: read(s).__fmap__(func))  #527 (line in Coconut source)



            if _coconut_match_check_3 is False:  #516 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __fmap__[B]', _coconut_match_args, _coconut_match_kwargs)  #516 (line in Coconut source)




    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #494 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_AnyOptionList = _coconut.class_named(_coconut_py_str('AnyOptionList'))(_coconut_union_AnyOptionList)  #494 (line in Coconut source)
if TYPE_CHECKING:  #508 (line in Coconut source)
    class _coconut_data_fields_OptionList(_coconut.typing.Tuple['_coconut.typing.Sequence[Option[_coconut_typevar_A_5]]', '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #508 (line in Coconut source)
        __match_args__ = ('olOptions', 'olReadExternal')  #508 (line in Coconut source)
        def __new__(cls, olOptions: '_coconut.typing.Sequence[Option[_coconut_typevar_A_5]]', olReadExternal: '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]'):  #508 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #508 (line in Coconut source)
        @_coconut.property  #508 (line in Coconut source)
        def olOptions(self) -> '_coconut.typing.Sequence[Option[_coconut_typevar_A_5]]':  #508 (line in Coconut source)
            raise _coconut.NotImplementedError()  #508 (line in Coconut source)
        @_coconut.property  #508 (line in Coconut source)
        def olReadExternal(self) -> '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]':  #508 (line in Coconut source)
            raise _coconut.NotImplementedError()  #508 (line in Coconut source)
else:  #508 (line in Coconut source)
    class _coconut_data_fields_OptionList(_coconut.NamedTuple("OptionList", [("olOptions", '_coconut.typing.Sequence[Option[_coconut_typevar_A_5]]'), ("olReadExternal", '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #508 (line in Coconut source)
        __slots__ = ()  #508 (line in Coconut source)
class OptionList(_coconut_union_AnyOptionList[_coconut_typevar_A_5], _coconut_data_fields_OptionList[_coconut_typevar_A_5], _coconut.union_variant):  #508 (line in Coconut source)
    __slots__ = ()  #508 (line in Coconut source)
    _coconut_is_data = True  #508 (line in Coconut source)
    __match_args__ = ('olOptions', 'olReadExternal')  #508 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #508 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #508 (line in Coconut source)
    def __eq__(self, other):  #508 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #508 (line in Coconut source)
    def __hash__(self):  #508 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #508 (line in Coconut source)
    if not TYPE_CHECKING:  #508 (line in Coconut source)
        olOptions: _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]  #508 (line in Coconut source)
        olReadExternal: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]  #508 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #508 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #508 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #508 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #508 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #508 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #508 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (olOptions, olReadExternal,) = _coconut.data_field_getters(2)  #508 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #508 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('olOptions', 'olReadExternal'))  #508 (line in Coconut source)

if TYPE_CHECKING:  #510 (line in Coconut source)
    class _coconut_data_fields_OptionListGrouped(_coconut.typing.Tuple['_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]])]', '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #510 (line in Coconut source)
        __match_args__ = ('olOptionsGrouped', 'olReadExternalGrouped')  #510 (line in Coconut source)
        def __new__(cls,  #510 (line in Coconut source)
            olOptionsGrouped: '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]])]',  #511 (line in Coconut source)
            olReadExternalGrouped: '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]'):  #512 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #510 (line in Coconut source)
        @_coconut.property  #510 (line in Coconut source)
        def olOptionsGrouped(self) -> '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]])]':  #510 (line in Coconut source)
            raise _coconut.NotImplementedError()  #510 (line in Coconut source)
        @_coconut.property  #510 (line in Coconut source)
        def olReadExternalGrouped(self) -> '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]':  #510 (line in Coconut source)
            raise _coconut.NotImplementedError()  #510 (line in Coconut source)
else:  #510 (line in Coconut source)
    class _coconut_data_fields_OptionListGrouped(_coconut.NamedTuple("OptionListGrouped", [("olOptionsGrouped", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]])]'), ("olReadExternalGrouped", '_coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #510 (line in Coconut source)
        __slots__ = ()  #510 (line in Coconut source)
class OptionListGrouped(_coconut_union_AnyOptionList[_coconut_typevar_A_5], _coconut_data_fields_OptionListGrouped[_coconut_typevar_A_5], _coconut.union_variant):  #510 (line in Coconut source)
    __slots__ = ()  #510 (line in Coconut source)
    _coconut_is_data = True  #510 (line in Coconut source)
    __match_args__ = ('olOptionsGrouped', 'olReadExternalGrouped')  #510 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #510 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #510 (line in Coconut source)
    def __eq__(self, other):  #510 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #510 (line in Coconut source)
    def __hash__(self):  #510 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #510 (line in Coconut source)
    if not TYPE_CHECKING:  #510 (line in Coconut source)
        olOptionsGrouped: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_5]]])]  #510 (line in Coconut source)
        olReadExternalGrouped: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_5]]  #510 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #510 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #510 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #510 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #510 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #510 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #510 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (olOptionsGrouped, olReadExternalGrouped,) = _coconut.data_field_getters(2)  #510 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #510 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('olOptionsGrouped', 'olReadExternalGrouped'))  #510 (line in Coconut source)

if TYPE_CHECKING:  #494 (line in Coconut source)
    AnyOptionList: _coconut.typing.TypeAlias = _coconut.typing.Union[OptionList[_coconut_typevar_A_5], OptionListGrouped[_coconut_typevar_A_5]]  #494 (line in Coconut source)
else:  #494 (line in Coconut source)
    _coconut_union_AnyOptionList.__union_variants__ = (OptionList, OptionListGrouped)  #494 (line in Coconut source)
    _coconut_union_AnyOptionList.__union__ = _coconut_union_AnyOptionList  #494 (line in Coconut source)
    AnyOptionList = _coconut_union_AnyOptionList  #494 (line in Coconut source)

if TYPE_CHECKING:  #531 (line in Coconut source)
    def _flattened(options: AnyOptionList[T.Any]) -> _coconut.typing.Sequence[Option[T.Any]]:  #531 (line in Coconut source)
        """The options of any list, whatever groups they're in."""  #531 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #531 (line in Coconut source)
            if _coconut.isinstance(options, OptionList) or _coconut.isinstance(options, OptionListGrouped):  #531 (line in Coconut source)
                pass  #531 (line in Coconut source)
            else:  #531 (line in Coconut source)
                _coconut.match_must_be_total(options)  #531 (line in Coconut source)
        if _coconut.isinstance(options, OptionList):  #534 (line in Coconut source)
            _coconut_case_options_1 = options.olOptions  #534 (line in Coconut source)
            return _coconut_case_options_1  #534 (line in Coconut source)
        if _coconut.isinstance(options, OptionListGrouped):  #535 (line in Coconut source)
            groups = options.olOptionsGrouped  #535 (line in Coconut source)
            return [o for _, options in groups for o in options]  #535 (line in Coconut source)


        raise _coconut.NotImplementedError  #531 (line in Coconut source)
else:  #531 (line in Coconut source)
    @_coconut_match_params('1 options', {"options": 'AnyOptionList[T.Any]', "return": '_coconut.typing.Sequence[Option[T.Any]]'})  #531 (line in Coconut source)
    def _flattened(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #531 (line in Coconut source)
        """The options of any list, whatever groups they're in."""  #531 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #531 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #531 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #531 (line in Coconut source)
        if not _coconut_match_check_4:  #534 (line in Coconut source)
            if _coconut_match_args_len == 1:  #534 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #534 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, OptionList):  #534 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is OptionList and _coconut.len(_coconut_match_temp_13) == 2 else _coconut_match_data_fields(_coconut_match_temp_13, OptionList, 'OptionList', 2)  #534 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #534 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_14[0]  #534 (line in Coconut source)
                        if not _coconut_match_kwargs:  #534 (line in Coconut source)
                            _coconut_match_check_4 = True  #534 (line in Coconut source)
            if _coconut_match_check_4:  #534 (line in Coconut source)
                options = _coconut_match_set_name_options  #534 (line in Coconut source)

                return options  #534 (line in Coconut source)

        if not _coconut_match_check_4:  #535 (line in Coconut source)
            if _coconut_match_args_len == 1:  #535 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #535 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, OptionListGrouped):  #535 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is OptionListGrouped and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, OptionListGrouped, 'OptionListGrouped', 2)  #535 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #535 (line in Coconut source)
                        _coconut_match_set_name_groups = _coconut_match_temp_16[0]  #535 (line in Coconut source)
                        if not _coconut_match_kwargs:  #535 (line in Coconut source)
                            _coconut_match_check_4 = True  #535 (line in Coconut source)
            if _coconut_match_check_4:  #535 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #535 (line in Coconut source)

                return [o for _, options in groups for o in options]  #535 (line in Coconut source)



        if _coconut_match_check_4 is False:  #531 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flattened', _coconut_match_args, _coconut_match_kwargs)  #531 (line in Coconut source)




if TYPE_CHECKING:  #538 (line in Coconut source)
    @_coconut_tco  #538 (line in Coconut source)
    def _read_external(options: AnyOptionList[T.Any], s: str) -> Maybe[T.Any]:  #538 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #538 (line in Coconut source)
            if _coconut.isinstance(options, OptionList) or _coconut.isinstance(options, OptionListGrouped):  #538 (line in Coconut source)
                pass  #538 (line in Coconut source)
            else:  #538 (line in Coconut source)
                _coconut.match_must_be_total(options)  #538 (line in Coconut source)
        if _coconut.isinstance(options, OptionList):  #540 (line in Coconut source)
            _coconut_case_read_2 = options.olReadExternal  #540 (line in Coconut source)
            return _coconut_case_read_2(s)  #540 (line in Coconut source)
        if _coconut.isinstance(options, OptionListGrouped):  #541 (line in Coconut source)
            _coconut_case_read_3 = options.olReadExternalGrouped  #541 (line in Coconut source)
            return _coconut_case_read_3(s)  #541 (line in Coconut source)


        raise _coconut.NotImplementedError  #538 (line in Coconut source)
else:  #538 (line in Coconut source)
    @_coconut_tco  #538 (line in Coconut source)
    @_coconut_match_params('1 options, s', {"options": 'AnyOptionList[T.Any]', "s": 'str', "return": 'Maybe[T.Any]'})  #538 (line in Coconut source)
    def _read_external(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #538 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #538 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #538 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #538 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #538 (line in Coconut source)
        if not _coconut_match_check_5:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #540 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #540 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, OptionList):  #540 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_17 if _coconut_type(_coconut_match_temp_17) is OptionList and _coconut.len(_coconut_match_temp_17) == 2 else _coconut_match_data_fields(_coconut_match_temp_17, OptionList, 'OptionList', 2)  #540 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_18  #540 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #540 (line in Coconut source)
                        _coconut_match_set_name_read = _coconut_match_temp_19[1]  #540 (line in Coconut source)
                        if not _coconut_match_kwargs:  #540 (line in Coconut source)
                            _coconut_match_check_5 = True  #540 (line in Coconut source)
            if _coconut_match_check_5:  #540 (line in Coconut source)
                read = _coconut_match_set_name_read  #540 (line in Coconut source)
                s = _coconut_match_set_name_s  #540 (line in Coconut source)

                return _coconut_tail_call_of(read)(s)  #540 (line in Coconut source)

        if not _coconut_match_check_5:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #541 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #541 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #541 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #541 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, OptionListGrouped):  #541 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is OptionListGrouped and _coconut.len(_coconut_match_temp_20) == 2 else _coconut_match_data_fields(_coconut_match_temp_20, OptionListGrouped, 'OptionListGrouped', 2)  #541 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_21  #541 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #541 (line in Coconut source)
                        _coconut_match_set_name_read = _coconut_match_temp_22[1]  #541 (line in Coconut source)
                        if not _coconut_match_kwargs:  #541 (line in Coconut source)
                            _coconut_match_check_5 = True  #541 (line in Coconut source)
            if _coconut_match_check_5:  #541 (line in Coconut source)
                read = _coconut_match_set_name_read  #541 (line in Coconut source)
                s = _coconut_match_set_name_s  #541 (line in Coconut source)

                return _coconut_tail_call_of(read)(s)  #541 (line in Coconut source)



        if _coconut_match_check_5 is False:  #538 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_external', _coconut_match_args, _coconut_match_kwargs)  #538 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #544 (line in Coconut source)

def _reader(options: _coconut.typing.Sequence[Option[_coconut_typevar_A_6]]) -> _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_6]]:  #544 (line in Coconut source)
    _coconut_where_found_0 = {o.optionExternalValue: o.optionInternalValue for o in options}  #546 (line in Coconut source)


    return (lambda s: Just(_coconut_where_found_0[s]) if s in _coconut_where_found_0 else nothing)  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reader)  #544 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #549 (line in Coconut source)

def mkOptionList(options: _coconut.typing.Sequence[Option[_coconut_typevar_A_7]]) -> AnyOptionList[_coconut_typevar_A_7]:  #549 (line in Coconut source)
    """
    mkOptionList :: [Option a] -> OptionList a
    """  #552 (line in Coconut source)
    return OptionList(options, _reader(options))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkOptionList)  #549 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #556 (line in Coconut source)

def mkOptionListGrouped(groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[Option[_coconut_typevar_A_8]]])]) -> AnyOptionList[_coconut_typevar_A_8]:  #556 (line in Coconut source)
    """
    mkOptionListGrouped :: [(Text, [Option a])] -> OptionList a
    """  #559 (line in Coconut source)
    return OptionListGrouped(groups, _reader([o for _, options in groups for o in options]))  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkOptionListGrouped)  #556 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #563 (line in Coconut source)

@_coconut_tco  #568 (line in Coconut source)
def optionsPairs(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_9])]) -> HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_9]]:  #563 (line in Coconut source)
    """
    optionsPairs :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => [(msg, a)] -> m (OptionList a)
    -- from what each value says, which can be any message. Their numbers, from
    --  1, are what's sent.
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(getMessageRender.__fmap__)(lambda render: mkOptionList([  #569 (line in Coconut source)
        Option(render(msg), x, str(i)) for i, (msg, x) in enumerate(pairs, 1)]))  #570 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsPairs)  #563 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #574 (line in Coconut source)

@_coconut_tco  #579 (line in Coconut source)
def optionsPairsGrouped(  #574 (line in Coconut source)
    groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_10])]])]  #575 (line in Coconut source)
    ) -> HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_10]]:  #576 (line in Coconut source)
    """
    optionsPairsGrouped :: (MonadHandler m, RenderMessage (HandlerSite m) msg) => [(msg, [(msg, a)])] -> m (OptionList a)
    """  #579 (line in Coconut source)
    return _coconut_tail_call_of(getMessageRender.__fmap__)(lambda render: mkOptionListGrouped([  #580 (line in Coconut source)
        (render(name), [  #581 (line in Coconut source)
            Option(render(msg), x, str(i)) for i, (msg, x) in enumerate(pairs, start)])  #582 (line in Coconut source)
        for start, (name, pairs) in zip(  #584 (line in Coconut source)
            scan(lambda n, group: n + len(group[1]), groups, 1), groups)]))  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsPairsGrouped)  #574 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #590 (line in Coconut source)

@_coconut_tco  #594 (line in Coconut source)
def optionsEnum(tp: TypeForm[_coconut_typevar_A_11]) -> HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_11]]:  #590 (line in Coconut source)
    """
    optionsEnum :: (MonadHandler m, Show a, Enum a, Bounded a) => m (OptionList a)
    -- every value of a type, as it's shown
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(optionsPairs)([(show(x), x) for x in _every(tp)])  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsEnum)  #590 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #598 (line in Coconut source)

def _every(tp: TypeForm[_coconut_typevar_A_12]) -> _coconut.typing.Sequence[_coconut_typevar_A_12]:  #598 (line in Coconut source)
    return list(  #598 (line in Coconut source)
        enumFromTo(minBound(tp), maxBound(tp)))  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_every)  #598 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #604 (line in Coconut source)
_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #604 (line in Coconut source)

@do  #603 (line in Coconut source)
@_coconut_lazy_annotated  #604 (line in Coconut source)
async def _options_from(  #604 (line in Coconut source)
    entity: type[_coconut_typevar_R_0],  #605 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_0]],  #606 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_0]],  #607 (line in Coconut source)
    display: _coconut.typing.Callable[[_coconut_typevar_R_0], T.Any],  #608 (line in Coconut source)
    value_of: _coconut.typing.Callable[[Entity[_coconut_typevar_R_0]], _coconut_typevar_A_13]  #609 (line in Coconut source)
    ) -> HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_13]]:  #610 (line in Coconut source)
    render = await getMessageRender  #611 (line in Coconut source)
    found = await runDB(selectList(entity, filters, opts))  #612 (line in Coconut source)
    return HandlerFor.__pure__(mkOptionList([  #613 (line in Coconut source)
        Option(  #614 (line in Coconut source)
            render(display(row.entityVal)),  #615 (line in Coconut source)
            value_of(row),  #616 (line in Coconut source)
            toPathPiece(row.entityKey))  #617 (line in Coconut source)
        for row in found]))  #619 (line in Coconut source)



_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #623 (line in Coconut source)

@_coconut_tco  #634 (line in Coconut source)
def optionsPersist(  #623 (line in Coconut source)
    entity: type[_coconut_typevar_R_1],  #624 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_1]],  #625 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_1]],  #626 (line in Coconut source)
    display: _coconut.typing.Callable[[_coconut_typevar_R_1], T.Any]  #627 (line in Coconut source)
    ) -> HandlerFor[T.Any, AnyOptionList[Entity[_coconut_typevar_R_1]]]:  #628 (line in Coconut source)
    """
    optionsPersist ::
        (YesodPersist site, RenderMessage site msg, ...)
        => [Filter a] -> [SelectOpt a] -> (a -> msg) -> HandlerFor site (OptionList (Entity a))
    -- a choice of an entity's rows
    """  #634 (line in Coconut source)
    return _coconut_tail_call_of(_options_from)(entity, filters, opts, display, ident)  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsPersist)  #623 (line in Coconut source)


_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #638 (line in Coconut source)

@_coconut_tco  #648 (line in Coconut source)
def optionsPersistKey(  #638 (line in Coconut source)
    entity: type[_coconut_typevar_R_2],  #639 (line in Coconut source)
    filters: _coconut.typing.Sequence[Filter[_coconut_typevar_R_2]],  #640 (line in Coconut source)
    opts: _coconut.typing.Sequence[SelectOpt[_coconut_typevar_R_2]],  #641 (line in Coconut source)
    display: _coconut.typing.Callable[[_coconut_typevar_R_2], T.Any]  #642 (line in Coconut source)
    ) -> HandlerFor[T.Any, AnyOptionList[Key[_coconut_typevar_R_2]]]:  #643 (line in Coconut source)
    """
    optionsPersistKey ::
        (YesodPersist site, RenderMessage site msg, ...)
        => [Filter a] -> [SelectOpt a] -> (a -> msg) -> HandlerFor site (OptionList (Key a))
    """  #648 (line in Coconut source)
    return _coconut_tail_call_of(_options_from)(entity, filters, opts, display, ((lambda _coconut_obj: _coconut_obj.entityKey) if TYPE_CHECKING else _coconut.operator.attrgetter("entityKey")))  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionsPersistKey)  #638 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _sent_for(options: _coconut.typing.Sequence[Option[T.Any]], value: Either[str, T.Any]) -> str:  #652 (line in Coconut source)
    """What's sent for a value, or what was sent instead of one."""  #653 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #654 (line in Coconut source)
        ident,  #655 (line in Coconut source)
        lambda x: next(  #656 (line in Coconut source)
            (o.optionExternalValue for o in options if o.optionInternalValue == x), ""),  #657 (line in Coconut source)
        value)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent_for)  #652 (line in Coconut source)


if TYPE_CHECKING:  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    def _selected(options: AnyOptionList[T.Any], values: _coconut.typing.Sequence[str]) -> Either[FormMessage, Maybe[T.Any]]:  #663 (line in Coconut source)
        """What was chosen."""  #663 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #669 (line in Coconut source)
        _coconut_case_item_2 = values  #669 (line in Coconut source)
        if _coconut.bool():  #669 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_2) == 0 or _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes)) and _coconut.len(_coconut_case_item_2) >= 1)  #669 (line in Coconut source)
            return Right(nothing)  #669 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #670 (line in Coconut source)
        _coconut_case_item_3 = values  #670 (line in Coconut source)
        if _coconut.bool():  #670 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #670 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 1  #670 (line in Coconut source)
            x = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #670 (line in Coconut source)
            return maybe(Left(MsgInvalidEntry(x)), lambda y: Right(Just(y)), _read_external(options, x))  #671 (line in Coconut source)


        #: the widgets that a field of choices is made of: what goes around all of it,
        #:  given its id, name, and attributes; the choice of nothing, given the id, the
        #:  name, and whether it's chosen; and any other one, given the id, name, and
        #:  attributes, what's sent, whether it's chosen, and what it says
        raise _coconut.NotImplementedError  #663 (line in Coconut source)
else:  #663 (line in Coconut source)
    @_coconut_tco  #663 (line in Coconut source)
    @_coconut_match_params('2 options, values', {"options": 'AnyOptionList[T.Any]', "values": '_coconut.typing.Sequence[str]', "return": 'Either[FormMessage, Maybe[T.Any]]'})  #663 (line in Coconut source)
    def _selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #663 (line in Coconut source)
        """What was chosen."""  #663 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #663 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #663 (line in Coconut source)

        _coconut_match_iterators_1 = _coconut_match_iterators()  #663 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #663 (line in Coconut source)
        if not _coconut_match_check_6:  #669 (line in Coconut source)
            if _coconut_match_args_len == 2:  #669 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #669 (line in Coconut source)
                if not _coconut_match_kwargs:  #669 (line in Coconut source)
                    _coconut_match_check_6 = True  #669 (line in Coconut source)
            _coconut_match_temp_24 = False  #669 (line in Coconut source)
            _coconut_match_temp_25 = False  #669 (line in Coconut source)
            if _coconut_match_check_6:  #669 (line in Coconut source)
                _coconut_match_check_6 = False  #669 (line in Coconut source)
                if not _coconut_match_check_6:  #669 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_23) == 0):  #669 (line in Coconut source)
                        _coconut_match_check_6 = True  #669 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #669 (line in Coconut source)
                        _coconut_match_temp_24 = True  #669 (line in Coconut source)

                if not _coconut_match_check_6:  #669 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_temp_23) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_23, "ndim", 1) != 0)):  #669 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_temp_23), _coconut_match_temp_23)) if TYPE_CHECKING or _coconut_type(_coconut_match_temp_23) is not _coconut.list else _coconut_match_temp_23  #669 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_26) >= 1:  #669 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26[0]  #669 (line in Coconut source)
                            _coconut_match_check_6 = True  #669 (line in Coconut source)
                    if _coconut_match_check_6:  #669 (line in Coconut source)
                        _coconut_match_check_6 = False  #669 (line in Coconut source)
                        if not _coconut_match_check_6:  #669 (line in Coconut source)
                            if _coconut_match_temp_27 == "":  #669 (line in Coconut source)
                                _coconut_match_check_6 = True  #669 (line in Coconut source)

                        if not _coconut_match_check_6:  #669 (line in Coconut source)
                            if _coconut_match_temp_27 == "none":  #669 (line in Coconut source)
                                _coconut_match_check_6 = True  #669 (line in Coconut source)

                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and (not _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types))):  #669 (line in Coconut source)
                        _coconut_match_temp_25 = True  #669 (line in Coconut source)

            if _coconut_match_check_6:  #669 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #669 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #669 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (_coconut_match_temp_24 or _coconut_match_temp_25):  #669 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [] | ["" | "none", *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #669 (line in Coconut source)

                return _coconut_tail_call_of(Right)(nothing)  #669 (line in Coconut source)

        if not _coconut_match_check_6:  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("options" not in _coconut_match_kwargs):  #670 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #670 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut_match_args[0]  #670 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #670 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_28) >= 1:  #670 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #670 (line in Coconut source)
                        if not _coconut_match_kwargs:  #670 (line in Coconut source)
                            _coconut_match_check_6 = True  #670 (line in Coconut source)
            if _coconut_match_check_6:  #670 (line in Coconut source)
                options = _coconut_match_set_name_options  #670 (line in Coconut source)
                x = _coconut_match_set_name_x  #670 (line in Coconut source)
                if _coconut_match_iterators_1 and not TYPE_CHECKING:  #670 (line in Coconut source)
                    _coconut_match_iterators_1.clear()  #670 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #670 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(options, [x, *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #670 (line in Coconut source)

                return _coconut_tail_call_of(maybe)(Left(MsgInvalidEntry(x)), lambda y: Right(Just(y)), _read_external(options, x))  #671 (line in Coconut source)







        if _coconut_match_check_6 is False:  #663 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _selected', _coconut_match_args, _coconut_match_kwargs)  #663 (line in Coconut source)




if TYPE_CHECKING:  #678 (line in Coconut source)
    _Outside = _coconut.TypeAliasType("_Outside", '_coconut.typing.Callable[[str, str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], WidgetFor[T.Any, Unit]], WidgetFor[T.Any, Unit]]')  # type: _coconut.typing.TypeAlias  #678 (line in Coconut source)
else:  #678 (line in Coconut source)
    _Outside = _coconut_type_alias('_Outside', '_coconut.typing.Callable[[str, str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], WidgetFor[T.Any, Unit]], WidgetFor[T.Any, Unit]]', _coconut.globals())  #678 (line in Coconut source)

if TYPE_CHECKING:  #681 (line in Coconut source)
    _OnNone = _coconut.TypeAliasType("_OnNone", '_coconut.typing.Callable[[str, str, bool], WidgetFor[T.Any, Unit]]')  # type: _coconut.typing.TypeAlias  #681 (line in Coconut source)
else:  #681 (line in Coconut source)
    _OnNone = _coconut_type_alias('_OnNone', '_coconut.typing.Callable[[str, str, bool], WidgetFor[T.Any, Unit]]', _coconut.globals())  #681 (line in Coconut source)

if TYPE_CHECKING:  #682 (line in Coconut source)
    _OnOption = _coconut.TypeAliasType("_OnOption", '_coconut.typing.Callable[[str, str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], str, bool, str], WidgetFor[T.Any, Unit]]')  # type: _coconut.typing.TypeAlias  #682 (line in Coconut source)
else:  #682 (line in Coconut source)
    _OnOption = _coconut_type_alias('_OnOption', '_coconut.typing.Callable[[str, str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])], str, bool, str], WidgetFor[T.Any, Unit]]', _coconut.globals())  #682 (line in Coconut source)



_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #687 (line in Coconut source)

@_coconut_tco  #704 (line in Coconut source)
def selectFieldHelper(  #687 (line in Coconut source)
    outside: _Outside,  #688 (line in Coconut source)
    on_none: _OnNone,  #689 (line in Coconut source)
    on_option: _OnOption,  #690 (line in Coconut source)
    on_group: Maybe[_coconut.typing.Callable[[str], WidgetFor[T.Any, Unit]]],  #691 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_14]]  #692 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_14]:  #693 (line in Coconut source)
    """
    selectFieldHelper ::
        (Eq a, RenderMessage site FormMessage)
        => (Text -> Text -> [(Text, Text)] -> WidgetFor site () -> WidgetFor site ())
        -> (Text -> Text -> Bool -> WidgetFor site ())
        -> (Text -> Text -> [(Text, Text)] -> Text -> Bool -> Text -> WidgetFor site ())
        -> Maybe (Text -> WidgetFor site ())
        -> HandlerFor site (OptionList a) -> Field (HandlerFor site) a
    -- a field of choices that looks like something else: what's around it, and
    --  each choice. The choice of nothing is only there if it's not required.
    """  #704 (line in Coconut source)
    return _coconut_tail_call_of(Field)(  #705 (line in Coconut source)
        lambda values, _files: options.__fmap__(_coconut_complex_partial(_selected, {1: values}, 2, ())),  #706 (line in Coconut source)
        lambda theId, name, attrs, value, isReq: outside(  #707 (line in Coconut source)
            theId,  #708 (line in Coconut source)
            name,  #709 (line in Coconut source)
            attrs,  #710 (line in Coconut source)
            (bind)(handlerToWidget(options), (lambda found: mconcat([  #711 (line in Coconut source)
                WidgetFor.__pure__(()),  #712 (line in Coconut source)
                *([] if isReq else [on_none(  #713 (line in Coconut source)
                    theId,  #714 (line in Coconut source)
                    name,  #715 (line in Coconut source)
                    _sent_for(_flattened(found), value)  #716 (line in Coconut source)
                    not in map(((lambda _coconut_obj: _coconut_obj.optionExternalValue) if TYPE_CHECKING else _coconut.operator.attrgetter("optionExternalValue")), _flattened(found))),]),  #717 (line in Coconut source)
                *_choices(  #719 (line in Coconut source)
                    on_group,  #720 (line in Coconut source)
                    _coconut_partial(on_option,  #721 (line in Coconut source)
                        theId,  #722 (line in Coconut source)
                        name,  #723 (line in Coconut source)
                        [("required", "required"), *attrs] if isReq else attrs),  #724 (line in Coconut source)
                    _sent_for(_flattened(found), value),  #726 (line in Coconut source)
                    found)])))))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFieldHelper)  #687 (line in Coconut source)


if TYPE_CHECKING:  #734 (line in Coconut source)
    def _choices(on_group: Maybe[_coconut.typing.Callable[[str], WidgetFor[T.Any, Unit]]], on_option: _coconut.typing.Callable[[str, bool, str], WidgetFor[T.Any, Unit]], chosen: str, options: AnyOptionList[T.Any]) -> _coconut.typing.Sequence[WidgetFor[T.Any, Unit]]:  #734 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #734 (line in Coconut source)
            if _coconut.isinstance(options, OptionList) or _coconut.isinstance(options, OptionListGrouped):  #734 (line in Coconut source)
                pass  #734 (line in Coconut source)
            else:  #734 (line in Coconut source)
                _coconut.match_must_be_total(options)  #734 (line in Coconut source)
        if _coconut.isinstance(options, OptionList):  #741 (line in Coconut source)
            _coconut_case_options_2 = options.olOptions  #742 (line in Coconut source)
            return [on_option(  #742 (line in Coconut source)
                    o.optionExternalValue, o.optionExternalValue == chosen, o.optionDisplay)  #743 (line in Coconut source)
                for o in _coconut_case_options_2]  #745 (line in Coconut source)
        if _coconut.isinstance(options, OptionListGrouped):  #747 (line in Coconut source)
            groups = options.olOptionsGrouped  #748 (line in Coconut source)
            read = options.olReadExternalGrouped  #748 (line in Coconut source)
            return [widget  #748 (line in Coconut source)
                for name, options in groups  #749 (line in Coconut source)
                for widget in [  #750 (line in Coconut source)
                    *maybe([], lambda func: [func(name),], on_group),  #751 (line in Coconut source)
                    *_choices(on_group, on_option, chosen, OptionList(options, read))]]  #752 (line in Coconut source)


        raise _coconut.NotImplementedError  #734 (line in Coconut source)
else:  #734 (line in Coconut source)
    @_coconut_match_params('4 on_group, on_option, chosen, options', {"on_group": 'Maybe[_coconut.typing.Callable[[str], WidgetFor[T.Any, Unit]]]', "on_option": '_coconut.typing.Callable[[str, bool, str], WidgetFor[T.Any, Unit]]', "chosen": 'str', "options": 'AnyOptionList[T.Any]', "return": '_coconut.typing.Sequence[WidgetFor[T.Any, Unit]]'})  #734 (line in Coconut source)
    def _choices(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #734 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #734 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #734 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #734 (line in Coconut source)
        if not _coconut_match_check_7:  #741 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_option" not in _coconut_match_kwargs) and ("chosen" not in _coconut_match_kwargs):  #741 (line in Coconut source)
                _coconut_match_set_name_on_option = _coconut_match_args[1]  #741 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_match_args[2]  #741 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[3]  #741 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, OptionList):  #741 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29 if _coconut_type(_coconut_match_temp_29) is OptionList and _coconut.len(_coconut_match_temp_29) == 2 else _coconut_match_data_fields(_coconut_match_temp_29, OptionList, 'OptionList', 2)  #741 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #741 (line in Coconut source)
                        _coconut_match_set_name_options = _coconut_match_temp_30[0]  #741 (line in Coconut source)
                        if not _coconut_match_kwargs:  #741 (line in Coconut source)
                            _coconut_match_check_7 = True  #741 (line in Coconut source)
            if _coconut_match_check_7:  #741 (line in Coconut source)
                on_option = _coconut_match_set_name_on_option  #741 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #741 (line in Coconut source)
                options = _coconut_match_set_name_options  #741 (line in Coconut source)

                return [on_option(  #742 (line in Coconut source)
                        o.optionExternalValue, o.optionExternalValue == chosen, o.optionDisplay)  #743 (line in Coconut source)
                    for o in options]  #745 (line in Coconut source)

        if not _coconut_match_check_7:  #747 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("on_group" not in _coconut_match_kwargs) and ("on_option" not in _coconut_match_kwargs) and ("chosen" not in _coconut_match_kwargs):  #747 (line in Coconut source)
                _coconut_match_set_name_on_group = _coconut_match_args[0]  #747 (line in Coconut source)
                _coconut_match_set_name_on_option = _coconut_match_args[1]  #747 (line in Coconut source)
                _coconut_match_set_name_chosen = _coconut_match_args[2]  #747 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[3]  #747 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_31, OptionListGrouped):  #747 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_temp_31 if _coconut_type(_coconut_match_temp_31) is OptionListGrouped and _coconut.len(_coconut_match_temp_31) == 2 else _coconut_match_data_fields(_coconut_match_temp_31, OptionListGrouped, 'OptionListGrouped', 2)  #747 (line in Coconut source)
                    if _coconut_match_temp_32 is not None:  #747 (line in Coconut source)
                        _coconut_match_set_name_groups = _coconut_match_temp_32[0]  #747 (line in Coconut source)
                        _coconut_match_set_name_read = _coconut_match_temp_32[1]  #747 (line in Coconut source)
                        if not _coconut_match_kwargs:  #747 (line in Coconut source)
                            _coconut_match_check_7 = True  #747 (line in Coconut source)
            if _coconut_match_check_7:  #747 (line in Coconut source)
                on_group = _coconut_match_set_name_on_group  #747 (line in Coconut source)
                on_option = _coconut_match_set_name_on_option  #747 (line in Coconut source)
                chosen = _coconut_match_set_name_chosen  #747 (line in Coconut source)
                groups = _coconut_match_set_name_groups  #747 (line in Coconut source)
                read = _coconut_match_set_name_read  #747 (line in Coconut source)

                return [widget  #748 (line in Coconut source)
                    for name, options in groups  #749 (line in Coconut source)
                    for widget in [  #750 (line in Coconut source)
                        *maybe([], lambda func: [func(name),], on_group),  #751 (line in Coconut source)
                        *_choices(on_group, on_option, chosen, OptionList(options, read))]]  #752 (line in Coconut source)



        if _coconut_match_check_7 is False:  #734 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _choices', _coconut_match_args, _coconut_match_kwargs)  #734 (line in Coconut source)




_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #757 (line in Coconut source)

@_coconut_tco  #763 (line in Coconut source)
def selectField(  #757 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_15]]  #758 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_15]:  #759 (line in Coconut source)
    """
    selectField :: (Eq a, RenderMessage site FormMessage) => HandlerFor site (OptionList a) -> Field (HandlerFor site) a
    -- one of some options: selectField(optionsEnum(Color))
    """  #763 (line in Coconut source)
    return _coconut_tail_call_of(selectFieldHelper)(  #764 (line in Coconut source)
        lambda theId, name, attrs, inside: whamlet(  #765 (line in Coconut source)
            "$newline never\n<select ##{theId} name=#{name} *{attrs}>^{inside}",  #766 (line in Coconut source)
            theId=theId,  #767 (line in Coconut source)
            name=name,  #768 (line in Coconut source)
            attrs=attrs,  #769 (line in Coconut source)
            inside=inside),  #770 (line in Coconut source)
        lambda _id, _name, isSel: whamlet(  #772 (line in Coconut source)
            "$newline never\n<option value=none :isSel:selected>_{none}",  #773 (line in Coconut source)
            isSel=isSel,  #774 (line in Coconut source)
            none=MsgSelectNone()),  #775 (line in Coconut source)
        lambda _id, _name, _attrs, value, isSel, text: whamlet(  #777 (line in Coconut source)
            "$newline never\n<option value=#{value} :isSel:selected>#{text}",  #778 (line in Coconut source)
            value=value,  #779 (line in Coconut source)
            isSel=isSel,  #780 (line in Coconut source)
            text=text),  #781 (line in Coconut source)
        Just(lambda label: whamlet("<optgroup label=#{label}>", label=label)),  #783 (line in Coconut source)
        options)  #784 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectField)  #757 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #788 (line in Coconut source)

@_coconut_tco  #791 (line in Coconut source)
def selectFieldList(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_16])]) -> Field[T.Any, _coconut_typevar_A_16]:  #788 (line in Coconut source)
    """
    selectFieldList :: (Eq a, RenderMessage site FormMessage, RenderMessage site msg) => [(msg, a)] -> Field (HandlerFor site) a
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(selectField)(optionsPairs(pairs))  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFieldList)  #788 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #795 (line in Coconut source)

@_coconut_tco  #800 (line in Coconut source)
def selectFieldListGrouped(groups: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_17])]])]) -> Field[T.Any, _coconut_typevar_A_17]:  #795 (line in Coconut source)
    """
    selectFieldListGrouped ::
        (Eq a, RenderMessage site FormMessage, RenderMessage site msg)
        => [(msg, [(msg, a)])] -> Field (HandlerFor site) a
    """  #800 (line in Coconut source)
    return _coconut_tail_call_of(selectField)(optionsPairsGrouped(groups))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(selectFieldListGrouped)  #795 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #804 (line in Coconut source)

@_coconut_tco  #818 (line in Coconut source)
def withRadioField(  #804 (line in Coconut source)
    on_none: _coconut.typing.Callable[[str, WidgetFor[T.Any, Unit]], WidgetFor[T.Any, Unit]],  #805 (line in Coconut source)
    on_option: _coconut.typing.Callable[[str, str, bool, str, WidgetFor[T.Any, Unit]], WidgetFor[T.Any, Unit]],  #806 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_18]]  #807 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_18]:  #808 (line in Coconut source)
    """
    withRadioField ::
        (Eq a, RenderMessage site FormMessage)
        => (Text -> WidgetFor site () -> WidgetFor site ())
        -> (Text -> Text -> Bool -> Text -> WidgetFor site () -> WidgetFor site ())
        -> HandlerFor site (OptionList a) -> Field (HandlerFor site) a
    -- radio buttons, with what to put around each: that of nothing, given the
    --  field's id and the button, and the others, given the id, what's sent,
    --  whether it's chosen, what it says, and the button
    """  #818 (line in Coconut source)
    return _coconut_tail_call_of(selectFieldHelper)(  #819 (line in Coconut source)
        lambda theId, _name, _attrs, inside: whamlet(  #820 (line in Coconut source)
            "$newline never\n<div ##{theId}>^{inside}", theId=theId, inside=inside),  #821 (line in Coconut source)
        lambda theId, name, isSel: on_none(theId, whamlet(  #823 (line in Coconut source)
            "$newline never\n<input id=#{theId}-none type=radio name=#{name} value=none :isSel:checked>",  #824 (line in Coconut source)
            theId=theId,  #825 (line in Coconut source)
            name=name,  #826 (line in Coconut source)
            isSel=isSel)),  #827 (line in Coconut source)
        lambda theId, name, attrs, value, isSel, text: on_option(  #829 (line in Coconut source)
            theId,  #830 (line in Coconut source)
            value,  #831 (line in Coconut source)
            isSel,  #832 (line in Coconut source)
            text,  #833 (line in Coconut source)
            whamlet(  #834 (line in Coconut source)
                "<input id=#{theId}-#{value} type=radio name=#{name} value=#{value} :isSel:checked *{attrs}>",  #835 (line in Coconut source)
                theId=theId,  #836 (line in Coconut source)
                name=name,  #837 (line in Coconut source)
                attrs=attrs,  #838 (line in Coconut source)
                value=value,  #839 (line in Coconut source)
                isSel=isSel)),  #840 (line in Coconut source)
        nothing,  #843 (line in Coconut source)
        options)  #844 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRadioField)  #804 (line in Coconut source)


_RADIO_NONE = """
$newline never
<div .radio>
    <label for=#{theId}-none>
        <div>
            ^{button}
            _{none}
"""  #855 (line in Coconut source)

_RADIO = r"""
$newline never
<div .radio>
    <label for=#{theId}-#{value}>
        <div>
            ^{button}
            \#{text}
"""  #864 (line in Coconut source)

_RADIO_NONE_ = """
$newline never
<.radio>
  ^{button}
  <label for=#{theId}-none>
    _{none}
"""  #872 (line in Coconut source)

_RADIO_ = r"""
$newline never
<.radio>
  ^{button}
  <label for=#{theId}-#{value}>
    \#{text}
"""  #880 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #883 (line in Coconut source)

@_coconut_tco  #883 (line in Coconut source)
def _radio(  #883 (line in Coconut source)
    none: str,  #884 (line in Coconut source)
    some: str,  #885 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_19]]  #886 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_19]:  #887 (line in Coconut source)
    return _coconut_tail_call_of(withRadioField)(  #887 (line in Coconut source)
        lambda theId, button: whamlet(none, theId=theId, button=button, none=MsgSelectNone()),  #888 (line in Coconut source)
        lambda theId, value, _isSel, text, button: whamlet(  #889 (line in Coconut source)
            some, theId=theId, value=value, text=text, button=button),  #890 (line in Coconut source)
        options)  #892 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_radio)  #883 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #896 (line in Coconut source)

@_coconut_tco  #902 (line in Coconut source)
def radioField(  #896 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_20]]  #897 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_20]:  #898 (line in Coconut source)
    """
    radioField :: (Eq a, RenderMessage site FormMessage) => HandlerFor site (OptionList a) -> Field (HandlerFor site) a
    -- one of some options, each with a radio button in its label
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(_radio)(_RADIO_NONE, _RADIO, options)  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioField)  #896 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #906 (line in Coconut source)

@_coconut_tco  #912 (line in Coconut source)
def radioField_(  #906 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_21]]  #907 (line in Coconut source)
    ) -> Field[T.Any, _coconut_typevar_A_21]:  #908 (line in Coconut source)
    """
    radioField' :: (Eq a, RenderMessage site FormMessage) => HandlerFor site (OptionList a) -> Field (HandlerFor site) a
    -- radioField, with the buttons before their labels
    """  #912 (line in Coconut source)
    return _coconut_tail_call_of(_radio)(_RADIO_NONE_, _RADIO_, options)  #913 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioField_)  #906 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #916 (line in Coconut source)

@_coconut_tco  #919 (line in Coconut source)
def radioFieldList(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_22])]) -> Field[T.Any, _coconut_typevar_A_22]:  #916 (line in Coconut source)
    """
    radioFieldList :: (Eq a, RenderMessage site FormMessage, RenderMessage site msg) => [(msg, a)] -> Field (HandlerFor site) a
    """  #919 (line in Coconut source)
    return _coconut_tail_call_of(radioField)(optionsPairs(pairs))  #920 (line in Coconut source)


# Several choices:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(radioFieldList)  #916 (line in Coconut source)


if TYPE_CHECKING:  #926 (line in Coconut source)
    @_coconut_tco  #926 (line in Coconut source)
    def _all_selected(options: AnyOptionList[T.Any], values: _coconut.typing.Sequence[str]) -> Either[str, Maybe[_coconut.typing.Sequence[T.Any]]]:  #926 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((values,)))  #931 (line in Coconut source)
        if _coconut.isinstance(values, _coconut.abc.Sequence) and not _coconut.isinstance(values, (_coconut.str, _coconut.bytes)) and _coconut.len(values) == 0:  #931 (line in Coconut source)
            return Right(nothing)  #931 (line in Coconut source)
        _coconut_where_found_1 = [_read_external(options, x) for x in values]  #937 (line in Coconut source)


        return (  #932 (line in Coconut source)
            Left("Error parsing values")  #933 (line in Coconut source)
            if nothing in  #934 (line in Coconut source)
            _coconut_where_found_1 else Right(Just([x for one in _coconut_where_found_1 for x in one])))  #935 (line in Coconut source)

else:  #926 (line in Coconut source)
    @_coconut_tco  #926 (line in Coconut source)
    @_coconut_match_params('0 options, values', {"options": 'AnyOptionList[T.Any]', "values": '_coconut.typing.Sequence[str]', "return": 'Either[str, Maybe[_coconut.typing.Sequence[T.Any]]]'})  #926 (line in Coconut source)
    def _all_selected(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #926 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #926 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #926 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #926 (line in Coconut source)
        if not _coconut_match_check_8:  #931 (line in Coconut source)
            if _coconut_match_args_len == 2:  #931 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #931 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 0):  #931 (line in Coconut source)
                    if not _coconut_match_kwargs:  #931 (line in Coconut source)
                        _coconut_match_check_8 = True  #931 (line in Coconut source)
            if _coconut_match_check_8:  #931 (line in Coconut source)
                if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #931 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #931 (line in Coconut source)

                return _coconut_tail_call_of(Right)(nothing)  #931 (line in Coconut source)

        if not _coconut_match_check_8:  #932 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("options" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("values" in _coconut_match_kwargs)):  #932 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("options")  #932 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("values")  #932 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_34  #932 (line in Coconut source)
                _coconut_match_set_name_values = _coconut_match_temp_35  #932 (line in Coconut source)
                if not _coconut_match_kwargs:  #932 (line in Coconut source)
                    _coconut_match_check_8 = True  #932 (line in Coconut source)
            if _coconut_match_check_8:  #932 (line in Coconut source)
                options = _coconut_match_set_name_options  #932 (line in Coconut source)
                values = _coconut_match_set_name_values  #932 (line in Coconut source)

                _coconut_where_found_1 = [_read_external(options, x) for x in values]  #937 (line in Coconut source)


                if nothing in _coconut_where_found_1:  #934 (line in Coconut source)
                    return _coconut_tail_call_of(Left)("Error parsing values")  #933 (line in Coconut source)
                return _coconut_tail_call_of(Right)(Just([x for one in _coconut_where_found_1 for x in one]))  #935 (line in Coconut source)


        if _coconut_match_check_8 is False:  #926 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _all_selected', _coconut_match_args, _coconut_match_kwargs)  #926 (line in Coconut source)




_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #940 (line in Coconut source)

@_coconut_tco  #944 (line in Coconut source)
def _multi(  #940 (line in Coconut source)
    template: str,  #941 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_23]]  #942 (line in Coconut source)
    ) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_23]]:  #943 (line in Coconut source)
    """A field whose template has opts: pairs of an option, and whether it's chosen."""  #944 (line in Coconut source)
    return _coconut_tail_call_of(Field)(  #945 (line in Coconut source)
        lambda values, _files: options.__fmap__(_coconut_complex_partial(_all_selected, {1: values}, 2, ())),  #946 (line in Coconut source)
        lambda theId, name, attrs, value, isReq: (bind)(handlerToWidget(options),  #947 (line in Coconut source)
            (lambda found: whamlet(  #948 (line in Coconut source)
                template,  #949 (line in Coconut source)
                theId=theId,  #950 (line in Coconut source)
                name=name,  #951 (line in Coconut source)
                attrs=attrs,  #952 (line in Coconut source)
                isReq=isReq,  #953 (line in Coconut source)
                opts=[  #954 (line in Coconut source)
                    (o, either(const(False), (_coconut_partial(_coconut_in, o.optionInternalValue)), value))  #955 (line in Coconut source)
                    for o in _flattened(found)]))))  #956 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multi)  #940 (line in Coconut source)


_MULTI_SELECT = """
<select ##{theId} name=#{name} :isReq:required multiple *{attrs}>
    $forall (opt, optsel) <- opts
        <option value=#{optionExternalValue opt} :optsel:selected>#{optionDisplay opt}
"""  #967 (line in Coconut source)

_CHECKBOXES = """
<span ##{theId}>
    $forall (opt, optsel) <- opts
        <label>
            <input type=checkbox name=#{name} value=#{optionExternalValue opt} *{attrs} :optsel:checked>
            #{optionDisplay opt}
"""  #975 (line in Coconut source)

_CHECKBOXES_ = """
<span ##{theId}>
    $forall (opt, optsel) <- opts
        <input id=#{theId}-#{optionExternalValue opt} type=checkbox name=#{name} value=#{optionExternalValue opt} *{attrs} :optsel:checked>
        <label for=#{theId}-#{optionExternalValue opt}>
            #{optionDisplay opt}
"""  #983 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #986 (line in Coconut source)

@_coconut_tco  #993 (line in Coconut source)
def multiSelectField(  #986 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_24]]  #987 (line in Coconut source)
    ) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_24]]:  #988 (line in Coconut source)
    """
    multiSelectField :: Eq a => HandlerFor site (OptionList a) -> Field (HandlerFor site) [a]
    -- any number of some options. If nothing is chosen, there's no value, so
    --  this is mostly for aopt.
    """  #993 (line in Coconut source)
    return _coconut_tail_call_of(_multi)(_MULTI_SELECT, options)  #994 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiSelectField)  #986 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #997 (line in Coconut source)

@_coconut_tco  #1000 (line in Coconut source)
def multiSelectFieldList(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_25])]) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_25]]:  #997 (line in Coconut source)
    """
    multiSelectFieldList :: (Eq a, RenderMessage site msg) => [(msg, a)] -> Field (HandlerFor site) [a]
    """  #1000 (line in Coconut source)
    return _coconut_tail_call_of(multiSelectField)(optionsPairs(pairs))  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(multiSelectFieldList)  #997 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #1004 (line in Coconut source)

@_coconut_tco  #1010 (line in Coconut source)
def checkboxesField(  #1004 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_26]]  #1005 (line in Coconut source)
    ) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_26]]:  #1006 (line in Coconut source)
    """
    checkboxesField :: Eq a => HandlerFor site (OptionList a) -> Field (HandlerFor site) [a]
    -- multiSelectField, with a checkbox in the label of each option
    """  #1010 (line in Coconut source)
    return _coconut_tail_call_of(_multi)(_CHECKBOXES, options)  #1011 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxesField)  #1004 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #1014 (line in Coconut source)

@_coconut_tco  #1020 (line in Coconut source)
def checkboxesField_(  #1014 (line in Coconut source)
    options: HandlerFor[T.Any, AnyOptionList[_coconut_typevar_A_27]]  #1015 (line in Coconut source)
    ) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_27]]:  #1016 (line in Coconut source)
    """
    checkboxesField' :: Eq a => HandlerFor site (OptionList a) -> Field (HandlerFor site) [a]
    -- checkboxesField, with the checkboxes before their labels
    """  #1020 (line in Coconut source)
    return _coconut_tail_call_of(_multi)(_CHECKBOXES_, options)  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxesField_)  #1014 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #1024 (line in Coconut source)

@_coconut_tco  #1027 (line in Coconut source)
def checkboxesFieldList(pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut_typevar_A_28])]) -> Field[T.Any, _coconut.typing.Sequence[_coconut_typevar_A_28]]:  #1024 (line in Coconut source)
    """
    checkboxesFieldList :: (Eq a, RenderMessage site msg) => [(msg, a)] -> Field (HandlerFor site) [a]
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(checkboxesField)(optionsPairs(pairs))  #1028 (line in Coconut source)


# Files:


#: fileField :: Monad m => Field m FileInfo
if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkboxesFieldList)  #1024 (line in Coconut source)


fileField: Field[T.Any, FileInfo] = Field(  #1035 (line in Coconut source)
    lambda _values, files: pure(Right(listToMaybe(files))),  #1036 (line in Coconut source)
    _view(  #1037 (line in Coconut source)
        "<input id=#{theId} name=#{name} *{attrs} type=file :isReq:required>",  #1038 (line in Coconut source)
        ((lambda _coconut_obj: _coconut_obj.fileName) if TYPE_CHECKING else _coconut.operator.attrgetter("fileName"))),  #1039 (line in Coconut source)
    Multipart())  #1041 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1035 (line in Coconut source)


@_coconut_tco  #1045 (line in Coconut source)
def fileAFormReq(fs: T.Any) -> AForm[T.Any, FileInfo]:  #1045 (line in Coconut source)
    """
    fileAFormReq :: (MonadHandler m, RenderMessage (HandlerSite m) FormMessage) => FieldSettings (HandlerSite m) -> AForm m FileInfo
    """  #1048 (line in Coconut source)
    return _coconut_tail_call_of(areq)(fileField, fs)  #1049 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAFormReq)  #1045 (line in Coconut source)


@_coconut_tco  #1052 (line in Coconut source)
def fileAFormOpt(fs: T.Any) -> AForm[T.Any, Maybe[FileInfo]]:  #1052 (line in Coconut source)
    """
    fileAFormOpt :: MonadHandler m => FieldSettings (HandlerSite m) -> AForm m (Maybe FileInfo)
    """  #1055 (line in Coconut source)
    return _coconut_tail_call_of(aopt)(fileField, fs)  #1056 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileAFormOpt)  #1052 (line in Coconut source)


__all__ = [  #1059 (line in Coconut source)
    "AnyOptionList",  #1060 (line in Coconut source)
    "AutoFocus",  #1061 (line in Coconut source)
    "boolField",  #1062 (line in Coconut source)
    "checkboxesField",  #1063 (line in Coconut source)
    "checkboxesField_",  #1064 (line in Coconut source)
    "checkboxesFieldList",  #1065 (line in Coconut source)
    "checkBoxField",  #1066 (line in Coconut source)
    "colorField",  #1067 (line in Coconut source)
    "datetimeLocalField",  #1068 (line in Coconut source)
    "dayField",  #1069 (line in Coconut source)
    "defaultFormMessage",  #1070 (line in Coconut source)
    "doubleField",  #1071 (line in Coconut source)
    "emailField",  #1072 (line in Coconut source)
    "fileAFormOpt",  #1073 (line in Coconut source)
    "fileAFormReq",  #1074 (line in Coconut source)
    "fileField",  #1075 (line in Coconut source)
    "hiddenField",  #1076 (line in Coconut source)
    "htmlField",  #1077 (line in Coconut source)
    "intField",  #1078 (line in Coconut source)
    "mkOptionList",  #1079 (line in Coconut source)
    "mkOptionListGrouped",  #1080 (line in Coconut source)
    "multiEmailField",  #1081 (line in Coconut source)
    "multiSelectField",  #1082 (line in Coconut source)
    "multiSelectFieldList",  #1083 (line in Coconut source)
    "Option",  #1084 (line in Coconut source)
    "OptionList",  #1085 (line in Coconut source)
    "OptionListGrouped",  #1086 (line in Coconut source)
    "optionsEnum",  #1087 (line in Coconut source)
    "optionsPairs",  #1088 (line in Coconut source)
    "optionsPairsGrouped",  #1089 (line in Coconut source)
    "optionsPersist",  #1090 (line in Coconut source)
    "optionsPersistKey",  #1091 (line in Coconut source)
    "parseDate",  #1092 (line in Coconut source)
    "parseTime",  #1093 (line in Coconut source)
    "passwordField",  #1094 (line in Coconut source)
    "radioField",  #1095 (line in Coconut source)
    "radioField_",  #1096 (line in Coconut source)
    "radioFieldList",  #1097 (line in Coconut source)
    "searchField",  #1098 (line in Coconut source)
    "selectField",  #1099 (line in Coconut source)
    "selectFieldHelper",  #1100 (line in Coconut source)
    "selectFieldList",  #1101 (line in Coconut source)
    "selectFieldListGrouped",  #1102 (line in Coconut source)
    "Textarea",  #1103 (line in Coconut source)
    "textareaField",  #1104 (line in Coconut source)
    "textField",  #1105 (line in Coconut source)
    "timeField",  #1106 (line in Coconut source)
    "timeFieldTypeText",  #1107 (line in Coconut source)
    "timeFieldTypeTime",  #1108 (line in Coconut source)
    "urlField",  #1109 (line in Coconut source)
    "withRadioField"]  #1110 (line in Coconut source)
