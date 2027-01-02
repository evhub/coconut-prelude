#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb2a340e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Text/Ginger/Run/Builtins.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Ginger.Run.Builtins: the functions, filters, and tests that every
template has.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



import math as _math  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.foldable import toList  #10 (line in Coconut source)
from prelude.base.foldable import traverse  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import Right  #11 (line in Coconut source)
from prelude.Control.Monad import filterM  #12 (line in Coconut source)
from prelude.Control.Monad import foldM  #12 (line in Coconut source)
from prelude.Data.Aeson import encode  #13 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #13 (line in Coconut source)
from prelude.Data.Aeson.Encode.Pretty import encodePretty  #14 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)
from prelude.Data.Maybe import isJust  #15 (line in Coconut source)
from prelude.Data.Scientific import Fixed  #16 (line in Coconut source)
from prelude.Data.Scientific import formatScientific  #16 (line in Coconut source)
from prelude.Data.Scientific import fromFloatDigits  #16 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #16 (line in Coconut source)
from prelude.Data.Scientific import toRealFloat  #16 (line in Coconut source)
from prelude.Data.Time import defaultTimeLocale  #19 (line in Coconut source)
from prelude.Data.Time import formatTime  #19 (line in Coconut source)
from prelude.Data.Time import fromGregorian  #19 (line in Coconut source)
from prelude.Data.Time import LocalTime  #19 (line in Coconut source)
from prelude.Data.Time import parseTimeM  #19 (line in Coconut source)
from prelude.Data.Time import TimeLocale  #19 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #19 (line in Coconut source)
from prelude.Data.Time import TimeZone  #19 (line in Coconut source)
from prelude.Data.Time import utc  #19 (line in Coconut source)
from prelude.Data.Time import utcToZonedTime  #19 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #19 (line in Coconut source)
from prelude.Data.Time import zonedTimeToUTC  #19 (line in Coconut source)
from prelude.Network.HTTP.Types import urlEncode  #24 (line in Coconut source)
from prelude.Text.Ginger.GVal import Arguments  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import dict  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import fromFunction  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import fromGVal  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import gappend  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import GVal  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import isDict  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import isList  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import lookupKey  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import lookupLooseDef  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import null  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import orderedDict  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import toGVal  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import toInt  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import toInteger  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import _coconut_op_U7e_U3e  #25 (line in Coconut source)
from prelude.Text.Ginger.GVal import _coconut_op_U7e_U21  #25 (line in Coconut source)
from prelude.Text.Ginger.Html import html  #30 (line in Coconut source)
from prelude.Text.Ginger.Html import unsafeRawHtml  #30 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import _called  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import binaryFunc  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgsDefL  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import extractArgsL  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import unaryFunc  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import unaryNumericFunc  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import variadicNumericFunc  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.FuncUtils import variadicStringFunc  # NOQA (private)  #31 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import _Pure  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import ArgumentsError  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import NotAFunctionError  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import Run  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import RuntimeError_  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import throwHere  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import TypeError_  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import warn  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.Type import warnFromMaybe  # NOQA (private)  #36 (line in Coconut source)
from prelude.Text.Ginger.Run.VM import getVar  #47 (line in Coconut source)
from prelude.Text.Printf import printfString  #48 (line in Coconut source)
from prelude.base.show import show  #49 (line in Coconut source)
import prelude.Text.Regex.TDFA as _RE  #50 (line in Coconut source)

if TYPE_CHECKING:  #52 (line in Coconut source)
    _Result = _coconut.TypeAliasType("_Result", 'Run[GVal]')  # type: _coconut.typing.TypeAlias  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _Result = _coconut_type_alias('_Result', 'Run[GVal]', _coconut.globals())  #52 (line in Coconut source)



@_coconut_tco  #55 (line in Coconut source)
def _result(x: T.Any) -> _Result:  #55 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(toGVal(x))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #55 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _wrong(name: str, explanation: str) -> Run[T.Any]:  #58 (line in Coconut source)
    return _coconut_tail_call_of(throwHere)(ArgumentsError(Just(name), explanation))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong)  #58 (line in Coconut source)


def _values(args: Arguments) -> T.List[GVal]:  #62 (line in Coconut source)
    return [x for _, x in args]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #62 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _with_args(  #65 (line in Coconut source)
    name: str,  #66 (line in Coconut source)
    expected: str,  #67 (line in Coconut source)
    spec: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])],  #68 (line in Coconut source)
    func: _coconut.typing.Callable[..., _Result],  #69 (line in Coconut source)
    args: Arguments  #70 (line in Coconut source)
    ) -> _Result:  #71 (line in Coconut source)
    """Call a function with the arguments of some parameters, with defaults."""  #72 (line in Coconut source)
    _coconut_case_match_to_0 = extractArgsDefL([(param, toGVal(x)) for param, x in spec], args)  #73 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #74 (line in Coconut source)
    if TYPE_CHECKING:  #74 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #74 (line in Coconut source)
        _coconut_match_set_name_xs = _coconut.unmatched  #74 (line in Coconut source)
        xs = _coconut.unmatched  #74 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #74 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #74 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_match_temp_0[0]  #74 (line in Coconut source)
            _coconut_case_match_check_0 = True  #74 (line in Coconut source)
    if _coconut_case_match_check_0:  #74 (line in Coconut source)
        xs = _coconut_match_set_name_xs  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
        return _coconut_tail_call_of(func)(*xs)  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #76 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #76 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return _coconut_tail_call_of(_wrong)(name, expected)  #77 (line in Coconut source)


    # Text and HTML:


    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #73 (line in Coconut source)
                _coconut.match_already_handled()  #73 (line in Coconut source)
            else:  #73 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #73 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #73 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_args)  #65 (line in Coconut source)


gfnRawHtml = _coconut_lambda_partial(unaryFunc, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.asText) if TYPE_CHECKING else _coconut.operator.attrgetter("asText")), (unsafeRawHtml, 0, False), (toGVal, 0, False)))  #83 (line in Coconut source)

gfnUrlEncode = _coconut_lambda_partial(unaryFunc,  #85 (line in Coconut source)
    lambda x: toGVal(urlEncode(True, x.asText.encode()).decode("ascii")))  #86 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def gfnEscape(args: Arguments) -> _Result:  #90 (line in Coconut source)
    """The HTML of a text, as text that isn't escaped again."""  #91 (line in Coconut source)
    return _coconut_tail_call_of(_result)(html("".join([x.asText for x in _values(args)])))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnEscape)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def gfnEscaped(args: Arguments) -> _Result:  #95 (line in Coconut source)
    """Whether a value's HTML is just its text, escaped."""  #96 (line in Coconut source)
    return _coconut_tail_call_of(_result)(all((html(x.asText) == x.asHtml for x in _values(args))))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnEscaped)  #95 (line in Coconut source)


def capitalize(text: str) -> str:  #100 (line in Coconut source)
    return text[:1].upper() + text[1:]  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(capitalize)  #100 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def gfnCenter(args: Arguments) -> _Result:  #103 (line in Coconut source)
        """center(text, width=80, pad=" ")"""  #103 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #106 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #106 (line in Coconut source)
            return _result(center("", 80, " "))  #106 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #107 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #107 (line in Coconut source)
            _coconut_case_item_0 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #107 (line in Coconut source)
            _coconut_case_text_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            return _result(center(_coconut_case_text_0.asText, 80, " "))  #107 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #108 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #108 (line in Coconut source)
            _coconut_case_item_1 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #108 (line in Coconut source)
            _coconut_case_item_2 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #108 (line in Coconut source)
            _coconut_case_text_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            _coconut_case_width_0 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            return _result(center(_coconut_case_text_1.asText, _width(_coconut_case_width_0), " "))  #108 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #109 (line in Coconut source)
        _coconut_case_item_3 = args  #109 (line in Coconut source)
        if _coconut.bool():  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) >= 3  #109 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #109 (line in Coconut source)
            _coconut_case_item_5 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_5, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #109 (line in Coconut source)
            _coconut_case_item_6 = _coconut_case_item_3[2]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_6, (_coconut.str, _coconut.bytes))  #109 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #109 (line in Coconut source)
            _coconut_case_text_2 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            _coconut_case_width_1 = _coconut_case_item_5[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            pad = _coconut_case_item_6[1]  # pyright: ignore[reportGeneralTypeIssues]  #109 (line in Coconut source)
            return _result(  #109 (line in Coconut source)
                center(_coconut_case_text_2.asText, _width(_coconut_case_width_1), pad.asText))  #110 (line in Coconut source)


        raise _coconut.NotImplementedError  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #103 (line in Coconut source)
    def gfnCenter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """center(text, width=80, pad=" ")"""  #103 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #103 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if not TYPE_CHECKING:  #106 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #106 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #106 (line in Coconut source)
                if _coconut_match_args_len == 1:  #106 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #106 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
                if _coconut_match_check_0:  #106 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #106 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(center("", 80, " "))  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #107 (line in Coconut source)
                if _coconut_match_args_len == 1:  #107 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #107 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #107 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[0]  #107 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #107 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_4[1]  #107 (line in Coconut source)
                            if not _coconut_match_kwargs:  #107 (line in Coconut source)
                                _coconut_match_check_0 = True  #107 (line in Coconut source)
                if _coconut_match_check_0:  #107 (line in Coconut source)
                    text = _coconut_match_set_name_text  #107 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #107 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, text)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(center(text.asText, 80, " "))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #108 (line in Coconut source)
                if _coconut_match_args_len == 1:  #108 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0]  #108 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_5) == 2):  #108 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #108 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5[1]  #108 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 2) and ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #108 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_6[1]  #108 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_7[1]  #108 (line in Coconut source)
                            if not _coconut_match_kwargs:  #108 (line in Coconut source)
                                _coconut_match_check_0 = True  #108 (line in Coconut source)
                if _coconut_match_check_0:  #108 (line in Coconut source)
                    text = _coconut_match_set_name_text  #108 (line in Coconut source)
                    width = _coconut_match_set_name_width  #108 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #108 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, text), (_, width)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(center(text.asText, _width(width), " "))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1:  #109 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #109 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #109 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_8) >= 3:  #109 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8[0]  #109 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_8[1]  #109 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_8[2]  #109 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2) and ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2) and ((_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_11, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_11) == 2):  #109 (line in Coconut source)
                            _coconut_match_set_name_text = _coconut_match_temp_9[1]  #109 (line in Coconut source)
                            _coconut_match_set_name_width = _coconut_match_temp_10[1]  #109 (line in Coconut source)
                            _coconut_match_set_name_pad = _coconut_match_temp_11[1]  #109 (line in Coconut source)
                            if not _coconut_match_kwargs:  #109 (line in Coconut source)
                                _coconut_match_check_0 = True  #109 (line in Coconut source)
            if _coconut_match_check_0:  #109 (line in Coconut source)
                text = _coconut_match_set_name_text  #109 (line in Coconut source)
                width = _coconut_match_set_name_width  #109 (line in Coconut source)
                pad = _coconut_match_set_name_pad  #109 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_11, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_11, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, text), (_, width), (_, pad), *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                return _coconut_tail_call_of(_result)(  #109 (line in Coconut source)
                    center(text.asText, _width(width), pad.asText))  #110 (line in Coconut source)



        if _coconut_match_check_0 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnCenter', _coconut_match_args, _coconut_match_kwargs)  #103 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _width(x: GVal) -> int:  #114 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(80, int, x.asNumber)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #114 (line in Coconut source)


