#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8ace8cce

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Dhall/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.Core (the dhall package): Dhall's expressions (see Dhall.Syntax), with
their normal forms and text.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Either  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.Dhall.Syntax import Path  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Const  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Var  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import App  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Let  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Annot  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Op  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import BoolLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import BoolIf  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import BytesLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import DateLiteral  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TimeLiteral  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZoneLiteral  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Some  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Record  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Union  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Merge  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ToMap  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ShowConstructor  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Field  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Project  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ProjectByType  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Assert  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import With  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Embed  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Note  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import OPERATORS  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Bool  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Bytes  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Natural  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalFold  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalBuild  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalIsZero  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalEven  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalOdd  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalToInteger  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalSubtract  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Integer  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerClamp  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerNegate  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerToDouble  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Double  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Text  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TextReplace  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TextShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Date  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import DateShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Time  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TimeShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZone  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import TimeZoneShow  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import List  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListBuild  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListFold  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListLength  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListHead  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListLast  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListIndexed  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ListReverse  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Optional  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import None_  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import BUILTINS  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import KEYWORDS  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import reservedIdentifiers  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import ImportType  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Local  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Remote  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Env  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Missing  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import Import  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import chain  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import canonicalized  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import subExpressions  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import traverseSubExpressions  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import denote  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import shallowDenote  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import shift  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Syntax import freeIn  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Dhall.Eval import textShow  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import showDouble  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import showInteger  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import showDate  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import showTime  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import showTimeZone  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import judgmentallyEqual  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import normalize  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Eval import isNormalized  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Dhall.Pretty import pretty  # NOQA (re-exported)  #115 (line in Coconut source)
from prelude.Dhall.Pretty import prettyExpr  # NOQA (re-exported)  #115 (line in Coconut source)
from prelude.Dhall.Pretty import prettyLabel  # NOQA (re-exported)  #115 (line in Coconut source)
from prelude.Dhall.Pretty import escapeText  # NOQA (re-exported)  #115 (line in Coconut source)
from prelude.Dhall.Pretty import prettyImport  # NOQA (re-exported)  #115 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #124 (line in Coconut source)