def center(text: str, width: int, pad: str) -> str:  #117 (line in Coconut source)
    """
    center :: Text -> Int -> Text -> Text
    """  #120 (line in Coconut source)
    _coconut_where_missing_0 = width - len(text)  #124 (line in Coconut source)
    def _coconut_where__times_0(n: int) -> str:  #125 (line in Coconut source)
        return (pad * (n // len(pad) + 1))[:n]  #125 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where__times_0, None, lambda: {"int": lambda: int, "str": lambda: str})  #125 (line in Coconut source)


    return text if _coconut_where_missing_0 <= 0 or not pad else (  #121 (line in Coconut source)
        _coconut_where__times_0(_coconut_where_missing_0 // 2) + text + _coconut_where__times_0(_coconut_where_missing_0 - _coconut_where_missing_0 // 2))  #122 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(center)  #117 (line in Coconut source)


gfnReplace = _coconut_lambda_partial(_with_args,  #128 (line in Coconut source)
    "replace",  #129 (line in Coconut source)
    "expected: (str, search, replace)",  #130 (line in Coconut source)
    [("str", null), ("search", null), ("replace", null)],  #131 (line in Coconut source)
    lambda text, search, new: _result(  #132 (line in Coconut source)
        text.asText.replace(search.asText, new.asText) if search.asText else text.asText))  #133 (line in Coconut source)

gfnSplit = _coconut_lambda_partial(_with_args,  #137 (line in Coconut source)
    "split",  #138 (line in Coconut source)
    "expected: (str, sep=null)",  #139 (line in Coconut source)
    [("str", null), ("sep", null)],  #140 (line in Coconut source)
    lambda text, sep: _result(text.asText.split(sep.asText or None)))  #141 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def gfnPrintf(args: Arguments) -> _Result:  #145 (line in Coconut source)
    """printf(format, …)"""  #146 (line in Coconut source)
    if not args:  #147 (line in Coconut source)
        return _coconut_tail_call_of(warn(  #148 (line in Coconut source)
            ArgumentsError(Just("printf"), "No format string provided")  #149 (line in Coconut source)
            ).__bind__)(lambda _: _Pure(null))  #150 (line in Coconut source)
    fmt, *xs = _values(args)  #151 (line in Coconut source)
    if not xs:  #152 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(fmt)  #153 (line in Coconut source)
    try:  #154 (line in Coconut source)
        return _result(printfString(fmt.asText, *xs))  #155 (line in Coconut source)
    except Exception as err:  #156 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("printf", str(err))  #157 (line in Coconut source)


# Logic and comparisons:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnPrintf)  #145 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def gfnDefault(args: Arguments) -> _Result:  #163 (line in Coconut source)
    """The first argument that's true, or null."""  #164 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(next((x for x in _values(args) if x.asBoolean), null))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnDefault)  #163 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def gfnAny(args: Arguments) -> _Result:  #168 (line in Coconut source)
    return _coconut_tail_call_of(_result)(any((x.asBoolean for x in _values(args))))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnAny)  #168 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def gfnAll(args: Arguments) -> _Result:  #171 (line in Coconut source)
    return _coconut_tail_call_of(_result)(all((x.asBoolean for x in _values(args))))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnAll)  #171 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    def looseEquals(a: GVal, b: GVal) -> bool:  #174 (line in Coconut source)
        """
    looseEquals :: GVal m -> GVal m -> Bool
    -- whether two values are the same number, or the same text. A function is
    --  never equal to anything.
    """  #174 (line in Coconut source)

        if isJust(a.asFunction) or isJust(b.asFunction):  #181 (line in Coconut source)
            return False  #181 (line in Coconut source)
        if isList(a) != isList(b) or isDict(a) != isDict(b):  #182 (line in Coconut source)
            return False  #182 (line in Coconut source)
        _coconut_case_a_0 = _coconut_case_b_0 = _coconut_sentinel  #183 (line in Coconut source)
        if isJust(_coconut_case_a_0.asNumber) and isJust(_coconut_case_b_0.asNumber):  #183 (line in Coconut source)
            return _coconut_case_a_0.asNumber == _coconut_case_b_0.asNumber  #183 (line in Coconut source)
        _coconut_case_a_1 = _coconut_case_b_1 = _coconut_sentinel  #184 (line in Coconut source)
        if _coconut_case_a_1.isNull or _coconut_case_b_1.isNull:  #184 (line in Coconut source)
            return _coconut_case_a_1.asBoolean == _coconut_case_b_1.asBoolean  #184 (line in Coconut source)
        _coconut_case_a_2 = _coconut_case_b_2 = _coconut_sentinel  #185 (line in Coconut source)
        return _coconut_case_a_2.asText == _coconut_case_b_2.asText  #185 (line in Coconut source)


else:  #174 (line in Coconut source)
    @_coconut_match_params('0 a, b', {"a": 'GVal', "b": 'GVal', "return": 'bool'})  #174 (line in Coconut source)
    def looseEquals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)
        """
    looseEquals :: GVal m -> GVal m -> Bool
    -- whether two values are the same number, or the same text. A function is
    --  never equal to anything.
    """  #174 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #174 (line in Coconut source)
        if not _coconut_match_check_1:  #181 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #181 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #181 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #181 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #181 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12  #181 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_13  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_1 = True  #181 (line in Coconut source)
            if _coconut_match_check_1:  #181 (line in Coconut source)
                a = _coconut_match_set_name_a  #181 (line in Coconut source)
                b = _coconut_match_set_name_b  #181 (line in Coconut source)
                if isJust(a.asFunction) or isJust(b.asFunction):  #181 (line in Coconut source)

                    return False  #181 (line in Coconut source)
                else:  #181 (line in Coconut source)
                    _coconut_match_check_1 = False  #181 (line in Coconut source)

        if not _coconut_match_check_1:  #182 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #182 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #182 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #182 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #182 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_14  #182 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_15  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                a = _coconut_match_set_name_a  #182 (line in Coconut source)
                b = _coconut_match_set_name_b  #182 (line in Coconut source)
                if isList(a) != isList(b) or isDict(a) != isDict(b):  #182 (line in Coconut source)

                    return False  #182 (line in Coconut source)
                else:  #182 (line in Coconut source)
                    _coconut_match_check_1 = False  #182 (line in Coconut source)

        if not _coconut_match_check_1:  #183 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #183 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #183 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #183 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #183 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_16  #183 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_17  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_1 = True  #183 (line in Coconut source)
            if _coconut_match_check_1:  #183 (line in Coconut source)
                a = _coconut_match_set_name_a  #183 (line in Coconut source)
                b = _coconut_match_set_name_b  #183 (line in Coconut source)
                if isJust(a.asNumber) and isJust(b.asNumber):  #183 (line in Coconut source)

                    return a.asNumber == b.asNumber  #183 (line in Coconut source)
                else:  #183 (line in Coconut source)
                    _coconut_match_check_1 = False  #183 (line in Coconut source)

        if not _coconut_match_check_1:  #184 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #184 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #184 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #184 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #184 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_18  #184 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_19  #184 (line in Coconut source)
                if not _coconut_match_kwargs:  #184 (line in Coconut source)
                    _coconut_match_check_1 = True  #184 (line in Coconut source)
            if _coconut_match_check_1:  #184 (line in Coconut source)
                a = _coconut_match_set_name_a  #184 (line in Coconut source)
                b = _coconut_match_set_name_b  #184 (line in Coconut source)
                if a.isNull or b.isNull:  #184 (line in Coconut source)

                    return a.asBoolean == b.asBoolean  #184 (line in Coconut source)
                else:  #184 (line in Coconut source)
                    _coconut_match_check_1 = False  #184 (line in Coconut source)

        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("a" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("b" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("a")  #185 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("b")  #185 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_20  #185 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_match_temp_21  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                a = _coconut_match_set_name_a  #185 (line in Coconut source)
                b = _coconut_match_set_name_b  #185 (line in Coconut source)

                return a.asText == b.asText  #185 (line in Coconut source)



        if _coconut_match_check_1 is False:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def looseEquals', _coconut_match_args, _coconut_match_kwargs)  #174 (line in Coconut source)




if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def gfnEquals(args: Arguments) -> _Result:  #188 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #190 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #190 (line in Coconut source)
            return _result(True)  #190 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #191 (line in Coconut source)
        _coconut_case_item_7 = args  #191 (line in Coconut source)
        if _coconut.bool():  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_7, (_coconut.str, _coconut.bytes))  #191 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 1  #191 (line in Coconut source)
            _coconut_case_item_8 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_8, (_coconut.str, _coconut.bytes))  #191 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_8) == 2  #191 (line in Coconut source)
            x = _coconut_case_item_8[1]  # pyright: ignore[reportGeneralTypeIssues]  #191 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_7)[1:]  #191 (line in Coconut source)
            return _result(all((looseEquals(x, y) for y in _values(rest))))  #191 (line in Coconut source)


        raise _coconut.NotImplementedError  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #188 (line in Coconut source)
    def gfnEquals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_2:  #190 (line in Coconut source)
            if _coconut_match_args_len == 1:  #190 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #190 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_22, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_22) == 0):  #190 (line in Coconut source)
                    if not _coconut_match_kwargs:  #190 (line in Coconut source)
                        _coconut_match_check_2 = True  #190 (line in Coconut source)
            if _coconut_match_check_2:  #190 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #190 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #190 (line in Coconut source)

                return _coconut_tail_call_of(_result)(True)  #190 (line in Coconut source)

        if not _coconut_match_check_2:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #191 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #191 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_23) >= 1:  #191 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_temp_23[0]  #191 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #191 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_24[1]  #191 (line in Coconut source)
                            _coconut_match_temp_25 = _coconut_match_temp_23[1:]  #191 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_25  #191 (line in Coconut source)
                            if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                _coconut_match_check_2 = True  #191 (line in Coconut source)
            if _coconut_match_check_2:  #191 (line in Coconut source)
                x = _coconut_match_set_name_x  #191 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #191 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #191 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, x), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #191 (line in Coconut source)

                return _coconut_tail_call_of(_result)(all((looseEquals(x, y) for y in _values(rest))))  #191 (line in Coconut source)



        if _coconut_match_check_2 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnEquals', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def gfnNEquals(args: Arguments) -> _Result:  #194 (line in Coconut source)
        """Whether any argument isn't equal to the first one."""  #194 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #197 (line in Coconut source)
        if (_coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0 or _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1):  #197 (line in Coconut source)
            return _result(True)  #197 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #198 (line in Coconut source)
        _coconut_case_item_9 = args  #198 (line in Coconut source)
        if _coconut.bool():  #198 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_9, (_coconut.str, _coconut.bytes))  #198 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) >= 1  #198 (line in Coconut source)
            _coconut_case_item_10 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_10, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_10, (_coconut.str, _coconut.bytes))  #198 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_10) == 2  #198 (line in Coconut source)
            x = _coconut_case_item_10[1]  # pyright: ignore[reportGeneralTypeIssues]  #198 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_9)[1:]  #198 (line in Coconut source)
            return _result(any((not looseEquals(x, y) for y in _values(rest))))  #198 (line in Coconut source)


        raise _coconut.NotImplementedError  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #194 (line in Coconut source)
    def gfnNEquals(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)
        """Whether any argument isn't equal to the first one."""  #194 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        if not _coconut_match_check_3:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1:  #197 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_3 = True  #197 (line in Coconut source)
            _coconut_match_temp_27 = False  #197 (line in Coconut source)
            _coconut_match_temp_28 = False  #197 (line in Coconut source)
            if _coconut_match_check_3:  #197 (line in Coconut source)
                _coconut_match_check_3 = False  #197 (line in Coconut source)
                if not _coconut_match_check_3:  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 0):  #197 (line in Coconut source)
                        _coconut_match_check_3 = True  #197 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #197 (line in Coconut source)
                        _coconut_match_temp_27 = True  #197 (line in Coconut source)

                if not _coconut_match_check_3:  #197 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_26  #197 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 1):  #197 (line in Coconut source)
                        _coconut_match_check_3 = True  #197 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #197 (line in Coconut source)
                        _coconut_match_temp_28 = True  #197 (line in Coconut source)

            if _coconut_match_check_3:  #197 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (_coconut_match_temp_27 or _coconut_match_temp_28):  #197 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] or [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #197 (line in Coconut source)

                return _coconut_tail_call_of(_result)(True)  #197 (line in Coconut source)

        if not _coconut_match_check_3:  #198 (line in Coconut source)
            if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #198 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #198 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_30) >= 1:  #198 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_temp_30[0]  #198 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list) or _coconut.isinstance(_coconut_match_temp_31, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_31, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_31) == 2):  #198 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31[1]  #198 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_30[1:]  #198 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_32  #198 (line in Coconut source)
                            if not _coconut_match_kwargs:  #198 (line in Coconut source)
                                _coconut_match_check_3 = True  #198 (line in Coconut source)
            if _coconut_match_check_3:  #198 (line in Coconut source)
                x = _coconut_match_set_name_x  #198 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #198 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_31, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_31, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, x), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)

                return _coconut_tail_call_of(_result)(any((not looseEquals(x, y) for y in _values(rest))))  #198 (line in Coconut source)



        if _coconut_match_check_3 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnNEquals', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




@_coconut_tco  #201 (line in Coconut source)
def _ordered(compare: _coconut.typing.Callable[[Scientific, Scientific], bool], args: Arguments) -> _Result:  #201 (line in Coconut source)
    """Whether each number compares like this to the next one."""  #202 (line in Coconut source)
    return _coconut_tail_call_of(_result)(len(args) > 0 and all(  #203 (line in Coconut source)
        (fromMaybe(False, liftA2(compare, x.asNumber, y.asNumber))  #204 (line in Coconut source)
        for x, y in windowsof(2, _values(args)))))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ordered)  #201 (line in Coconut source)


gfnLess = _coconut_partial(_ordered, (_coconut.operator.lt))  #209 (line in Coconut source)
gfnGreater = _coconut_partial(_ordered, (_coconut.operator.gt))  #210 (line in Coconut source)
gfnLessEquals = _coconut_partial(_ordered, (_coconut.operator.le))  #211 (line in Coconut source)
gfnGreaterEquals = _coconut_partial(_ordered, (_coconut.operator.ge))  #212 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def gfnIn(args: Arguments) -> _Result:  #215 (line in Coconut source)
        """Whether the first argument is a key or an item of the second one."""  #215 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #218 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #218 (line in Coconut source)
            _coconut_case_item_11 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_11, (_coconut.str, _coconut.bytes))  #218 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 2  #218 (line in Coconut source)
            _coconut_case_item_12 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_12, (_coconut.str, _coconut.bytes))  #218 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_12) == 2  #218 (line in Coconut source)
            needle = _coconut_case_item_11[1]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            haystack = _coconut_case_item_12[1]  # pyright: ignore[reportGeneralTypeIssues]  #218 (line in Coconut source)
            return _result(  #218 (line in Coconut source)
                isJust(lookupKey(needle.asText, haystack))  #219 (line in Coconut source)
                or any((looseEquals(needle, x) for x in fromMaybe([], haystack.asList))))  #220 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #222 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1:  #222 (line in Coconut source)
            return _result(False)  #222 (line in Coconut source)
        return _Pure(null)  #223 (line in Coconut source)


else:  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #215 (line in Coconut source)
    def gfnIn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """Whether the first argument is a key or an item of the second one."""  #215 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #215 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #215 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #215 (line in Coconut source)
        if not _coconut_match_check_4:  #218 (line in Coconut source)
            if not TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #218 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #218 (line in Coconut source)
                if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0]  #218 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 2):  #218 (line in Coconut source)
                        _coconut_match_temp_34 = _coconut_match_temp_33[0]  #218 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_temp_33[1]  #218 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list) or _coconut.isinstance(_coconut_match_temp_34, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_34, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_34) == 2) and ((_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list) or _coconut.isinstance(_coconut_match_temp_35, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_35, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_35) == 2):  #218 (line in Coconut source)
                            _coconut_match_set_name_needle = _coconut_match_temp_34[1]  #218 (line in Coconut source)
                            _coconut_match_set_name_haystack = _coconut_match_temp_35[1]  #218 (line in Coconut source)
                            if not _coconut_match_kwargs:  #218 (line in Coconut source)
                                _coconut_match_check_4 = True  #218 (line in Coconut source)
                if _coconut_match_check_4:  #218 (line in Coconut source)
                    needle = _coconut_match_set_name_needle  #218 (line in Coconut source)
                    haystack = _coconut_match_set_name_haystack  #218 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_34, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_34, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_34, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_35, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_35, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_35, _coconut.str_like_types)):  #218 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, needle), (_, haystack)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #218 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(  #218 (line in Coconut source)
                        isJust(lookupKey(needle.asText, haystack))  #219 (line in Coconut source)
                        or any((looseEquals(needle, x) for x in fromMaybe([], haystack.asList))))  #220 (line in Coconut source)

        if not _coconut_match_check_4:  #222 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #222 (line in Coconut source)
                if _coconut_match_args_len == 1:  #222 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0]  #222 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 1):  #222 (line in Coconut source)
                        if not _coconut_match_kwargs:  #222 (line in Coconut source)
                            _coconut_match_check_4 = True  #222 (line in Coconut source)
                if _coconut_match_check_4:  #222 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #222 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #222 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(False)  #222 (line in Coconut source)

        if not _coconut_match_check_4:  #223 (line in Coconut source)
            if _coconut_match_args_len == 1:  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_4 = True  #223 (line in Coconut source)
            if _coconut_match_check_4:  #223 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #223 (line in Coconut source)



        if _coconut_match_check_4 is False:  #215 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnIn', _coconut_match_args, _coconut_match_kwargs)  #215 (line in Coconut source)




if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def gfnContains(args: Arguments) -> _Result:  #226 (line in Coconut source)
        """Whether a list has all of the other arguments in it."""  #226 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #229 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #229 (line in Coconut source)
            return _result(False)  #229 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #230 (line in Coconut source)
        _coconut_case_item_13 = args  #230 (line in Coconut source)
        if _coconut.bool():  #230 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #230 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) >= 1  #230 (line in Coconut source)
            _coconut_case_item_14 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_14, (_coconut.str, _coconut.bytes))  #230 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_14) == 2  #230 (line in Coconut source)
            xs = _coconut_case_item_14[1]  # pyright: ignore[reportGeneralTypeIssues]  #230 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_13)[1:]  #230 (line in Coconut source)
            return warnFromMaybe(  #230 (line in Coconut source)
                TypeError_(["list",], Just(show(xs))), [], xs.asList  #231 (line in Coconut source)
                ).__fmap__(lambda items: toGVal(  #232 (line in Coconut source)
                all((any((looseEquals(x, item) for item in items)) for x in _values(rest)))))  #233 (line in Coconut source)


        # Numbers:


        raise _coconut.NotImplementedError  #226 (line in Coconut source)
else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #226 (line in Coconut source)
    def gfnContains(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
        """Whether a list has all of the other arguments in it."""  #226 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        if not _coconut_match_check_5:  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #229 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list) or _coconut.isinstance(_coconut_match_temp_37, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_37, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_37) == 0):  #229 (line in Coconut source)
                    if not _coconut_match_kwargs:  #229 (line in Coconut source)
                        _coconut_match_check_5 = True  #229 (line in Coconut source)
            if _coconut_match_check_5:  #229 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_37, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_37, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_37, _coconut.str_like_types)):  #229 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)

                return _coconut_tail_call_of(_result)(False)  #229 (line in Coconut source)

        if not _coconut_match_check_5:  #230 (line in Coconut source)
            if _coconut_match_args_len == 1:  #230 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #230 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #230 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_38) >= 1:  #230 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_temp_38[0]  #230 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list) or _coconut.isinstance(_coconut_match_temp_39, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_39, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_39) == 2):  #230 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_39[1]  #230 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_38[1:]  #230 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_40  #230 (line in Coconut source)
                            if not _coconut_match_kwargs:  #230 (line in Coconut source)
                                _coconut_match_check_5 = True  #230 (line in Coconut source)
            if _coconut_match_check_5:  #230 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #230 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #230 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_39, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_39, _coconut.str_like_types)):  #230 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, xs), *rest])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)

                return _coconut_tail_call_of(warnFromMaybe(  #230 (line in Coconut source)
                    TypeError_(["list",], Just(show(xs))), [], xs.asList  #231 (line in Coconut source)
                    ).__fmap__)(lambda items: toGVal(  #232 (line in Coconut source)
                    all((any((looseEquals(x, item) for item in items)) for x in _values(rest)))))  #233 (line in Coconut source)






        if _coconut_match_check_5 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnContains', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def _divided(  #240 (line in Coconut source)
    name: str,  #241 (line in Coconut source)
    divide: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #242 (line in Coconut source)
    args: Arguments  #243 (line in Coconut source)
    ) -> _Result:  #244 (line in Coconut source)
    """A number divided by all of the others."""  #245 (line in Coconut source)
    first, *rest = [int_or(name, x) for x in _values(args)] or [0,]  #246 (line in Coconut source)
    below = reduce((_coconut.operator.mul), rest, 1)  #247 (line in Coconut source)
    if below == 0:  #248 (line in Coconut source)
        return _coconut_tail_call_of(throwHere)(RuntimeError_("division by zero"))  #249 (line in Coconut source)
    return _coconut_tail_call_of(_result)(divide(first, below))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_divided)  #240 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def int_or(name: str, x: GVal) -> T.Any:  #253 (line in Coconut source)
    """A number, which is a whole one for the operators that need those."""  #254 (line in Coconut source)
    _coconut_where_number_0 = fromMaybe(Scientific(1), x.asNumber)  #258 (line in Coconut source)


    if name == "ratio":  #256 (line in Coconut source)
        return _coconut_tail_call_of(toRealFloat)(_coconut_where_number_0)  #256 (line in Coconut source)
    return _coconut_tail_call_of(_math.floor)(_coconut_where_number_0)  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(int_or)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def difference(xs: _coconut.typing.Sequence[Scientific]) -> Scientific:  #261 (line in Coconut source)
    """
    difference :: Num a => [a] -> a
    """  #264 (line in Coconut source)
    if xs:  #265 (line in Coconut source)
        return sum(map((_coconut_minus), xs[1:]), xs[0])  #265 (line in Coconut source)
    return _coconut_tail_call_of(Scientific)(0)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #261 (line in Coconut source)


gfnDivisibleBy = _coconut_lambda_partial(binaryFunc, lambda x, y: toGVal(  #268 (line in Coconut source)
    toInteger(x).__bind__(lambda m: toInteger(y).__bind__(  #269 (line in Coconut source)
        lambda n: Just(m % n == 0) if n else nothing))))  #270 (line in Coconut source)

gfnEven = _coconut_lambda_partial(unaryFunc, lambda x: toGVal(toInteger(x).__fmap__(lambda n: n % 2 == 0)))  #274 (line in Coconut source)
gfnOdd = _coconut_lambda_partial(unaryFunc, lambda x: toGVal(toInteger(x).__fmap__(lambda n: n % 2 == 1)))  #275 (line in Coconut source)


if TYPE_CHECKING:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def gfnFileSizeFormat(args: Arguments) -> _Result:  #278 (line in Coconut source)
        """filesizeformat(size, binary=false)"""  #278 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #281 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #281 (line in Coconut source)
            _coconut_case_item_15 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #281 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_15, (_coconut.str, _coconut.bytes))  #281 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 2  #281 (line in Coconut source)
            _coconut_case_size_0 = _coconut_case_item_15[1]  # pyright: ignore[reportGeneralTypeIssues]  #281 (line in Coconut source)
            return _result(_coconut_case_size_0.asNumber.__fmap__(_coconut_base_compose(round, (_coconut_partial(formatFileSize, False), 0, False))))  #281 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #282 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 2 and _coconut.bool():  #282 (line in Coconut source)
            _coconut_case_item_16 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_16, (_coconut.str, _coconut.bytes))  #282 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_16) == 2  #282 (line in Coconut source)
            _coconut_case_item_17 = args[1]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_17, (_coconut.str, _coconut.bytes))  #282 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 2  #282 (line in Coconut source)
            _coconut_case_size_1 = _coconut_case_item_16[1]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            binary = _coconut_case_item_17[1]  # pyright: ignore[reportGeneralTypeIssues]  #282 (line in Coconut source)
            return _result(  #282 (line in Coconut source)
                _coconut_case_size_1.asNumber.__fmap__(_coconut_base_compose(round, (_coconut_partial(formatFileSize, binary.asBoolean), 0, False))))  #283 (line in Coconut source)
        return _Pure(null)  #285 (line in Coconut source)


else:  #278 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #278 (line in Coconut source)
    def gfnFileSizeFormat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)
        """filesizeformat(size, binary=false)"""  #278 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        if not _coconut_match_check_6:  #281 (line in Coconut source)
            if not TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #281 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 1:  #281 (line in Coconut source)
                if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[0]  #281 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list) or _coconut.isinstance(_coconut_match_temp_41, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_41, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_41) == 1):  #281 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_temp_41[0]  #281 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2):  #281 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_42[1]  #281 (line in Coconut source)
                            if not _coconut_match_kwargs:  #281 (line in Coconut source)
                                _coconut_match_check_6 = True  #281 (line in Coconut source)
                if _coconut_match_check_6:  #281 (line in Coconut source)
                    size = _coconut_match_set_name_size  #281 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_41, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_41, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_41, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #281 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, size)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #281 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(size.asNumber.__fmap__(_coconut_base_compose(round, (_coconut_partial(formatFileSize, False), 0, False))))  #281 (line in Coconut source)

        if not _coconut_match_check_6:  #282 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #282 (line in Coconut source)
                if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #282 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 2):  #282 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_temp_43[0]  #282 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_43[1]  #282 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2) and ((_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list) or _coconut.isinstance(_coconut_match_temp_45, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_45, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_45) == 2):  #282 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_44[1]  #282 (line in Coconut source)
                            _coconut_match_set_name_binary = _coconut_match_temp_45[1]  #282 (line in Coconut source)
                            if not _coconut_match_kwargs:  #282 (line in Coconut source)
                                _coconut_match_check_6 = True  #282 (line in Coconut source)
                if _coconut_match_check_6:  #282 (line in Coconut source)
                    size = _coconut_match_set_name_size  #282 (line in Coconut source)
                    binary = _coconut_match_set_name_binary  #282 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_45, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_45, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_45, _coconut.str_like_types)):  #282 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, size), (_, binary)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #282 (line in Coconut source)

                    return _coconut_tail_call_of(_result)(  #282 (line in Coconut source)
                        size.asNumber.__fmap__(_coconut_base_compose(round, (_coconut_partial(formatFileSize, binary.asBoolean), 0, False))))  #283 (line in Coconut source)

        if not _coconut_match_check_6:  #285 (line in Coconut source)
            if _coconut_match_args_len == 1:  #285 (line in Coconut source)
                if not _coconut_match_kwargs:  #285 (line in Coconut source)
                    _coconut_match_check_6 = True  #285 (line in Coconut source)
            if _coconut_match_check_6:  #285 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #285 (line in Coconut source)



        if _coconut_match_check_6 is False:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnFileSizeFormat', _coconut_match_args, _coconut_match_kwargs)  #278 (line in Coconut source)




def formatFileSize(binary: bool, size: int) -> str:  #288 (line in Coconut source)
    """
    formatFileSize :: Bool -> Integer -> String
    """  #291 (line in Coconut source)
    _coconut_where_units_0 = (  #293 (line in Coconut source)
        ("B", "kiB", "MiB", "GiB", "TiB", "PiB") if binary  #294 (line in Coconut source)
        else ("B", "kB", "MB", "GB", "TB", "PB"))  #295 (line in Coconut source)
    _coconut_where_base_0 = 1024 if binary else 1000  #297 (line in Coconut source)
    _coconut_where_power_0 = max((i for i in range(len(_coconut_where_units_0)) if _coconut_where_base_0**i <= size), default=0)  #298 (line in Coconut source)
    _coconut_where_name_0 = _coconut_where_units_0[_coconut_where_power_0]  #299 (line in Coconut source)
    # (in tenths, rounded as Haskell does)
    _coconut_where_whole_0, _coconut_where_rest_0 = divmod(size, _coconut_where_base_0**_coconut_where_power_0)  #301 (line in Coconut source)
    _coconut_where_shown_0 = str(_coconut_where_whole_0) if _coconut_where_rest_0 == 0 else formatScientific(  #302 (line in Coconut source)
        Fixed(), Just(1), fromFloatDigits(size / _coconut_where_base_0**_coconut_where_power_0))  #303 (line in Coconut source)


    # Lists and dicts:


    return _coconut_where_shown_0 + " " + _coconut_where_name_0  #292 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(formatFileSize)  #288 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def gfnConcat(args: Arguments) -> _Result:  #310 (line in Coconut source)
    if args:  #311 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(reduce(gappend, _values(args)))  #311 (line in Coconut source)
    return _coconut_tail_call_of(_result)(False)  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnConcat)  #310 (line in Coconut source)


if TYPE_CHECKING:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    def gfnLength(args: Arguments) -> _Result:  #314 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #316 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #316 (line in Coconut source)
            return _Pure(null)  #316 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #317 (line in Coconut source)
        _coconut_case_item_18 = args  #317 (line in Coconut source)
        if _coconut.bool():  #317 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_18, (_coconut.str, _coconut.bytes))  #317 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_18) >= 1  #317 (line in Coconut source)
            _coconut_case_item_19 = _coconut_case_item_18[0]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_19, (_coconut.str, _coconut.bytes))  #317 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 2  #317 (line in Coconut source)
            x = _coconut_case_item_19[1]  # pyright: ignore[reportGeneralTypeIssues]  #317 (line in Coconut source)
            return _result(len(  #317 (line in Coconut source)
                x.asDictItems.x if (isinstance)(x.asDictItems, Just) else  #318 (line in Coconut source)
                x.asList.x if (isinstance)(x.asList, Just)  #319 (line in Coconut source)
                else x.asText))  #320 (line in Coconut source)


        raise _coconut.NotImplementedError  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    @_coconut_tco  #314 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #314 (line in Coconut source)
    def gfnLength(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        if not _coconut_match_check_7:  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #316 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list) or _coconut.isinstance(_coconut_match_temp_46, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_46, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_46) == 0):  #316 (line in Coconut source)
                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                        _coconut_match_check_7 = True  #316 (line in Coconut source)
            if _coconut_match_check_7:  #316 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_46, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_46, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_46, _coconut.str_like_types)):  #316 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #316 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #316 (line in Coconut source)

        if not _coconut_match_check_7:  #317 (line in Coconut source)
            if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #317 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #317 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_47) >= 1:  #317 (line in Coconut source)
                        _coconut_match_temp_48 = _coconut_match_temp_47[0]  #317 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list) or _coconut.isinstance(_coconut_match_temp_48, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_48, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_48) == 2):  #317 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_48[1]  #317 (line in Coconut source)
                            if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                _coconut_match_check_7 = True  #317 (line in Coconut source)
            if _coconut_match_check_7:  #317 (line in Coconut source)
                x = _coconut_match_set_name_x  #317 (line in Coconut source)
                if _coconut_match_check_7 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_48, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_48, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_48, _coconut.str_like_types)):  #317 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, x), *_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #317 (line in Coconut source)

                return _coconut_tail_call_of(_result)(len(  #317 (line in Coconut source)
                    x.asDictItems.x if (isinstance)(x.asDictItems, Just) else  #318 (line in Coconut source)
                    x.asList.x if (isinstance)(x.asList, Just)  #319 (line in Coconut source)
                    else x.asText))  #320 (line in Coconut source)



        if _coconut_match_check_7 is False:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnLength', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)




@_coconut_tco  #324 (line in Coconut source)
def _slice(xs: T.Any, start: int, size: Maybe[int]) -> T.Any:  #324 (line in Coconut source)
    _coconut_where_rest_1 = xs[max(start + len(xs) if start < 0 else start, 0):]  #326 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(_coconut_where_rest_1, lambda n: _coconut_where_rest_1[:max(n, 0)], size)  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_slice)  #324 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def _sliced(x: GVal, start: GVal, length: GVal) -> _Result:  #329 (line in Coconut source)
    _coconut_where_cut_0 = _coconut_complex_partial(_slice, {1:  #335 (line in Coconut source)
        maybe(0, round, start.asNumber), 2: length.asNumber.__fmap__(round)}, 3, ())  #336 (line in Coconut source)


    return _coconut_tail_call_of(_Pure)(  #330 (line in Coconut source)
        orderedDict(_coconut_where_cut_0(x.asDictItems.x)) if (isinstance)(x.asDictItems, Just)  #331 (line in Coconut source)
        else toGVal(_coconut_where_cut_0(x.asList.x)) if (isinstance)(x.asList, Just)  #332 (line in Coconut source)
        else toGVal(_coconut_where_cut_0(x.asText)))  #333 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sliced)  #329 (line in Coconut source)