def throws(result: Either[T.Any, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #124 (line in Coconut source)
    """
    throws :: (Exception e, MonadIO io) => Either e a -> io a
    -- what's in a Right, or raises what's in a Left
    """  #128 (line in Coconut source)
    _coconut_case_match_to_0 = result  #129 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #130 (line in Coconut source)
    if TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #130 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
        x = _coconut_sentinel  #130 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #130 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #130 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #130 (line in Coconut source)
            _coconut_case_match_check_0 = True  #130 (line in Coconut source)
    if _coconut_case_match_check_0:  #130 (line in Coconut source)
        x = _coconut_match_set_name_x  #130 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #130 (line in Coconut source)
        return x  #131 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #132 (line in Coconut source)
        if TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #132 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #132 (line in Coconut source)
            err = _coconut_sentinel  #132 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #132 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #132 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #132 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #132 (line in Coconut source)
                _coconut_case_match_check_0 = True  #132 (line in Coconut source)
        if _coconut_case_match_check_0:  #132 (line in Coconut source)
            err = _coconut_match_set_name_err  #132 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #132 (line in Coconut source)
            raise err  #133 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #129 (line in Coconut source)
        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #129 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #129 (line in Coconut source)
                _coconut.match_already_handled()  #129 (line in Coconut source)
            else:  #129 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #129 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #129 (line in Coconut source)
            try: assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #129 (line in Coconut source)
            finally: pass  #129 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(throws)  #124 (line in Coconut source)


__all__ = [  #136 (line in Coconut source)
    "throws",  #137 (line in Coconut source)
    "Path",  #138 (line in Coconut source)
    "Expr",  #139 (line in Coconut source)
    "Const",  #140 (line in Coconut source)
    "Var",  #141 (line in Coconut source)
    "Lam",  #142 (line in Coconut source)
    "Pi",  #143 (line in Coconut source)
    "App",  #144 (line in Coconut source)
    "Let",  #145 (line in Coconut source)
    "Annot",  #146 (line in Coconut source)
    "Builtin",  #147 (line in Coconut source)
    "Op",  #148 (line in Coconut source)
    "BoolLit",  #149 (line in Coconut source)
    "BoolIf",  #150 (line in Coconut source)
    "NaturalLit",  #151 (line in Coconut source)
    "IntegerLit",  #152 (line in Coconut source)
    "DoubleLit",  #153 (line in Coconut source)
    "TextLit",  #154 (line in Coconut source)
    "BytesLit",  #155 (line in Coconut source)
    "DateLiteral",  #156 (line in Coconut source)
    "TimeLiteral",  #157 (line in Coconut source)
    "TimeZoneLiteral",  #158 (line in Coconut source)
    "ListLit",  #159 (line in Coconut source)
    "Some",  #160 (line in Coconut source)
    "Record",  #161 (line in Coconut source)
    "RecordLit",  #162 (line in Coconut source)
    "Union",  #163 (line in Coconut source)
    "Merge",  #164 (line in Coconut source)
    "ToMap",  #165 (line in Coconut source)
    "ShowConstructor",  #166 (line in Coconut source)
    "Field",  #167 (line in Coconut source)
    "Project",  #168 (line in Coconut source)
    "ProjectByType",  #169 (line in Coconut source)
    "Assert",  #170 (line in Coconut source)
    "With",  #171 (line in Coconut source)
    "Embed",  #172 (line in Coconut source)
    "Note",  #173 (line in Coconut source)
    "OPERATORS",  #174 (line in Coconut source)
    "Bool",  #175 (line in Coconut source)
    "Bytes",  #176 (line in Coconut source)
    "Natural",  #177 (line in Coconut source)
    "NaturalFold",  #178 (line in Coconut source)
    "NaturalBuild",  #179 (line in Coconut source)
    "NaturalIsZero",  #180 (line in Coconut source)
    "NaturalEven",  #181 (line in Coconut source)
    "NaturalOdd",  #182 (line in Coconut source)
    "NaturalToInteger",  #183 (line in Coconut source)
    "NaturalShow",  #184 (line in Coconut source)
    "NaturalSubtract",  #185 (line in Coconut source)
    "Integer",  #186 (line in Coconut source)
    "IntegerClamp",  #187 (line in Coconut source)
    "IntegerNegate",  #188 (line in Coconut source)
    "IntegerShow",  #189 (line in Coconut source)
    "IntegerToDouble",  #190 (line in Coconut source)
    "Double",  #191 (line in Coconut source)
    "DoubleShow",  #192 (line in Coconut source)
    "Text",  #193 (line in Coconut source)
    "TextReplace",  #194 (line in Coconut source)
    "TextShow",  #195 (line in Coconut source)
    "Date",  #196 (line in Coconut source)
    "DateShow",  #197 (line in Coconut source)
    "Time",  #198 (line in Coconut source)
    "TimeShow",  #199 (line in Coconut source)
    "TimeZone",  #200 (line in Coconut source)
    "TimeZoneShow",  #201 (line in Coconut source)
    "List",  #202 (line in Coconut source)
    "ListBuild",  #203 (line in Coconut source)
    "ListFold",  #204 (line in Coconut source)
    "ListLength",  #205 (line in Coconut source)
    "ListHead",  #206 (line in Coconut source)
    "ListLast",  #207 (line in Coconut source)
    "ListIndexed",  #208 (line in Coconut source)
    "ListReverse",  #209 (line in Coconut source)
    "Optional",  #210 (line in Coconut source)
    "None_",  #211 (line in Coconut source)
    "BUILTINS",  #212 (line in Coconut source)
    "KEYWORDS",  #213 (line in Coconut source)
    "reservedIdentifiers",  #214 (line in Coconut source)
    "ImportType",  #215 (line in Coconut source)
    "Local",  #216 (line in Coconut source)
    "Remote",  #217 (line in Coconut source)
    "Env",  #218 (line in Coconut source)
    "Missing",  #219 (line in Coconut source)
    "Import",  #220 (line in Coconut source)
    "chain",  #221 (line in Coconut source)
    "canonicalized",  #222 (line in Coconut source)
    "subExpressions",  #223 (line in Coconut source)
    "overSubExpressions",  #224 (line in Coconut source)
    "traverseSubExpressions",  #225 (line in Coconut source)
    "denote",  #226 (line in Coconut source)
    "shallowDenote",  #227 (line in Coconut source)
    "shift",  #228 (line in Coconut source)
    "freeIn",  #229 (line in Coconut source)
    "textShow",  #230 (line in Coconut source)
    "showDouble",  #231 (line in Coconut source)
    "showInteger",  #232 (line in Coconut source)
    "showDate",  #233 (line in Coconut source)
    "showTime",  #234 (line in Coconut source)
    "showTimeZone",  #235 (line in Coconut source)
    "judgmentallyEqual",  #236 (line in Coconut source)
    "normalize",  #237 (line in Coconut source)
    "alphaNormalize",  #238 (line in Coconut source)
    "isNormalized",  #239 (line in Coconut source)
    "pretty",  #240 (line in Coconut source)
    "prettyExpr",  #241 (line in Coconut source)
    "prettyLabel",  #242 (line in Coconut source)
    "escapeText",  #243 (line in Coconut source)
    "prettyImport"]  #244 (line in Coconut source)