gfnSlice = _coconut_partial(_with_args,  #340 (line in Coconut source)
    "slice",  #341 (line in Coconut source)
    "expected: (slicee, start=0, length=null)",  #342 (line in Coconut source)
    [("slicee", null), ("start", null), ("length", null)],  #343 (line in Coconut source)
    _sliced)  #344 (line in Coconut source)

gfnReverse = _coconut_lambda_partial(_with_args,  #347 (line in Coconut source)
    "reverse",  #348 (line in Coconut source)
    "expected: (reversee)",  #349 (line in Coconut source)
    [("reversee", null),],  #350 (line in Coconut source)
    lambda xs: _result(xs.asList.__fmap__(_coconut.operator.itemgetter((_coconut.slice(None, None, -1))))))  #351 (line in Coconut source)


def _lists(args: Arguments) -> T.List[_coconut.typing.Sequence[GVal]]:  #355 (line in Coconut source)
    return [fromMaybe([], x.asList) for x in _values(args)]  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lists)  #355 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def gfnZip(args: Arguments) -> _Result:  #359 (line in Coconut source)
    return _coconut_tail_call_of(_result)([[*xs,] for xs in zip(*_lists(args))])  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnZip)  #359 (line in Coconut source)


if TYPE_CHECKING:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def gfnZipWith(args: Arguments) -> _Result:  #363 (line in Coconut source)
        """zipwith(f, xs, ys, …)"""  #363 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #366 (line in Coconut source)
        _coconut_case_item_20 = args  #366 (line in Coconut source)
        if _coconut.bool():  #366 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_20, (_coconut.str, _coconut.bytes))  #366 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_20) >= 1  #366 (line in Coconut source)
            _coconut_case_item_21 = _coconut_case_item_20[0]  # pyright: ignore[reportGeneralTypeIssues]  #366 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_21, (_coconut.str, _coconut.bytes))  #366 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 2  #366 (line in Coconut source)
            func = _coconut_case_item_21[1]  # pyright: ignore[reportGeneralTypeIssues]  #366 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_20)[1:]  #366 (line in Coconut source)
            if isJust(func.asFunction):  #366 (line in Coconut source)
                _coconut_where_names_0 = [name for name, _ in rest]  #369 (line in Coconut source)
                return traverse(  #366 (line in Coconut source)
                    lambda xs: _called(func, [*zip(_coconut_where_names_0, xs),]), list(zip(*_lists(rest)))  #367 (line in Coconut source)
                    ).__fmap__(toGVal) if rest else _result([])  #368 (line in Coconut source)

        return _wrong("zipwith", "")  #370 (line in Coconut source)


else:  #363 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #363 (line in Coconut source)
    def gfnZipWith(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #363 (line in Coconut source)
        """zipwith(f, xs, ys, …)"""  #363 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #363 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #363 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #363 (line in Coconut source)
        if not _coconut_match_check_8:  #366 (line in Coconut source)
            if _coconut_match_args_len == 1:  #366 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #366 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #366 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_49) >= 1:  #366 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #366 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list) or _coconut.isinstance(_coconut_match_temp_50, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_50, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_50) == 2):  #366 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_50[1]  #366 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_temp_49[1:]  #366 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_51  #366 (line in Coconut source)
                            if not _coconut_match_kwargs:  #366 (line in Coconut source)
                                _coconut_match_check_8 = True  #366 (line in Coconut source)
            if _coconut_match_check_8:  #366 (line in Coconut source)
                func = _coconut_match_set_name_func  #366 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #366 (line in Coconut source)
                if isJust(func.asFunction):  #366 (line in Coconut source)
                    if _coconut_match_check_8 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_50, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_50, _coconut.str_like_types)):  #366 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, func), *rest] if isJust(func.asFunction))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #366 (line in Coconut source)

                    _coconut_where_names_0 = [name for name, _ in rest]  #369 (line in Coconut source)
                    if rest:  #368 (line in Coconut source)
                        return _coconut_tail_call_of(traverse(  #366 (line in Coconut source)
                            lambda xs: _called(func, [*zip(_coconut_where_names_0, xs),]), list(zip(*_lists(rest)))  #367 (line in Coconut source)
                            ).__fmap__)(toGVal)  #368 (line in Coconut source)
                    return _coconut_tail_call_of(_result)([])  #368 (line in Coconut source)

                else:  #366 (line in Coconut source)
                    _coconut_match_check_8 = False  #366 (line in Coconut source)

        if not _coconut_match_check_8:  #370 (line in Coconut source)
            if _coconut_match_args_len == 1:  #370 (line in Coconut source)
                if not _coconut_match_kwargs:  #370 (line in Coconut source)
                    _coconut_match_check_8 = True  #370 (line in Coconut source)
            if _coconut_match_check_8:  #370 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("zipwith", "")  #370 (line in Coconut source)



        if _coconut_match_check_8 is False:  #363 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnZipWith', _coconut_match_args, _coconut_match_kwargs)  #363 (line in Coconut source)




@_coconut_tco  #373 (line in Coconut source)
def _mapped(xs: GVal, func: GVal, attribute: GVal) -> _Result:  #373 (line in Coconut source)
    _coconut_where_func_of_0 = fromMaybe(  #382 (line in Coconut source)
        lambda args: _Pure(lookupLooseDef(null, attribute, args[0][1])), func.asFunction)  #383 (line in Coconut source)


    if (isinstance)(xs.asDictItems, Just):  #375 (line in Coconut source)
        return _coconut_tail_call_of(traverse(lambda pair: _coconut_where_func_of_0([(nothing, pair[1]),]).__fmap__(lambda y: (pair[0], y)),  #375 (line in Coconut source)
                [*xs.asDictItems.x,]  #376 (line in Coconut source)
            ).__fmap__)(orderedDict)  #377 (line in Coconut source)
    if (isinstance)(xs.asList, Just):  #378 (line in Coconut source)
        return _coconut_tail_call_of(traverse(lambda x: _coconut_where_func_of_0([(nothing, x),]), [*xs.asList.x,]).__fmap__)(toGVal)  #378 (line in Coconut source)
    return _coconut_tail_call_of(_Pure)(null)  #380 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapped)  #373 (line in Coconut source)


gfnMap = _coconut_partial(_with_args,  #387 (line in Coconut source)
    "map",  #388 (line in Coconut source)
    "expected: (collection, function) or (collection, attribute=…)",  #389 (line in Coconut source)
    [("collection", null), ("function", null), ("attribute", null)],  #390 (line in Coconut source)
    _mapped)  #391 (line in Coconut source)


if TYPE_CHECKING:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    def gfnFilter(args: Arguments) -> _Result:  #395 (line in Coconut source)
        """filter(list, predicate, …), whose other arguments go to the predicate"""  #395 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #398 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #398 (line in Coconut source)
            return _Pure(null)  #398 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #399 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #399 (line in Coconut source)
            _coconut_case_item_22 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #399 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_22, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_22, (_coconut.str, _coconut.bytes))  #399 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_22) == 2  #399 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_22[1]  # pyright: ignore[reportGeneralTypeIssues]  #399 (line in Coconut source)
            return _Pure(_coconut_case_xs_0)  #399 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #400 (line in Coconut source)
        _coconut_case_item_23 = args  #400 (line in Coconut source)
        if _coconut.bool():  #400 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_23, (_coconut.str, _coconut.bytes))  #400 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_23) >= 2  #400 (line in Coconut source)
            _coconut_case_item_24 = _coconut_case_item_23[0]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_24, (_coconut.str, _coconut.bytes))  #400 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_24) == 2  #400 (line in Coconut source)
            _coconut_case_item_25 = _coconut_case_item_23[1]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_25, (_coconut.str, _coconut.bytes))  #400 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_25) == 2  #400 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_24[1]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            test = _coconut_case_item_25[1]  # pyright: ignore[reportGeneralTypeIssues]  #400 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_23)[2:]  #400 (line in Coconut source)
            if isJust(test.asFunction):  #400 (line in Coconut source)
                return filterM(  #400 (line in Coconut source)
                    lambda x: _called(test, [(nothing, x), *rest]).__fmap__(((lambda _coconut_obj: _coconut_obj.asBoolean) if TYPE_CHECKING else _coconut.operator.attrgetter("asBoolean"))),  #401 (line in Coconut source)
                    [*fromMaybe([], _coconut_case_xs_1.asList),]  #402 (line in Coconut source)
                    ).__fmap__(toGVal)  #403 (line in Coconut source)
        return throwHere(NotAFunctionError())  #404 (line in Coconut source)


else:  #395 (line in Coconut source)
    @_coconut_tco  #395 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #395 (line in Coconut source)
    def gfnFilter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #395 (line in Coconut source)
        """filter(list, predicate, …), whose other arguments go to the predicate"""  #395 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #395 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #395 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #395 (line in Coconut source)
        if not _coconut_match_check_9:  #398 (line in Coconut source)
            if not TYPE_CHECKING:  #398 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #398 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 0:  #398 (line in Coconut source)
                if _coconut_match_args_len == 1:  #398 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #398 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 0):  #398 (line in Coconut source)
                        if not _coconut_match_kwargs:  #398 (line in Coconut source)
                            _coconut_match_check_9 = True  #398 (line in Coconut source)
                if _coconut_match_check_9:  #398 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #398 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #398 (line in Coconut source)

                    return _coconut_tail_call_of(_Pure)(null)  #398 (line in Coconut source)

        if not _coconut_match_check_9:  #399 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 1:  #399 (line in Coconut source)
                if _coconut_match_args_len == 1:  #399 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[0]  #399 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list) or _coconut.isinstance(_coconut_match_temp_53, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_53, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_53) == 1):  #399 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_53[0]  #399 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list) or _coconut.isinstance(_coconut_match_temp_54, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_54, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_54) == 2):  #399 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_54[1]  #399 (line in Coconut source)
                            if not _coconut_match_kwargs:  #399 (line in Coconut source)
                                _coconut_match_check_9 = True  #399 (line in Coconut source)
                if _coconut_match_check_9:  #399 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #399 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_53, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_53, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_53, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_54, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_54, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_54, _coconut.str_like_types)):  #399 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, xs)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #399 (line in Coconut source)

                    return _coconut_tail_call_of(_Pure)(xs)  #399 (line in Coconut source)

        if not _coconut_match_check_9:  #400 (line in Coconut source)
            if _coconut_match_args_len == 1:  #400 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #400 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #400 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_55) >= 2:  #400 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #400 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_55[1]  #400 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_56, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_56) == 2) and ((_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list) or _coconut.isinstance(_coconut_match_temp_57, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_57, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_57) == 2):  #400 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_56[1]  #400 (line in Coconut source)
                            _coconut_match_set_name_test = _coconut_match_temp_57[1]  #400 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_temp_55[2:]  #400 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_58  #400 (line in Coconut source)
                            if not _coconut_match_kwargs:  #400 (line in Coconut source)
                                _coconut_match_check_9 = True  #400 (line in Coconut source)
            if _coconut_match_check_9:  #400 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #400 (line in Coconut source)
                test = _coconut_match_set_name_test  #400 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #400 (line in Coconut source)
                if isJust(test.asFunction):  #400 (line in Coconut source)
                    if _coconut_match_check_9 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_56, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_56, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_57, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_57, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_57, _coconut.str_like_types)):  #400 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, xs), (_, test), *rest] if isJust(test.asFunction))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #400 (line in Coconut source)

                    return _coconut_tail_call_of(filterM(  #400 (line in Coconut source)
                        lambda x: _called(test, [(nothing, x), *rest]).__fmap__(((lambda _coconut_obj: _coconut_obj.asBoolean) if TYPE_CHECKING else _coconut.operator.attrgetter("asBoolean"))),  #401 (line in Coconut source)
                        [*fromMaybe([], xs.asList),]  #402 (line in Coconut source)
                        ).__fmap__)(toGVal)  #403 (line in Coconut source)
                else:  #400 (line in Coconut source)
                    _coconut_match_check_9 = False  #400 (line in Coconut source)

        if not _coconut_match_check_9:  #404 (line in Coconut source)
            if _coconut_match_args_len == 1:  #404 (line in Coconut source)
                if not _coconut_match_kwargs:  #404 (line in Coconut source)
                    _coconut_match_check_9 = True  #404 (line in Coconut source)
            if _coconut_match_check_9:  #404 (line in Coconut source)

                return _coconut_tail_call_of(throwHere)(NotAFunctionError())  #404 (line in Coconut source)



        if _coconut_match_check_9 is False:  #395 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnFilter', _coconut_match_args, _coconut_match_kwargs)  #395 (line in Coconut source)




@_coconut_tco  #407 (line in Coconut source)
def _sorted(xs: GVal, by: GVal, backwards: GVal) -> _Result:  #407 (line in Coconut source)
    """
    By a function, a path of keys, the key of a dict ("__key"), or the value at
    a key; and always by its text.
    """  #411 (line in Coconut source)
    @_coconut_tco  #412 (line in Coconut source)
    def _coconut_where_key_of_0(item: (_coconut.typing.Tuple[str, GVal])) -> _Result:  #412 (line in Coconut source)
        if (isinstance)(by.asFunction, Just):  #418 (line in Coconut source)
            return _coconut_tail_call_of(_called)(by, [(nothing, item[1]),])  #418 (line in Coconut source)
        if (isinstance)(by.asList, Just):  #419 (line in Coconut source)
            return _coconut_tail_call_of(_Pure)(  #419 (line in Coconut source)
                    reduce(lambda x, key: lookupLooseDef(null, key, x), by.asList.x, item[1]))  #420 (line in Coconut source)
        if by.asText == "__key":  #422 (line in Coconut source)
            return _coconut_tail_call_of(_result)(item[0])  #422 (line in Coconut source)
        if by.isNull:  #423 (line in Coconut source)
            return _coconut_tail_call_of(_Pure)(item[1])  #423 (line in Coconut source)
        return _coconut_tail_call_of(_Pure)(lookupLooseDef(null, by, item[1]))  #424 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_key_of_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "GVal": lambda: GVal, "_Result": lambda: _Result})  #417 (line in Coconut source)


    _coconut_where_items_0: T.List[(_coconut.typing.Tuple[str, GVal])] = [*fromMaybe(  #427 (line in Coconut source)
        [(str(i), x) for i, x in enumerate(fromMaybe([], xs.asList))], xs.asDictItems),]  #428 (line in Coconut source)
    _coconut_where_pack_0: _coconut.typing.Callable[[T.List[(_coconut.typing.Tuple[str, GVal])]], GVal] = (  #430 (line in Coconut source)
        orderedDict if isDict(xs)  #431 (line in Coconut source)
        else (lambda pairs: toGVal([x for _, x in pairs])) if isList(xs)  #432 (line in Coconut source)
        else const(null))  #433 (line in Coconut source)


    return _coconut_tail_call_of(traverse(  #412 (line in Coconut source)
        lambda item: _coconut_where_key_of_0(item).__fmap__(lambda key: (key.asText, item)),  #413 (line in Coconut source)
        _coconut_where_items_0).__fmap__)(lambda keyed: _coconut_where_pack_0(  #414 (line in Coconut source)
        [item for _, item in sorted(keyed, key=_coconut.operator.itemgetter((0)), reverse=backwards.asBoolean)]))  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted)  #407 (line in Coconut source)


gfnSort = _coconut_partial(_with_args,  #437 (line in Coconut source)
    "sort",  #438 (line in Coconut source)
    "expected: (sortee, by, reverse)",  #439 (line in Coconut source)
    [("sortee", null), ("by", null), ("reverse", False)],  #440 (line in Coconut source)
    _sorted)  #441 (line in Coconut source)


if TYPE_CHECKING:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def _dictsorted(xs: GVal, case_sensitive: GVal, by: GVal) -> _Result:  #445 (line in Coconut source)

        if by.asText in ("key", "value", "val"):  #447 (line in Coconut source)
            @_coconut_tco  #450 (line in Coconut source)
            def _coconut_where_by_what_0(item: (_coconut.typing.Tuple[str, GVal])) -> str:  #450 (line in Coconut source)
                _coconut_where_what_0 = item[0] if by.asText == "key" else item[1].asText  #453 (line in Coconut source)
                if case_sensitive.asBoolean:  #451 (line in Coconut source)
                    return _coconut_where_what_0  #451 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_where_what_0.upper)()  #451 (line in Coconut source)

            if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_by_what_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "GVal": lambda: GVal})  #450 (line in Coconut source)


            return _Pure(  #447 (line in Coconut source)
                orderedDict(sorted(fromMaybe([], xs.asDictItems), key=_coconut_where_by_what_0)))  #448 (line in Coconut source)

        return _wrong(  #454 (line in Coconut source)
            "dictsort",  #455 (line in Coconut source)
            "argument 'by' must be one of 'key', 'value', 'val', but found "  #456 (line in Coconut source)
            + f"'{by.asText}'")  #457 (line in Coconut source)


else:  #445 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    @_coconut_match_params('0 xs, case_sensitive, by', {"xs": 'GVal', "case_sensitive": 'GVal', "by": 'GVal', "return": '_Result'})  #445 (line in Coconut source)
    def _dictsorted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #445 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #445 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #445 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #445 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #445 (line in Coconut source)
        if not _coconut_match_check_10:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("case_sensitive" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("by" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #447 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("case_sensitive")  #447 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("by")  #447 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_59  #447 (line in Coconut source)
                _coconut_match_set_name_case_sensitive = _coconut_match_temp_60  #447 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_61  #447 (line in Coconut source)
                if not _coconut_match_kwargs:  #447 (line in Coconut source)
                    _coconut_match_check_10 = True  #447 (line in Coconut source)
            if _coconut_match_check_10:  #447 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #447 (line in Coconut source)
                case_sensitive = _coconut_match_set_name_case_sensitive  #447 (line in Coconut source)
                by = _coconut_match_set_name_by  #447 (line in Coconut source)
                if by.asText in ("key", "value", "val"):  #447 (line in Coconut source)

                    @_coconut_tco  #450 (line in Coconut source)
                    def _coconut_where_by_what_0(item: (_coconut.typing.Tuple[str, GVal])) -> str:  #451 (line in Coconut source)
                        _coconut_where_what_0 = item[0] if by.asText == "key" else item[1].asText  #453 (line in Coconut source)
                        if case_sensitive.asBoolean:  #451 (line in Coconut source)
                            return _coconut_where_what_0  #451 (line in Coconut source)
                        return _coconut_tail_call_of(_coconut_where_what_0.upper)()  #451 (line in Coconut source)

                    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_by_what_0, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "GVal": lambda: GVal})  #450 (line in Coconut source)


                    return _coconut_tail_call_of(_Pure)(  #447 (line in Coconut source)
                        orderedDict(sorted(fromMaybe([], xs.asDictItems), key=_coconut_where_by_what_0)))  #448 (line in Coconut source)

                else:  #447 (line in Coconut source)
                    _coconut_match_check_10 = False  #447 (line in Coconut source)

        if not _coconut_match_check_10:  #454 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #454 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("by" in _coconut_match_kwargs)):  #454 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("by")  #454 (line in Coconut source)
                _coconut_match_set_name_by = _coconut_match_temp_62  #454 (line in Coconut source)
                if not _coconut_match_kwargs:  #454 (line in Coconut source)
                    _coconut_match_check_10 = True  #454 (line in Coconut source)
            if _coconut_match_check_10:  #454 (line in Coconut source)
                by = _coconut_match_set_name_by  #454 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)(  #454 (line in Coconut source)
                    "dictsort",  #455 (line in Coconut source)
                    "argument 'by' must be one of 'key', 'value', 'val', but found "  #456 (line in Coconut source)
                    + f"'{by.asText}'")  #457 (line in Coconut source)



        if _coconut_match_check_10 is False:  #445 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _dictsorted', _coconut_match_args, _coconut_match_kwargs)  #445 (line in Coconut source)




gfnDictsort = _coconut_partial(_with_args,  #461 (line in Coconut source)
    "dictsort",  #462 (line in Coconut source)
    "expected: (dict, case_sensitive=false, by=null)",  #463 (line in Coconut source)
    [("dict", null), ("case_sensitive", null), ("by", "key")],  #464 (line in Coconut source)
    _dictsorted)  #465 (line in Coconut source)

gfnJSON = _coconut_lambda_partial(_with_args,  #468 (line in Coconut source)
    "json",  #469 (line in Coconut source)
    "expected: one argument",  #470 (line in Coconut source)
    [("val", null), ("pretty", True)],  #471 (line in Coconut source)
    lambda x, pretty: _result(  #472 (line in Coconut source)
        (encodePretty if pretty.asBoolean else encode)(toJSON(x)).decode()))  #473 (line in Coconut source)


# Functions:


if TYPE_CHECKING:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    def gfnApply(args: Arguments) -> _Result:  #481 (line in Coconut source)
        """apply(f, list, …), which calls f with what's in the list, and the rest"""  #481 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #484 (line in Coconut source)
        if (_coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0 or _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1):  #484 (line in Coconut source)
            return _Pure(null)  #484 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #485 (line in Coconut source)
        _coconut_case_item_26 = args  #485 (line in Coconut source)
        if _coconut.bool():  #485 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_26, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_26, (_coconut.str, _coconut.bytes))  #485 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_26) >= 2  #485 (line in Coconut source)
            _coconut_case_item_27 = _coconut_case_item_26[0]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_27, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_27, (_coconut.str, _coconut.bytes))  #485 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_27) == 2  #485 (line in Coconut source)
            _coconut_case_item_28 = _coconut_case_item_26[1]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_28, (_coconut.str, _coconut.bytes))  #485 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_28) == 2  #485 (line in Coconut source)
            func = _coconut_case_item_27[1]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            xs = _coconut_case_item_28[1]  # pyright: ignore[reportGeneralTypeIssues]  #485 (line in Coconut source)
            rest = _coconut.list(_coconut_case_item_26)[2:]  #485 (line in Coconut source)
            if isJust(func.asFunction):  #485 (line in Coconut source)
                return _called(func,  #485 (line in Coconut source)
                    [*((nothing, x) for x in fromMaybe([], xs.asList)), *rest])  #486 (line in Coconut source)
        return _wrong("apply", "Tried to call something that isn't a function")  #488 (line in Coconut source)


else:  #481 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #481 (line in Coconut source)
    def gfnApply(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #481 (line in Coconut source)
        """apply(f, list, …), which calls f with what's in the list, and the rest"""  #481 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #481 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #481 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #481 (line in Coconut source)
        if not _coconut_match_check_11:  #484 (line in Coconut source)
            if _coconut_match_args_len == 1:  #484 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #484 (line in Coconut source)
                if not _coconut_match_kwargs:  #484 (line in Coconut source)
                    _coconut_match_check_11 = True  #484 (line in Coconut source)
            _coconut_match_temp_64 = False  #484 (line in Coconut source)
            _coconut_match_temp_65 = False  #484 (line in Coconut source)
            if _coconut_match_check_11:  #484 (line in Coconut source)
                _coconut_match_check_11 = False  #484 (line in Coconut source)
                if not _coconut_match_check_11:  #484 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list) or _coconut.isinstance(_coconut_match_temp_63, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_63, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_63) == 0):  #484 (line in Coconut source)
                        _coconut_match_check_11 = True  #484 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_63, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_63, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_63, _coconut.str_like_types)):  #484 (line in Coconut source)
                        _coconut_match_temp_64 = True  #484 (line in Coconut source)

                if not _coconut_match_check_11:  #484 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_temp_63  #484 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list) or _coconut.isinstance(_coconut_match_temp_66, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_66, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_66) == 1):  #484 (line in Coconut source)
                        _coconut_match_check_11 = True  #484 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_66, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_66, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_66, _coconut.str_like_types)):  #484 (line in Coconut source)
                        _coconut_match_temp_65 = True  #484 (line in Coconut source)

            if _coconut_match_check_11:  #484 (line in Coconut source)
                if _coconut_match_check_11 and not TYPE_CHECKING and (_coconut_match_temp_64 or _coconut_match_temp_65):  #484 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([] or [_])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #484 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(null)  #484 (line in Coconut source)

        if not _coconut_match_check_11:  #485 (line in Coconut source)
            if _coconut_match_args_len == 1:  #485 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #485 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #485 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_67) >= 2:  #485 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_temp_67[0]  #485 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_67[1]  #485 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list) or _coconut.isinstance(_coconut_match_temp_68, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_68, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_68) == 2) and ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_69, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_69) == 2):  #485 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_68[1]  #485 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_69[1]  #485 (line in Coconut source)
                            _coconut_match_temp_70 = _coconut_match_temp_67[2:]  #485 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_70  #485 (line in Coconut source)
                            if not _coconut_match_kwargs:  #485 (line in Coconut source)
                                _coconut_match_check_11 = True  #485 (line in Coconut source)
            if _coconut_match_check_11:  #485 (line in Coconut source)
                func = _coconut_match_set_name_func  #485 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #485 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #485 (line in Coconut source)
                if isJust(func.asFunction):  #485 (line in Coconut source)
                    if _coconut_match_check_11 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_68, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_68, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_68, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #485 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, func), (_, xs), *rest] if isJust(func.asFunction))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #485 (line in Coconut source)

                    return _coconut_tail_call_of(_called)(func,  #485 (line in Coconut source)
                        [*((nothing, x) for x in fromMaybe([], xs.asList)), *rest])  #486 (line in Coconut source)
                else:  #485 (line in Coconut source)
                    _coconut_match_check_11 = False  #485 (line in Coconut source)

        if not _coconut_match_check_11:  #488 (line in Coconut source)
            if _coconut_match_args_len == 1:  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_11 = True  #488 (line in Coconut source)
            if _coconut_match_check_11:  #488 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("apply", "Tried to call something that isn't a function")  #488 (line in Coconut source)



        if _coconut_match_check_11 is False:  #481 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnApply', _coconut_match_args, _coconut_match_kwargs)  #481 (line in Coconut source)




if TYPE_CHECKING:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    def gfnCompose(args: Arguments) -> _Result:  #491 (line in Coconut source)
        """compose(f, g, …), which is x -> f(g(…(x)))"""  #491 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #494 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 0:  #494 (line in Coconut source)
            return _wrong("compose", "expected at least one function")  #494 (line in Coconut source)
        if not all((isJust(x.asFunction) for _, x in args)):  #495 (line in Coconut source)
            return throwHere(NotAFunctionError())  #496 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #497 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and not _coconut.isinstance(args, (_coconut.str, _coconut.bytes)) and _coconut.len(args) == 1 and _coconut.bool():  #497 (line in Coconut source)
            _coconut_case_func_0 = _coconut_sentinel  #497 (line in Coconut source)
            _coconut_case_item_29 = args[0]  # pyright: ignore[reportGeneralTypeIssues]  #497 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_29, (_coconut.str, _coconut.bytes))  #497 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_29) == 2  #497 (line in Coconut source)
            return _Pure(_coconut_case_func_0)  #497 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #498 (line in Coconut source)
        _coconut_case_item_30 = args  #498 (line in Coconut source)
        if _coconut.bool():  #498 (line in Coconut source)
            rest = last = _coconut_sentinel  #498 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_30, (_coconut.str, _coconut.bytes))  #498 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_30) >= 1  #498 (line in Coconut source)
            _coconut_case_item_31 = _coconut_case_item_30[-1]  # pyright: ignore[reportGeneralTypeIssues]  #498 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_31, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_31, (_coconut.str, _coconut.bytes))  #498 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_31) == 2  #498 (line in Coconut source)
            return _Pure(fromFunction(lambda xs: reduce(  #498 (line in Coconut source)
                lambda result, func: result.__bind__(lambda x: func([(nothing, x),])),  #499 (line in Coconut source)
                [_coconut_partial(_called, func) for _, func in reversed(rest)],  #500 (line in Coconut source)
                _called(last, xs))))  #501 (line in Coconut source)


        raise _coconut.NotImplementedError  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    @_coconut_tco  #491 (line in Coconut source)
    @_coconut_match_params('0 args', {"args": 'Arguments', "return": '_Result'})  #491 (line in Coconut source)
    def gfnCompose(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #491 (line in Coconut source)
        """compose(f, g, …), which is x -> f(g(…(x)))"""  #491 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #491 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #491 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #491 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #491 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #491 (line in Coconut source)
        if not _coconut_match_check_12:  #494 (line in Coconut source)
            if _coconut_match_args_len == 1:  #494 (line in Coconut source)
                _coconut_match_temp_71 = _coconut_match_args[0]  #494 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list) or _coconut.isinstance(_coconut_match_temp_71, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_71, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_71) == 0):  #494 (line in Coconut source)
                    if not _coconut_match_kwargs:  #494 (line in Coconut source)
                        _coconut_match_check_12 = True  #494 (line in Coconut source)
            if _coconut_match_check_12:  #494 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #494 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #494 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_71, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_71, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_71, _coconut.str_like_types)):  #494 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #494 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("compose", "expected at least one function")  #494 (line in Coconut source)

        if not _coconut_match_check_12:  #495 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #495 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("args" in _coconut_match_kwargs)):  #495 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("args")  #495 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_72  #495 (line in Coconut source)
                if not _coconut_match_kwargs:  #495 (line in Coconut source)
                    _coconut_match_check_12 = True  #495 (line in Coconut source)
            if _coconut_match_check_12:  #495 (line in Coconut source)
                args = _coconut_match_set_name_args  #495 (line in Coconut source)
                if not TYPE_CHECKING:  #495 (line in Coconut source)
                    args, = _coconut_match_iterators_0.give_all(args)  #495 (line in Coconut source)
                if not all((isJust(x.asFunction) for _, x in args)):  #495 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #495 (line in Coconut source)
                        args, = _coconut_match_iterators_0.finish((0,), args)  #495 (line in Coconut source)

                    return _coconut_tail_call_of(throwHere)(NotAFunctionError())  #496 (line in Coconut source)
                else:  #495 (line in Coconut source)
                    _coconut_match_check_12 = False  #495 (line in Coconut source)

        if not _coconut_match_check_12:  #497 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #497 (line in Coconut source)
            if _coconut_match_args_len == 1:  #497 (line in Coconut source)
                _coconut_match_temp_73 = _coconut_match_args[0]  #497 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list) or _coconut.isinstance(_coconut_match_temp_73, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_73, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_73) == 1):  #497 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_temp_73[0]  #497 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list) or _coconut.isinstance(_coconut_match_temp_74, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_74, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_74) == 2):  #497 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_74[1]  #497 (line in Coconut source)
                        if not _coconut_match_kwargs:  #497 (line in Coconut source)
                            _coconut_match_check_12 = True  #497 (line in Coconut source)
            if _coconut_match_check_12:  #497 (line in Coconut source)
                func = _coconut_match_set_name_func  #497 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #497 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #497 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_73, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_73, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_73, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_74, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_74, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_74, _coconut.str_like_types)):  #497 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, func)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #497 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(func)  #497 (line in Coconut source)

        if not _coconut_match_check_12:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 1:  #498 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #498 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[0]), _coconut_match_args[0])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #498 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_75) >= 1:  #498 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75[-1]  #498 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list) or _coconut.isinstance(_coconut_match_temp_76, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_76, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_76) == 2):  #498 (line in Coconut source)
                            _coconut_match_set_name_last = _coconut_match_temp_76[1]  #498 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_temp_75[:-1]  #498 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_77  #498 (line in Coconut source)
                            if not _coconut_match_kwargs:  #498 (line in Coconut source)
                                _coconut_match_check_12 = True  #498 (line in Coconut source)
            if _coconut_match_check_12:  #498 (line in Coconut source)
                last = _coconut_match_set_name_last  #498 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #498 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #498 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #498 (line in Coconut source)
                if _coconut_match_check_12 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_76, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_76, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_76, _coconut.str_like_types)):  #498 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([*rest, (_, last)])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #498 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(fromFunction(lambda xs: reduce(  #498 (line in Coconut source)
                    lambda result, func: result.__bind__(lambda x: func([(nothing, x),])),  #499 (line in Coconut source)
                    [_coconut_partial(_called, func) for _, func in reversed(rest)],  #500 (line in Coconut source)
                    _called(last, xs))))  #501 (line in Coconut source)



        if _coconut_match_check_12 is False:  #491 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnCompose', _coconut_match_args, _coconut_match_kwargs)  #491 (line in Coconut source)




if TYPE_CHECKING:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    def gfnPartial(args: Arguments) -> _Result:  #505 (line in Coconut source)
        """partial(f, x, …), which is f with its first arguments"""  #505 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #508 (line in Coconut source)
        _coconut_case_item_32 = args  #508 (line in Coconut source)
        if _coconut.bool():  #508 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_32, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_32, (_coconut.str, _coconut.bytes))  #508 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_32) >= 1  #508 (line in Coconut source)
            _coconut_case_item_33 = _coconut_case_item_32[0]  # pyright: ignore[reportGeneralTypeIssues]  #508 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_33, (_coconut.str, _coconut.bytes))  #508 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_33) == 2  #508 (line in Coconut source)
            func = _coconut_case_item_33[1]  # pyright: ignore[reportGeneralTypeIssues]  #508 (line in Coconut source)
            given = _coconut.list(_coconut_case_item_32)[1:]  #508 (line in Coconut source)
            if isJust(func.asFunction):  #508 (line in Coconut source)
                return _Pure(  #508 (line in Coconut source)
                    fromFunction(lambda args: _called(func, [*given, *args])))  #509 (line in Coconut source)
        return _wrong("partial", "Argument must be a function")  #511 (line in Coconut source)


else:  #505 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    @_coconut_match_params('1 args', {"args": 'Arguments', "return": '_Result'})  #505 (line in Coconut source)
    def gfnPartial(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #505 (line in Coconut source)
        """partial(f, x, …), which is f with its first arguments"""  #505 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #505 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #505 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #505 (line in Coconut source)
        if not _coconut_match_check_13:  #508 (line in Coconut source)
            if _coconut_match_args_len == 1:  #508 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[0]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)):  #508 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut.list(_coconut_match_args[0]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[0]) is not _coconut.list else _coconut_match_args[0]  #508 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_78) >= 1:  #508 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_78[0]  #508 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list) or _coconut.isinstance(_coconut_match_temp_79, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_79, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_79) == 2):  #508 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_79[1]  #508 (line in Coconut source)
                            _coconut_match_temp_80 = _coconut_match_temp_78[1:]  #508 (line in Coconut source)
                            _coconut_match_set_name_given = _coconut_match_temp_80  #508 (line in Coconut source)
                            if not _coconut_match_kwargs:  #508 (line in Coconut source)
                                _coconut_match_check_13 = True  #508 (line in Coconut source)
            if _coconut_match_check_13:  #508 (line in Coconut source)
                func = _coconut_match_set_name_func  #508 (line in Coconut source)
                given = _coconut_match_set_name_given  #508 (line in Coconut source)
                if isJust(func.asFunction):  #508 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[0], _coconut.str_like_types)) or not (_coconut.isinstance(_coconut_match_temp_79, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_79, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_79, _coconut.str_like_types)):  #508 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([(_, func), *given] if isJust(func.asFunction))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #508 (line in Coconut source)

                    return _coconut_tail_call_of(_Pure)(  #508 (line in Coconut source)
                        fromFunction(lambda args: _called(func, [*given, *args])))  #509 (line in Coconut source)
                else:  #508 (line in Coconut source)
                    _coconut_match_check_13 = False  #508 (line in Coconut source)

        if not _coconut_match_check_13:  #511 (line in Coconut source)
            if _coconut_match_args_len == 1:  #511 (line in Coconut source)
                if not _coconut_match_kwargs:  #511 (line in Coconut source)
                    _coconut_match_check_13 = True  #511 (line in Coconut source)
            if _coconut_match_check_13:  #511 (line in Coconut source)

                return _coconut_tail_call_of(_wrong)("partial", "Argument must be a function")  #511 (line in Coconut source)



        if _coconut_match_check_13 is False:  #505 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def gfnPartial', _coconut_match_args, _coconut_match_kwargs)  #505 (line in Coconut source)




@_coconut_tco  #514 (line in Coconut source)
def gfnThrow(args: Arguments) -> _Result:  #514 (line in Coconut source)
    """throw(message, …)"""  #515 (line in Coconut source)
    return _coconut_tail_call_of(throwHere)(RuntimeError_("".join([x.asText for x in _values(args)])))  #516 (line in Coconut source)


# Dates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gfnThrow)  #514 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def gvalToDate(tz: TimeZone, g: GVal) -> Maybe[ZonedTime]:  #522 (line in Coconut source)
    """
    gvalToDate :: TimeZone -> GVal m -> Maybe ZonedTime
    -- the time that a dict, a list, or a text stands for, in a time zone if it
    --  doesn't say
    """  #527 (line in Coconut source)
    if isJust(by_dict := gvalDictToDate(tz, g)):  #529 (line in Coconut source)
        return by_dict  #529 (line in Coconut source)
    if isJust(by_list := gvalListToDate(tz, g)):  #530 (line in Coconut source)
        return by_list  #530 (line in Coconut source)
    return _coconut_tail_call_of(gvalAutoParseDate)(tz, g)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gvalToDate)  #522 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def gvalDictToDate(tz: TimeZone, g: GVal) -> Maybe[ZonedTime]:  #535 (line in Coconut source)
    """
    gvalDictToDate :: TimeZone -> GVal m -> Maybe ZonedTime
    """  #538 (line in Coconut source)
    from prelude.Text.Ginger.GVal import _to_day as _coconut_where__to_day_0  #539 (line in Coconut source)
    from prelude.Text.Ginger.GVal import _to_time as _coconut_where__to_time_0  #546 (line in Coconut source)
    _coconut_where_day_0 = _coconut_where__to_day_0(g)  #547 (line in Coconut source)
    _coconut_where_time_0 = _coconut_where__to_time_0(g)  #548 (line in Coconut source)


    if _coconut_where_day_0 == nothing and _coconut_where_time_0 == nothing:  #539 (line in Coconut source)
        return nothing  #539 (line in Coconut source)
    return _coconut_tail_call_of(Just)(ZonedTime(  #539 (line in Coconut source)
        LocalTime(  #540 (line in Coconut source)
            fromMaybe(fromGregorian(1970, 1, 1), _coconut_where_day_0),  #541 (line in Coconut source)
            fromMaybe(TimeOfDay(12, 0, 0), _coconut_where_time_0)),  #542 (line in Coconut source)
        fromMaybe(tz, ((_coconut_op_U7e_U21)(g, "tz")).__bind__(_coconut_partial(fromGVal, TimeZone)))))  #544 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gvalDictToDate)  #535 (line in Coconut source)


if TYPE_CHECKING:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    def _list_to_date(tz: TimeZone, parts: _coconut.typing.Sequence[GVal]) -> Maybe[ZonedTime]:  #551 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #553 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and not _coconut.isinstance(parts, (_coconut.str, _coconut.bytes)) and _coconut.len(parts) == 3:  #553 (line in Coconut source)
            year = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #553 (line in Coconut source)
            month = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #553 (line in Coconut source)
            day = parts[2]  # pyright: ignore[reportGeneralTypeIssues]  #553 (line in Coconut source)
            return _list_to_date(  #553 (line in Coconut source)
                tz, [year, month, day, toGVal(12), toGVal(0)])  #554 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #556 (line in Coconut source)
        _coconut_case_item_34 = parts  #556 (line in Coconut source)
        if _coconut.bool():  #556 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_34, (_coconut.str, _coconut.bytes))  #556 (line in Coconut source)
            _coconut_case_parts_0 = _coconut.list(_coconut_case_item_34)[0:]  #556 (line in Coconut source)
            if len(_coconut_case_parts_0) in (5, 6):  #556 (line in Coconut source)
                return _list_to_date(  #556 (line in Coconut source)
                    tz, [*_coconut_case_parts_0, toGVal(0 if len(_coconut_case_parts_0) == 5 else tz)])  #557 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #559 (line in Coconut source)
        _coconut_case_item_35 = parts  #559 (line in Coconut source)
        if _coconut.bool():  #559 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_35, (_coconut.str, _coconut.bytes))  #559 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_35) >= 1  #559 (line in Coconut source)
            zone = _coconut_case_item_35[-1]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            _coconut_case_parts_1 = _coconut.list(_coconut_case_item_35)[0:-1]  #559 (line in Coconut source)
            if len(_coconut_case_parts_1) == 6:  #559 (line in Coconut source)
                return traverse(toInt, _coconut_case_parts_1).__bind__(  #559 (line in Coconut source)
                    lambda ns: fromGVal(TimeZone, zone).__fmap__(_coconut_partial(ZonedTime,  #560 (line in Coconut source)
                        LocalTime(fromGregorian(*ns[:3]), TimeOfDay(ns[3], ns[4], ns[5])))))  #561 (line in Coconut source)
        return nothing  #564 (line in Coconut source)


else:  #551 (line in Coconut source)
    @_coconut_tco  #551 (line in Coconut source)
    @_coconut_match_params('2 tz, parts', {"tz": 'TimeZone', "parts": '_coconut.typing.Sequence[GVal]', "return": 'Maybe[ZonedTime]'})  #551 (line in Coconut source)
    def _list_to_date(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #551 (line in Coconut source)

        while True:  #551 (line in Coconut source)
            _coconut_match_check_14 = False  # type: _coconut.bool  #551 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #551 (line in Coconut source)

            _coconut_match_iterators_1 = _coconut_match_iterators()  #551 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #551 (line in Coconut source)
            if not _coconut_match_check_14:  #553 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tz" not in _coconut_match_kwargs):  #553 (line in Coconut source)
                    _coconut_match_set_name_tz = _coconut_match_args[0]  #553 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_args[1]  #553 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list) or _coconut.isinstance(_coconut_match_temp_81, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_81, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_81) == 3):  #553 (line in Coconut source)
                        _coconut_match_set_name_year = _coconut_match_temp_81[0]  #553 (line in Coconut source)
                        _coconut_match_set_name_month = _coconut_match_temp_81[1]  #553 (line in Coconut source)
                        _coconut_match_set_name_day = _coconut_match_temp_81[2]  #553 (line in Coconut source)
                        if not _coconut_match_kwargs:  #553 (line in Coconut source)
                            _coconut_match_check_14 = True  #553 (line in Coconut source)
                if _coconut_match_check_14:  #553 (line in Coconut source)
                    tz = _coconut_match_set_name_tz  #553 (line in Coconut source)
                    year = _coconut_match_set_name_year  #553 (line in Coconut source)
                    month = _coconut_match_set_name_month  #553 (line in Coconut source)
                    day = _coconut_match_set_name_day  #553 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #553 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #553 (line in Coconut source)
                    if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_81, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_81, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_81, _coconut.str_like_types)):  #553 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tz, [year, month, day])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #553 (line in Coconut source)

                    try:  #553 (line in Coconut source)
                        _coconut_tre_check_0 = _list_to_date is _coconut_recursive_func_0  #553 (line in Coconut source)
                    except _coconut.NameError:  #553 (line in Coconut source)
                        _coconut_tre_check_0 = False  #553 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #553 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (  #553 (line in Coconut source)
                            tz, [year, month, day, toGVal(12), toGVal(0)],), {}  #554 (line in Coconut source)
                        continue  #553 (line in Coconut source)
                    else:  #553 (line in Coconut source)
                        return _coconut_tail_call_of(_list_to_date)(  #553 (line in Coconut source)
                            tz, [year, month, day, toGVal(12), toGVal(0)])  #554 (line in Coconut source)


            if not _coconut_match_check_14:  #556 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tz" not in _coconut_match_kwargs):  #556 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #556 (line in Coconut source)
                        _coconut_match_set_name_tz = _coconut_match_args[0]  #556 (line in Coconut source)
                        _coconut_match_temp_82 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1]))  #556 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_82  #556 (line in Coconut source)
                        if not _coconut_match_kwargs:  #556 (line in Coconut source)
                            _coconut_match_check_14 = True  #556 (line in Coconut source)
                if _coconut_match_check_14:  #556 (line in Coconut source)
                    tz = _coconut_match_set_name_tz  #556 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #556 (line in Coconut source)
                    if len(parts) in (5, 6):  #556 (line in Coconut source)
                        if _coconut_match_iterators_1 and not TYPE_CHECKING:  #556 (line in Coconut source)
                            _coconut_match_iterators_1.clear()  #556 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #556 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tz, [*parts] if len(parts) in (5, 6))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #556 (line in Coconut source)

                        try:  #556 (line in Coconut source)
                            _coconut_tre_check_0 = _list_to_date is _coconut_recursive_func_0  #556 (line in Coconut source)
                        except _coconut.NameError:  #556 (line in Coconut source)
                            _coconut_tre_check_0 = False  #556 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #556 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #556 (line in Coconut source)
                                tz, [*parts, toGVal(0 if len(parts) == 5 else tz)],), {}  #557 (line in Coconut source)
                            continue  #556 (line in Coconut source)
                        else:  #556 (line in Coconut source)
                            return _coconut_tail_call_of(_list_to_date)(  #556 (line in Coconut source)
                                tz, [*parts, toGVal(0 if len(parts) == 5 else tz)])  #557 (line in Coconut source)

                    else:  #556 (line in Coconut source)
                        _coconut_match_check_14 = False  #556 (line in Coconut source)

            if not _coconut_match_check_14:  #559 (line in Coconut source)
                if _coconut_match_args_len == 2:  #559 (line in Coconut source)
                    if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #559 (line in Coconut source)
                        _coconut_match_temp_83 = _coconut.list(_coconut_match_iterators_1.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #559 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_83) >= 1:  #559 (line in Coconut source)
                            _coconut_match_set_name_zone = _coconut_match_temp_83[-1]  #559 (line in Coconut source)
                            _coconut_match_temp_84 = _coconut_match_temp_83[:-1]  #559 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_84  #559 (line in Coconut source)
                            if not _coconut_match_kwargs:  #559 (line in Coconut source)
                                _coconut_match_check_14 = True  #559 (line in Coconut source)
                if _coconut_match_check_14:  #559 (line in Coconut source)
                    zone = _coconut_match_set_name_zone  #559 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #559 (line in Coconut source)
                    if len(parts) == 6:  #559 (line in Coconut source)
                        if _coconut_match_iterators_1 and not TYPE_CHECKING:  #559 (line in Coconut source)
                            _coconut_match_iterators_1.clear()  #559 (line in Coconut source)
                        if _coconut_match_check_14 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #559 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, [*parts, zone] if len(parts) == 6)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)

                        return _coconut_tail_call_of(traverse(toInt, parts).__bind__)(  #559 (line in Coconut source)
                            lambda ns: fromGVal(TimeZone, zone).__fmap__(_coconut_partial(ZonedTime,  #560 (line in Coconut source)
                                LocalTime(fromGregorian(*ns[:3]), TimeOfDay(ns[3], ns[4], ns[5])))))  #561 (line in Coconut source)
                    else:  #559 (line in Coconut source)
                        _coconut_match_check_14 = False  #559 (line in Coconut source)

            if not _coconut_match_check_14:  #564 (line in Coconut source)
                if _coconut_match_args_len == 2:  #564 (line in Coconut source)
                    if not _coconut_match_kwargs:  #564 (line in Coconut source)
                        _coconut_match_check_14 = True  #564 (line in Coconut source)
                if _coconut_match_check_14:  #564 (line in Coconut source)
                    if _coconut_match_iterators_1 and not TYPE_CHECKING:  #564 (line in Coconut source)
                        _coconut_match_iterators_1.clear()  #564 (line in Coconut source)

                    return nothing  #564 (line in Coconut source)



            if _coconut_match_check_14 is False:  #551 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _list_to_date', _coconut_match_args, _coconut_match_kwargs)  #551 (line in Coconut source)
            return None  #551 (line in Coconut source)

    _coconut_recursive_func_0 = _list_to_date  #551 (line in Coconut source)



@_coconut_tco  #567 (line in Coconut source)
def gvalListToDate(tz: TimeZone, g: GVal) -> Maybe[ZonedTime]:  #567 (line in Coconut source)
    """
    gvalListToDate :: TimeZone -> GVal m -> Maybe ZonedTime
    -- from [year, month, day], and hours and minutes, seconds, and a time
    --  zone, as far as there are any
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(g.asList.__bind__)(_coconut_partial(_list_to_date, tz))  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gvalListToDate)  #567 (line in Coconut source)


_DATE_FORMATS = (  #576 (line in Coconut source)
    (ZonedTime, "%Y-%m-%dT%H:%M:%S%Q%Z"),  #577 (line in Coconut source)
    (LocalTime, "%Y-%m-%d %H:%M:%S%Q"),  #578 (line in Coconut source)
    (ZonedTime, "%Y-%m-%d %H:%M:%S%Q%z"),  #579 (line in Coconut source)
    (ZonedTime, "%Y-%m-%d %H:%M:%S%Q%Z"),  #580 (line in Coconut source)
    (LocalTime, "%Y-%m-%d"))  #581 (line in Coconut source)


def gvalAutoParseDate(tz: TimeZone, g: GVal) -> Maybe[ZonedTime]:  #585 (line in Coconut source)
    """
    gvalAutoParseDate :: TimeZone -> GVal m -> Maybe ZonedTime
    """  #588 (line in Coconut source)
    _coconut_where_parsed_0 = (  #590 (line in Coconut source)
        _parsed(tp, fmt, g.asText).__fmap__(  #591 (line in Coconut source)
            lambda t: ZonedTime(t, tz) if (isinstance)(t, LocalTime) else t)  #592 (line in Coconut source)
        for tp, fmt in _DATE_FORMATS)  #594 (line in Coconut source)


    return next(filter(isJust, _coconut_where_parsed_0), nothing)  #589 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gvalAutoParseDate)  #585 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def _parsed(tp: T.Any, fmt: str, text: str) -> Maybe[T.Any]:  #598 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(parseTimeM(tp, True, defaultTimeLocale, fmt, text), nothing)  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #598 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def gvalToTZ(g: GVal) -> Maybe[TimeZone]:  #602 (line in Coconut source)
    """
    gvalToTZ :: GVal m -> Maybe TimeZone
    """  #605 (line in Coconut source)
    if isJust(own := fromGVal(TimeZone, g)):  #606 (line in Coconut source)
        return own  #606 (line in Coconut source)
    return _coconut_tail_call_of(_parsed)(TimeZone, "%z", g.asText)  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gvalToTZ)  #602 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def _dated(date: GVal, fmt: GVal, zone: GVal, locale: GVal) -> _Result:  #609 (line in Coconut source)
    _coconut_where_tz_0 = gvalToTZ(zone)  #615 (line in Coconut source)
    _coconut_where_time_1 = gvalToDate(fromMaybe(utc, _coconut_where_tz_0), date).__fmap__(  #616 (line in Coconut source)
        lambda t: maybe(t, lambda z: utcToZonedTime(z, zonedTimeToUTC(t)), _coconut_where_tz_0))  #617 (line in Coconut source)


    if fmt.isNull:  #610 (line in Coconut source)
        return _coconut_tail_call_of(_result)(_coconut_where_time_1)  #610 (line in Coconut source)
    return _coconut_tail_call_of(_get_locale(locale).__fmap__)(lambda own: toGVal(  #611 (line in Coconut source)
            _coconut_where_time_1.__fmap__(_coconut_partial(formatTime, own, fmt.asText))))  #612 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dated)  #609 (line in Coconut source)


gfnDateFormat = _coconut_partial(_with_args,  #621 (line in Coconut source)
    "date",  #622 (line in Coconut source)
    "expected: (date, format, tz=null, locale=null)",  #623 (line in Coconut source)
    [("date", null), ("format", null), ("tz", null), ("locale", null)],  #624 (line in Coconut source)
    _dated)  #625 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def _get_locale(locale: GVal) -> Run[TimeLocale]:  #629 (line in Coconut source)
    """
    A locale that's given, or the one that a function of the context called
    getlocale finds by its name.
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #634 (line in Coconut source)
        getVar("getlocale").__bind__(lambda getter: maybe(  #635 (line in Coconut source)
            _Pure(defaultTimeLocale),  #636 (line in Coconut source)
            lambda get: get([  #637 (line in Coconut source)
                (Just("category"), toGVal("LC_TIME")), (Just("locale"), locale)  #638 (line in Coconut source)
            ]).__fmap__(  #639 (line in Coconut source)
                lambda found: fromMaybe(defaultTimeLocale, fromGVal(TimeLocale, found))),  #640 (line in Coconut source)
            getter.asFunction)),  #642 (line in Coconut source)
        _Pure,  #644 (line in Coconut source)
        fromGVal(TimeLocale, locale))  #645 (line in Coconut source)


# Regular expressions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_locale)  #629 (line in Coconut source)


@_coconut_tco  #652 (line in Coconut source)
def _matching(func: _coconut.typing.Callable[[T.Any, str], T.Any], args: Arguments) -> Run[T.Any]:  #652 (line in Coconut source)
    """What a function makes of a regular expression and a text."""  #653 (line in Coconut source)
    _coconut_case_match_to_1 = extractArgsL(["re", "haystack", "opts"], args)  #654 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #655 (line in Coconut source)
    if TYPE_CHECKING:  #655 (line in Coconut source)
        _coconut_match_set_name_regex = _coconut.unmatched  #655 (line in Coconut source)
        _coconut_match_set_name_haystack = _coconut.unmatched  #655 (line in Coconut source)
        _coconut_match_set_name_opts = _coconut.unmatched  #655 (line in Coconut source)
        regex = _coconut.unmatched  #655 (line in Coconut source)
        haystack = _coconut.unmatched  #655 (line in Coconut source)
        opts = _coconut.unmatched  #655 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #655 (line in Coconut source)
        _coconut_match_temp_85 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
        if _coconut_match_temp_85 is not None:  #655 (line in Coconut source)
            _coconut_match_temp_86 = _coconut_match_temp_85[0]  #655 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list) or _coconut.isinstance(_coconut_match_temp_86, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_86, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_86) == 3):  #655 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_temp_86[0]  #655 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_temp_86[1]  #655 (line in Coconut source)
                _coconut_match_set_name_opts = _coconut_match_temp_86[2]  #655 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_87, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_88, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #655 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_87, Just, 'Just', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
                    _coconut_match_temp_90 = _coconut_match_fields(_coconut_match_temp_88, Just, 'Just', 1)  # type: _coconut_matched_fields  #655 (line in Coconut source)
                    if (_coconut_match_temp_89 is not None) and (_coconut_match_temp_90 is not None):  #655 (line in Coconut source)
                        _coconut_match_set_name_regex = _coconut_match_temp_89[0]  #655 (line in Coconut source)
                        _coconut_match_set_name_haystack = _coconut_match_temp_90[0]  #655 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #655 (line in Coconut source)
    if _coconut_case_match_check_1:  #655 (line in Coconut source)
        regex = _coconut_match_set_name_regex  #655 (line in Coconut source)
        haystack = _coconut_match_set_name_haystack  #655 (line in Coconut source)
        opts = _coconut_match_set_name_opts  #655 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_86, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_86, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_86, _coconut.str_like_types)):  #655 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Right([Just(regex), Just(haystack), opts])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #655 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #655 (line in Coconut source)
        return _coconut_tail_call_of(_options(fromMaybe(null, opts)).__bind__)(lambda comp: maybe(  #656 (line in Coconut source)
            _wrong("re.match", "invalid regex: " + regex.asText),  #657 (line in Coconut source)
            lambda compiled: _Pure(func(compiled, haystack.asText)),  #658 (line in Coconut source)
            _compiled(comp, regex.asText)))  #659 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #661 (line in Coconut source)
        return _coconut_tail_call_of(_wrong)("re.match", "expected: regex, haystack, [opts]")  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_matching)  #652 (line in Coconut source)


def _compiled(comp: _RE.CompOption, regex: str) -> Maybe[_RE.Regex]:  #665 (line in Coconut source)
    try:  #666 (line in Coconut source)
        return Just(_RE.makeRegexOpts(comp, _RE.defaultExecOpt, regex))  #667 (line in Coconut source)
    except Exception:  #668 (line in Coconut source)
        return nothing  #669 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compiled)  #665 (line in Coconut source)


@_coconut_tco  #672 (line in Coconut source)
def _options(opts: GVal) -> Run[_RE.CompOption]:  #672 (line in Coconut source)
    return _coconut_tail_call_of(foldM)(_option, _RE.blankCompOpt, [*opts.asText,])  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_options)  #672 (line in Coconut source)


if TYPE_CHECKING:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    def _option(comp: _RE.CompOption, letter: str) -> Run[_RE.CompOption]:  #676 (line in Coconut source)

        if letter == "i":  #678 (line in Coconut source)
            return _Pure(comp._replace(caseSensitive=False))  #678 (line in Coconut source)
        if letter == "m":  #679 (line in Coconut source)
            return _Pure(comp._replace(multiline=True))  #679 (line in Coconut source)
        return warn(  #680 (line in Coconut source)
            ArgumentsError(nothing, "unexpected regex modifier: " + show(letter))  #681 (line in Coconut source)
            ).__bind__(lambda _: _Pure(comp))  #682 (line in Coconut source)


else:  #676 (line in Coconut source)
    @_coconut_tco  #676 (line in Coconut source)
    @_coconut_match_params('0 comp, letter', {"comp": '_RE.CompOption', "letter": 'str', "return": 'Run[_RE.CompOption]'})  #676 (line in Coconut source)
    def _option(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #676 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #676 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #676 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #676 (line in Coconut source)
        if not _coconut_match_check_15:  #678 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("comp" not in _coconut_match_kwargs):  #678 (line in Coconut source)
                if _coconut_match_args[1] == "i":  #678 (line in Coconut source)
                    _coconut_match_set_name_comp = _coconut_match_args[0]  #678 (line in Coconut source)
                    if not _coconut_match_kwargs:  #678 (line in Coconut source)
                        _coconut_match_check_15 = True  #678 (line in Coconut source)
            if _coconut_match_check_15:  #678 (line in Coconut source)
                comp = _coconut_match_set_name_comp  #678 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(comp._replace(caseSensitive=False))  #678 (line in Coconut source)

        if not _coconut_match_check_15:  #679 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("comp" not in _coconut_match_kwargs):  #679 (line in Coconut source)
                if _coconut_match_args[1] == "m":  #679 (line in Coconut source)
                    _coconut_match_set_name_comp = _coconut_match_args[0]  #679 (line in Coconut source)
                    if not _coconut_match_kwargs:  #679 (line in Coconut source)
                        _coconut_match_check_15 = True  #679 (line in Coconut source)
            if _coconut_match_check_15:  #679 (line in Coconut source)
                comp = _coconut_match_set_name_comp  #679 (line in Coconut source)

                return _coconut_tail_call_of(_Pure)(comp._replace(multiline=True))  #679 (line in Coconut source)

        if not _coconut_match_check_15:  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("comp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("letter" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_91 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("comp")  #680 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("letter")  #680 (line in Coconut source)
                _coconut_match_set_name_comp = _coconut_match_temp_91  #680 (line in Coconut source)
                _coconut_match_set_name_letter = _coconut_match_temp_92  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_15 = True  #680 (line in Coconut source)
            if _coconut_match_check_15:  #680 (line in Coconut source)
                comp = _coconut_match_set_name_comp  #680 (line in Coconut source)
                letter = _coconut_match_set_name_letter  #680 (line in Coconut source)

                return _coconut_tail_call_of(warn(  #680 (line in Coconut source)
                    ArgumentsError(nothing, "unexpected regex modifier: " + show(letter))  #681 (line in Coconut source)
                    ).__bind__)(lambda _: _Pure(comp))  #682 (line in Coconut source)



        if _coconut_match_check_15 is False:  #676 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _option', _coconut_match_args, _coconut_match_kwargs)  #676 (line in Coconut source)




@_coconut_tco  #685 (line in Coconut source)
def matchTextToGVal(found: T.Any) -> GVal:  #685 (line in Coconut source)
    """
    matchTextToGVal :: MatchText String -> GVal m
    -- the groups of a match, whose text is the whole of it
    """  #689 (line in Coconut source)
    _coconut_where_texts_0 = [text for text, _ in toList(found)]  #691 (line in Coconut source)


    return _coconut_tail_call_of(toGVal(_coconut_where_texts_0)._replace)(asText=_coconut_where_texts_0[0], asHtml=html(_coconut_where_texts_0[0]))  #690 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(matchTextToGVal)  #685 (line in Coconut source)


gfnReMatchOne = lambda args: _matching(_RE.matchOnceText, args).__fmap__(  #694 (line in Coconut source)
    lambda found: toGVal(found.__fmap__(_coconut_base_compose(_coconut.operator.itemgetter((1)), (matchTextToGVal, 0, False)))))  #695 (line in Coconut source)
gfnReMatch = lambda args: _matching(_RE.matchAllText, args).__fmap__(  #697 (line in Coconut source)
    lambda found: toGVal([*map(matchTextToGVal, found),]))  #698 (line in Coconut source)
gfnReTest = lambda args: _matching(_RE.matchTest, args).__fmap__(toGVal)  #700 (line in Coconut source)

gfoRegex: GVal = dict([  #702 (line in Coconut source)
    ((_coconut_op_U7e_U3e)("match", fromFunction(gfnReMatchOne))),  #703 (line in Coconut source)
    ((_coconut_op_U7e_U3e)("matches", fromFunction(gfnReMatch))),  #704 (line in Coconut source)
    ((_coconut_op_U7e_U3e)("test", fromFunction(gfnReTest)))])  #705 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #702 (line in Coconut source)


# All of them:


#: the variables that every template starts with (besides eval)
builtins_: frozendict[str, GVal] = frozendict({  #713 (line in Coconut source)
    "regex": gfoRegex,  #714 (line in Coconut source)
    **{name: fromFunction(func) for name, func in {  #715 (line in Coconut source)
        "raw": gfnRawHtml,  #716 (line in Coconut source)
        "abs": _coconut_partial(unaryNumericFunc, 0, abs),  #717 (line in Coconut source)
        "any": gfnAny,  #718 (line in Coconut source)
        "all": gfnAll,  #719 (line in Coconut source)
        "apply": gfnApply,  #720 (line in Coconut source)
        "capitalize": _coconut_partial(variadicStringFunc, _coconut_base_compose(_coconut_builtin_partial(map, capitalize), ("".join, 0, False))),  #721 (line in Coconut source)
        "ceil": _coconut_partial(unaryNumericFunc, 0, _math.ceil),  #722 (line in Coconut source)
        "center": gfnCenter,  #723 (line in Coconut source)
        "compose": gfnCompose,  #724 (line in Coconut source)
        "concat": gfnConcat,  #725 (line in Coconut source)
        "contains": gfnContains,  #726 (line in Coconut source)
        "d": gfnDefault,  #727 (line in Coconut source)
        "date": gfnDateFormat,  #728 (line in Coconut source)
        "dateformat": gfnDateFormat,  #729 (line in Coconut source)
        "default": gfnDefault,  #730 (line in Coconut source)
        "dictsort": gfnDictsort,  #731 (line in Coconut source)
        "difference": _coconut_partial(variadicNumericFunc, 0, difference),  #732 (line in Coconut source)
        "divisibleby": gfnDivisibleBy,  #733 (line in Coconut source)
        "e": gfnEscape,  #734 (line in Coconut source)
        "eq": gfnEquals,  #735 (line in Coconut source)
        "equals": gfnEquals,  #736 (line in Coconut source)
        "equalto": gfnEquals,  #737 (line in Coconut source)
        "escape": gfnEscape,  #738 (line in Coconut source)
        "escaped": gfnEscaped,  #739 (line in Coconut source)
        "even": gfnEven,  #740 (line in Coconut source)
        "filesizeformat": gfnFileSizeFormat,  #741 (line in Coconut source)
        "filter": gfnFilter,  #742 (line in Coconut source)
        "floor": _coconut_partial(unaryNumericFunc, 0, _math.floor),  #743 (line in Coconut source)
        "format": gfnPrintf,  #744 (line in Coconut source)
        "ge": gfnGreaterEquals,  #745 (line in Coconut source)
        "gt": gfnGreater,  #746 (line in Coconut source)
        "greater": gfnGreater,  #747 (line in Coconut source)
        "greaterthan": gfnGreater,  #748 (line in Coconut source)
        "greaterEquals": gfnGreaterEquals,  #749 (line in Coconut source)
        "in": gfnIn,  #750 (line in Coconut source)
        "int": _coconut_lambda_partial(unaryFunc, lambda x: toGVal(x.asNumber.__fmap__(int))),  #751 (line in Coconut source)
        "int_ratio": _coconut_partial(_divided, "int_ratio", (_coconut.operator.floordiv)),  #752 (line in Coconut source)
        "iterable": _coconut_lambda_partial(unaryFunc, lambda x: toGVal(isList(x) or isDict(x))),  #753 (line in Coconut source)
        "json": gfnJSON,  #754 (line in Coconut source)
        "length": gfnLength,  #755 (line in Coconut source)
        "le": gfnLessEquals,  #756 (line in Coconut source)
        "less": gfnLess,  #757 (line in Coconut source)
        "lessthan": gfnLess,  #758 (line in Coconut source)
        "lessEquals": gfnLessEquals,  #759 (line in Coconut source)
        "lower": _coconut_lambda_partial(variadicStringFunc, _coconut_base_compose(_coconut_lambda_partial(map, ((lambda _coconut_obj: _coconut_obj.lower()) if TYPE_CHECKING else _coconut.operator.methodcaller("lower"))), ("".join, 0, False))),  #760 (line in Coconut source)
        "lt": gfnLess,  #761 (line in Coconut source)
        "map": gfnMap,  #762 (line in Coconut source)
        "modulo": _coconut_partial(_divided, "modulo", (_coconut.operator.mod)),  #763 (line in Coconut source)
        "ne": gfnNEquals,  #764 (line in Coconut source)
        "nequals": gfnNEquals,  #765 (line in Coconut source)
        "num": _coconut_lambda_partial(unaryFunc, lambda x: toGVal(x.asNumber)),  #766 (line in Coconut source)
        "odd": gfnOdd,  #767 (line in Coconut source)
        "partial": gfnPartial,  #768 (line in Coconut source)
        "printf": gfnPrintf,  #769 (line in Coconut source)
        "product": _coconut_lambda_partial(variadicNumericFunc, 1, lambda xs: reduce((_coconut.operator.mul), xs, Scientific(1))),  #770 (line in Coconut source)
        "ratio": _coconut_partial(_divided, "ratio", (_coconut.operator.truediv)),  #771 (line in Coconut source)
        "replace": gfnReplace,  #772 (line in Coconut source)
        "reverse": gfnReverse,  #773 (line in Coconut source)
        "round": _coconut_partial(unaryNumericFunc, 0, round),  #774 (line in Coconut source)
        "show": _coconut_partial(unaryFunc, _coconut_base_compose(show, (toGVal, 0, False))),  #775 (line in Coconut source)
        "slice": gfnSlice,  #776 (line in Coconut source)
        "sort": gfnSort,  #777 (line in Coconut source)
        "split": gfnSplit,  #778 (line in Coconut source)
        "str": _coconut_lambda_partial(unaryFunc, lambda x: toGVal(x.asText)),  #779 (line in Coconut source)
        "sum": _coconut_lambda_partial(variadicNumericFunc, 0, lambda xs: sum(xs, Scientific(0))),  #780 (line in Coconut source)
        "throw": gfnThrow,  #781 (line in Coconut source)
        "truncate": _coconut_partial(unaryNumericFunc, 0, int),  #782 (line in Coconut source)
        "upper": _coconut_lambda_partial(variadicStringFunc, _coconut_base_compose(_coconut_lambda_partial(map, ((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper"))), ("".join, 0, False))),  #783 (line in Coconut source)
        "urlencode": gfnUrlEncode,  #784 (line in Coconut source)
        "zip": gfnZip,  #785 (line in Coconut source)
        "zipwith": gfnZipWith  #786 (line in Coconut source)
    }.items()},  #787 (line in Coconut source)
    # the tests that x is … can use. (Haskell has only is_lt.)
    **{"is_" + name: fromFunction(func) for name, func in {  #789 (line in Coconut source)
        "divisibleby": gfnDivisibleBy,  #790 (line in Coconut source)
        "eq": gfnEquals,  #791 (line in Coconut source)
        "equalto": gfnEquals,  #792 (line in Coconut source)
        "escaped": gfnEscaped,  #793 (line in Coconut source)
        "even": gfnEven,  #794 (line in Coconut source)
        "ge": gfnGreaterEquals,  #795 (line in Coconut source)
        "greaterthan": gfnGreater,  #796 (line in Coconut source)
        "gt": gfnGreater,  #797 (line in Coconut source)
        "in": gfnIn,  #798 (line in Coconut source)
        "iterable": _coconut_lambda_partial(unaryFunc, lambda x: toGVal(isList(x) or isDict(x))),  #799 (line in Coconut source)
        "le": gfnLessEquals,  #800 (line in Coconut source)
        "lessthan": gfnLess,  #801 (line in Coconut source)
        "lt": gfnLess,  #802 (line in Coconut source)
        "ne": gfnNEquals,  #803 (line in Coconut source)
        "odd": gfnOdd  #804 (line in Coconut source)
    }.items()}})  #805 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #713 (line in Coconut source)


__all__ = [  #809 (line in Coconut source)
    "builtins_",  #810 (line in Coconut source)
    "capitalize",  #811 (line in Coconut source)
    "center",  #812 (line in Coconut source)
    "difference",  #813 (line in Coconut source)
    "formatFileSize",  #814 (line in Coconut source)
    "gfnAll",  #815 (line in Coconut source)
    "gfnAny",  #816 (line in Coconut source)
    "gfnApply",  #817 (line in Coconut source)
    "gfnCenter",  #818 (line in Coconut source)
    "gfnCompose",  #819 (line in Coconut source)
    "gfnConcat",  #820 (line in Coconut source)
    "gfnContains",  #821 (line in Coconut source)
    "gfnDateFormat",  #822 (line in Coconut source)
    "gfnDefault",  #823 (line in Coconut source)
    "gfnDictsort",  #824 (line in Coconut source)
    "gfnDivisibleBy",  #825 (line in Coconut source)
    "gfnEquals",  #826 (line in Coconut source)
    "gfnEscape",  #827 (line in Coconut source)
    "gfnEscaped",  #828 (line in Coconut source)
    "gfnEven",  #829 (line in Coconut source)
    "gfnFileSizeFormat",  #830 (line in Coconut source)
    "gfnFilter",  #831 (line in Coconut source)
    "gfnGreater",  #832 (line in Coconut source)
    "gfnGreaterEquals",  #833 (line in Coconut source)
    "gfnIn",  #834 (line in Coconut source)
    "gfnJSON",  #835 (line in Coconut source)
    "gfnLength",  #836 (line in Coconut source)
    "gfnLess",  #837 (line in Coconut source)
    "gfnLessEquals",  #838 (line in Coconut source)
    "gfnMap",  #839 (line in Coconut source)
    "gfnNEquals",  #840 (line in Coconut source)
    "gfnOdd",  #841 (line in Coconut source)
    "gfnPartial",  #842 (line in Coconut source)
    "gfnPrintf",  #843 (line in Coconut source)
    "gfnRawHtml",  #844 (line in Coconut source)
    "gfnReMatch",  #845 (line in Coconut source)
    "gfnReMatchOne",  #846 (line in Coconut source)
    "gfnReplace",  #847 (line in Coconut source)
    "gfnReTest",  #848 (line in Coconut source)
    "gfnReverse",  #849 (line in Coconut source)
    "gfnSlice",  #850 (line in Coconut source)
    "gfnSort",  #851 (line in Coconut source)
    "gfnSplit",  #852 (line in Coconut source)
    "gfnThrow",  #853 (line in Coconut source)
    "gfnUrlEncode",  #854 (line in Coconut source)
    "gfnZip",  #855 (line in Coconut source)
    "gfnZipWith",  #856 (line in Coconut source)
    "gfoRegex",  #857 (line in Coconut source)
    "gvalAutoParseDate",  #858 (line in Coconut source)
    "gvalDictToDate",  #859 (line in Coconut source)
    "gvalListToDate",  #860 (line in Coconut source)
    "gvalToDate",  #861 (line in Coconut source)
    "gvalToTZ",  #862 (line in Coconut source)
    "int_or",  #863 (line in Coconut source)
    "looseEquals",  #864 (line in Coconut source)
    "matchTextToGVal"]  #865 (line in Coconut source)
