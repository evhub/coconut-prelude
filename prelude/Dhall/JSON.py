#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2171d6d9

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Dhall/JSON.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Dhall.JSON (the dhall-json package): JSON from Dhall expressions.

    codeToValue('{ name = "x", tags = toMap { a = 1 } }')       # an IO of { "name": "x", "tags": { "a": 1 } }

Records are objects, lists are arrays, an Optional is its value or null, and a
union's value is what's in it, or its name if there's nothing in it. A list of
records of a mapKey and a mapValue (which toMap gives) is an object, and so
that a union's name isn't lost, a record can say how to keep it:

    { field = "type", nesting = < Inline | Nested : Text >.Inline, contents = shape }     # { "type": "Circle", … }

An expression can also be any JSON, as a function of what makes it, as the
Prelude's JSON package has it.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import math as _math  #17 (line in Coconut source)
import os as _os  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.classes import asTypeOf  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.io import IO  #23 (line in Coconut source)
from prelude.base.io import unIO  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Left  #24 (line in Coconut source)
from prelude.base.types import Right  #24 (line in Coconut source)
from prelude.Data.Aeson import Array  #25 (line in Coconut source)
from prelude.Data.Aeson import Bool  #25 (line in Coconut source)
from prelude.Data.Aeson import Null  #25 (line in Coconut source)
from prelude.Data.Aeson import Number  #25 (line in Coconut source)
from prelude.Data.Aeson import Object  #25 (line in Coconut source)
from prelude.Data.Aeson import String  #25 (line in Coconut source)
from prelude.Data.Aeson import Value  #25 (line in Coconut source)
from prelude.Dhall.Core import throws  #26 (line in Coconut source)
from prelude.Dhall.Eval import alphaNormalize  #27 (line in Coconut source)
from prelude.Dhall.Eval import normalize  #27 (line in Coconut source)
from prelude.Dhall.Import import loadRelativeTo  #28 (line in Coconut source)
from prelude.Dhall.Parser import exprFromText  #29 (line in Coconut source)
from prelude.Dhall.Pretty import pretty  #30 (line in Coconut source)
from prelude.Dhall.Pretty import temporalToText  #30 (line in Coconut source)
from prelude.Dhall.Syntax import App  #31 (line in Coconut source)
from prelude.Dhall.Syntax import BoolLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Builtin  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Const  #31 (line in Coconut source)
from prelude.Dhall.Syntax import DoubleLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Expr  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Field  #31 (line in Coconut source)
from prelude.Dhall.Syntax import IntegerLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Lam  #31 (line in Coconut source)
from prelude.Dhall.Syntax import ListLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import NaturalLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import overSubExpressions  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Pi  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Record  #31 (line in Coconut source)
from prelude.Dhall.Syntax import RecordLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Some  #31 (line in Coconut source)
from prelude.Dhall.Syntax import TextLit  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Union  #31 (line in Coconut source)
from prelude.Dhall.Syntax import Var  #31 (line in Coconut source)
import prelude.Dhall.Syntax as D  #35 (line in Coconut source)
from prelude.Dhall.TypeCheck import typeOf  #36 (line in Coconut source)


class CompileError(Exception):  #39 (line in Coconut source)
    """
    data CompileError = Unsupported (Expr Void Void) | SpecialDouble Double | BareNone | InvalidInlineContents …
    -- an expression that isn't JSON
    """  #43 (line in Coconut source)

    def __init__(self, expression: Expr, message: str):  #45 (line in Coconut source)
        super().__init__(expression, message)  #46 (line in Coconut source)
        self.expression = expression  # NOQA (exceptions have to be mutable)  #47 (line in Coconut source)
        self.message = message  # NOQA (exceptions have to be mutable)  #48 (line in Coconut source)


    def __str__(self) -> str:  #50 (line in Coconut source)
        return f"Error: {self.message}\n\nThe following Dhall expression could not be translated to JSON:\n\n↳ {pretty(self.expression)}"  #51 (line in Coconut source)


# JSON as a function:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #51 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #51 (line in Coconut source)

@_coconut_tco  #57 (line in Coconut source)
def jsonFields(numbers: T.Mapping[str, Expr]) -> Record:  #57 (line in Coconut source)
    """
    The type of what makes each kind of JSON, whose type is the variable JSON
    (numbers are the kinds of them, which old versions of the Prelude's have
    only one of, called number).
    """  #62 (line in Coconut source)
    _coconut_where_json_0 = Var("JSON")  #71 (line in Coconut source)
    _coconut_where_made_from_0 = lambda tp: Pi("_", tp, _coconut_where_json_0)  #72 (line in Coconut source)


#: The types that arbitrary JSON has had, each a function of the type JSON and of what makes it.
    return _coconut_tail_call_of(Record)(dict(sorted({  #63 (line in Coconut source)
        "array": _coconut_where_made_from_0(App(D.List, _coconut_where_json_0)),  #64 (line in Coconut source)
        "bool": _coconut_where_made_from_0(D.Bool),  #65 (line in Coconut source)
        "null": _coconut_where_json_0,  #66 (line in Coconut source)
        "object": _coconut_where_made_from_0(App(D.List, Record({"mapKey": D.Text, "mapValue": _coconut_where_json_0}))),  #67 (line in Coconut source)
        "string": _coconut_where_made_from_0(D.Text),  #68 (line in Coconut source)
        **{name: _coconut_where_made_from_0(tp) for name, tp in numbers.items()}  #69 (line in Coconut source)
        }.items())))  #70 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonFields)  #57 (line in Coconut source)


JSON_FIELDS: _coconut.typing.Sequence[Record] = [jsonFields({"double": D.Double, "integer": D.Integer}), jsonFields({"number": D.Double})]  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)


def _json_types() -> _coconut.typing.Sequence[Expr]:  #79 (line in Coconut source)
    return [T.cast(Lam, alphaNormalize(Lam("JSON", Const("Type"), fields))).body for fields in JSON_FIELDS]  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_json_types)  #79 (line in Coconut source)


if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _arbitrary(e: Expr) -> _coconut.typing.Optional[Value]:  #83 (line in Coconut source)
        """JSON from a function of what makes it, or None if it's something else."""  #83 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Var, 'Var', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
        if _coconut.isinstance(e, Field) and _coconut.bool():  #86 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(Field)(e)[0]  #86 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Var)  #86 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(Var)(_coconut_case_item_0)[1]  #86 (line in Coconut source)
            assert _coconut_case_item_1 == 0  #86 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Field)(e)[1]  #86 (line in Coconut source)
            assert _coconut_case_item_2 == "null"  #86 (line in Coconut source)
            return Null()  #86 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #87 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(App)(e)[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Field)  #87 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Field)(_coconut_case_item_3)[0]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Var)  #87 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Var)(_coconut_case_item_4)[1]  #87 (line in Coconut source)
            assert _coconut_case_item_5 == 0  #87 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(Field)(_coconut_case_item_3)[1]  #87 (line in Coconut source)
            assert _coconut_case_item_6 == "bool"  #87 (line in Coconut source)
            _coconut_case_item_7 = _coconut.fields_of(App)(e)[1]  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, BoolLit)  #87 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(BoolLit)(_coconut_case_item_7)[0]  #87 (line in Coconut source)
            return Bool(_coconut_case_x_0)  #87 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_item_8 = _coconut.fields_of(App)(e)[0]  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, Field)  #88 (line in Coconut source)
            _coconut_case_item_9 = _coconut.fields_of(Field)(_coconut_case_item_8)[0]  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, Var)  #88 (line in Coconut source)
            _coconut_case_item_10 = _coconut.fields_of(Var)(_coconut_case_item_9)[1]  #88 (line in Coconut source)
            assert _coconut_case_item_10 == 0  #88 (line in Coconut source)
            _coconut_case_item_11 = _coconut.fields_of(Field)(_coconut_case_item_8)[1]  #88 (line in Coconut source)
            assert _coconut_case_item_11 == "string"  #88 (line in Coconut source)
            _coconut_case_item_12 = _coconut.fields_of(App)(e)[1]  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, TextLit)  #88 (line in Coconut source)
            _coconut_case_item_13 = _coconut.fields_of(TextLit)(_coconut_case_item_12)[0]  #88 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_13, (_coconut.str, _coconut.bytes))  #88 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 0  #88 (line in Coconut source)
            _coconut_case_x_1 = _coconut.fields_of(TextLit)(_coconut_case_item_12)[1]  #88 (line in Coconut source)
            return String(_coconut_case_x_1)  #88 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #89 (line in Coconut source)
            _coconut_case_item_14 = _coconut.fields_of(App)(e)[0]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, Field)  #89 (line in Coconut source)
            _coconut_case_item_15 = _coconut.fields_of(Field)(_coconut_case_item_14)[0]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, Var)  #89 (line in Coconut source)
            _coconut_case_item_16 = _coconut.fields_of(Var)(_coconut_case_item_15)[1]  #89 (line in Coconut source)
            assert _coconut_case_item_16 == 0  #89 (line in Coconut source)
            _coconut_case_item_17 = _coconut.fields_of(Field)(_coconut_case_item_14)[1]  #89 (line in Coconut source)
            assert _coconut_case_item_17 == "integer"  #89 (line in Coconut source)
            _coconut_case_item_18 = _coconut.fields_of(App)(e)[1]  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_18, IntegerLit)  #89 (line in Coconut source)
            _coconut_case_x_2 = _coconut.fields_of(IntegerLit)(_coconut_case_item_18)[0]  #89 (line in Coconut source)
            return Number(_coconut_case_x_2)  #89 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #90 (line in Coconut source)
            _coconut_case_item_19 = _coconut.fields_of(App)(e)[0]  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, Field)  #90 (line in Coconut source)
            _coconut_case_item_20 = _coconut.fields_of(Field)(_coconut_case_item_19)[0]  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_20, Var)  #90 (line in Coconut source)
            _coconut_case_item_21 = _coconut.fields_of(Var)(_coconut_case_item_20)[1]  #90 (line in Coconut source)
            assert _coconut_case_item_21 == 0  #90 (line in Coconut source)
            _coconut_case_item_22 = _coconut.fields_of(Field)(_coconut_case_item_19)[1]  #90 (line in Coconut source)
            assert (_coconut_case_item_22 == "number" or _coconut_case_item_22 == "double")  #90 (line in Coconut source)
            _coconut_case_item_23 = _coconut.fields_of(App)(e)[1]  #90 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_23, DoubleLit)  #90 (line in Coconut source)
            _coconut_case_x_3 = _coconut.fields_of(DoubleLit)(_coconut_case_item_23)[0]  #90 (line in Coconut source)
            return Number(_coconut_case_x_3)  #90 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #91 (line in Coconut source)
            _coconut_case_item_24 = _coconut.fields_of(App)(e)[0]  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_24, Field)  #91 (line in Coconut source)
            _coconut_case_item_25 = _coconut.fields_of(Field)(_coconut_case_item_24)[0]  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_25, Var)  #91 (line in Coconut source)
            _coconut_case_item_26 = _coconut.fields_of(Var)(_coconut_case_item_25)[1]  #91 (line in Coconut source)
            assert _coconut_case_item_26 == 0  #91 (line in Coconut source)
            _coconut_case_item_27 = _coconut.fields_of(Field)(_coconut_case_item_24)[1]  #91 (line in Coconut source)
            assert _coconut_case_item_27 == "array"  #91 (line in Coconut source)
            _coconut_case_item_28 = _coconut.fields_of(App)(e)[1]  #91 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_28, ListLit)  #91 (line in Coconut source)
            _coconut_case_items_0 = _coconut.fields_of(ListLit)(_coconut_case_item_28)[1]  #91 (line in Coconut source)
            _coconut_where_values_0 = [_arbitrary(item) for item in _coconut_case_items_0]  #93 (line in Coconut source)
            return Array(tuple(_coconut_where_values_0)) if None not in _coconut_where_values_0 else None  #92 (line in Coconut source)

        if _coconut.isinstance(e, App) and _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_item_29 = _coconut.fields_of(App)(e)[0]  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_29, Field)  #94 (line in Coconut source)
            _coconut_case_item_30 = _coconut.fields_of(Field)(_coconut_case_item_29)[0]  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_30, Var)  #94 (line in Coconut source)
            _coconut_case_item_31 = _coconut.fields_of(Var)(_coconut_case_item_30)[1]  #94 (line in Coconut source)
            assert _coconut_case_item_31 == 0  #94 (line in Coconut source)
            _coconut_case_item_32 = _coconut.fields_of(Field)(_coconut_case_item_29)[1]  #94 (line in Coconut source)
            assert _coconut_case_item_32 == "object"  #94 (line in Coconut source)
            _coconut_case_item_33 = _coconut.fields_of(App)(e)[1]  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_33, ListLit)  #94 (line in Coconut source)
            _coconut_case_items_1 = _coconut.fields_of(ListLit)(_coconut_case_item_33)[1]  #94 (line in Coconut source)
            _coconut_where_entries_0 = map(_coconut_partial(_key_value, "mapKey", "mapValue"), _coconut_case_items_1)  #96 (line in Coconut source)
            _coconut_where_values_1 = {  #97 (line in Coconut source)
                entry[0]: x for entry in _coconut_where_entries_0 if entry is not None for x in [_arbitrary(entry[1]),] if x is not None}  #98 (line in Coconut source)
            return Object(frozendict(_coconut_where_values_1)) if len(_coconut_where_values_1) == len(_coconut_case_items_1) else None  #95 (line in Coconut source)

        return None  #100 (line in Coconut source)


# Values:


else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": '_coconut.typing.Optional[Value]'})  #84 (line in Coconut source)
    def _arbitrary(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """JSON from a function of what makes it, or None if it's something else."""  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #86 (line in Coconut source)
            if _coconut_match_args_len == 1:  #86 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Field):  #86 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Field, 'Field', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[1] == "null"):  #86 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #86 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, Var):  #86 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Var, 'Var', 2)  # type: _coconut_matched_fields  #86 (line in Coconut source)
                            if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_3[1] == 0):  #86 (line in Coconut source)
                                if not _coconut_match_kwargs:  #86 (line in Coconut source)
                                    _coconut_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_match_check_0:  #86 (line in Coconut source)

                return _coconut_tail_call_of(Null)()  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #87 (line in Coconut source)
            if _coconut_match_args_len == 1:  #87 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, App):  #87 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, App, 'App', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #87 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #87 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_5[1]  #87 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_6, Field)) and (_coconut.isinstance(_coconut_match_temp_7, BoolLit)):  #87 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Field, 'Field', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                            if (_coconut_match_temp_8 is not None) and (_coconut_match_temp_8[1] == "bool") and (_coconut_match_temp_9 is not None):  #87 (line in Coconut source)
                                _coconut_match_temp_10 = _coconut_match_temp_8[0]  #87 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_9[0]  #87 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_10, Var):  #87 (line in Coconut source)
                                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Var, 'Var', 2)  # type: _coconut_matched_fields  #87 (line in Coconut source)
                                    if (_coconut_match_temp_11 is not None) and (_coconut_match_temp_11[1] == 0):  #87 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                                            _coconut_match_check_0 = True  #87 (line in Coconut source)
            if _coconut_match_check_0:  #87 (line in Coconut source)
                x = _coconut_match_set_name_x  #87 (line in Coconut source)

                return _coconut_tail_call_of(Bool)(x)  #87 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if not TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], App)) if _coconut_match_args_len == 1 else False  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 1:  #88 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0]  #88 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, App):  #88 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, App, 'App', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #88 (line in Coconut source)
                            _coconut_match_temp_14 = _coconut_match_temp_13[0]  #88 (line in Coconut source)
                            _coconut_match_temp_15 = _coconut_match_temp_13[1]  #88 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_14, Field)) and (_coconut.isinstance(_coconut_match_temp_15, TextLit)):  #88 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Field, 'Field', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                                _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                                if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_16[1] == "string") and (_coconut_match_temp_17 is not None):  #88 (line in Coconut source)
                                    _coconut_match_temp_18 = _coconut_match_temp_16[0]  #88 (line in Coconut source)
                                    _coconut_match_temp_19 = _coconut_match_temp_17[0]  #88 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_17[1]  #88 (line in Coconut source)
                                    if (_coconut.isinstance(_coconut_match_temp_18, Var)) and ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 0):  #88 (line in Coconut source)
                                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Var, 'Var', 2)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                                        if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_20[1] == 0):  #88 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                                _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #88 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _arbitrary:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)

                    return _coconut_tail_call_of(String)(x)  #88 (line in Coconut source)

        if not _coconut_match_check_0:  #89 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #89 (line in Coconut source)
                if _coconut_match_args_len == 1:  #89 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #89 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, App):  #89 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, App, 'App', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #89 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22[0]  #89 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_22[1]  #89 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_23, Field)) and (_coconut.isinstance(_coconut_match_temp_24, IntegerLit)):  #89 (line in Coconut source)
                                _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Field, 'Field', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                                _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                                if (_coconut_match_temp_25 is not None) and (_coconut_match_temp_25[1] == "integer") and (_coconut_match_temp_26 is not None):  #89 (line in Coconut source)
                                    _coconut_match_temp_27 = _coconut_match_temp_25[0]  #89 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_26[0]  #89 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_27, Var):  #89 (line in Coconut source)
                                        _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Var, 'Var', 2)  # type: _coconut_matched_fields  #89 (line in Coconut source)
                                        if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_28[1] == 0):  #89 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #89 (line in Coconut source)
                                                _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    x = _coconut_match_set_name_x  #89 (line in Coconut source)

                    return _coconut_tail_call_of(Number)(x)  #89 (line in Coconut source)

        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #90 (line in Coconut source)
                if _coconut_match_args_len == 1:  #90 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[0]  #90 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_29, App):  #90 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, App, 'App', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #90 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30[0]  #90 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_30[1]  #90 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_31, Field)) and (_coconut.isinstance(_coconut_match_temp_32, DoubleLit)):  #90 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_31, Field, 'Field', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_32, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                                if (_coconut_match_temp_33 is not None) and (_coconut_match_temp_34 is not None):  #90 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut_match_temp_33[0]  #90 (line in Coconut source)
                                    _coconut_match_temp_36 = _coconut_match_temp_33[1]  #90 (line in Coconut source)
                                    _coconut_match_set_name_x = _coconut_match_temp_34[0]  #90 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_35, Var):  #90 (line in Coconut source)
                                        _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Var, 'Var', 2)  # type: _coconut_matched_fields  #90 (line in Coconut source)
                                        if (_coconut_match_temp_37 is not None) and (_coconut_match_temp_37[1] == 0):  #90 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #90 (line in Coconut source)
                                                _coconut_match_check_0 = True  #90 (line in Coconut source)
                if _coconut_match_check_0:  #90 (line in Coconut source)
                    _coconut_match_check_0 = False  #90 (line in Coconut source)
                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                        if _coconut_match_temp_36 == "number":  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)

                    if not _coconut_match_check_0:  #90 (line in Coconut source)
                        if _coconut_match_temp_36 == "double":  #90 (line in Coconut source)
                            _coconut_match_check_0 = True  #90 (line in Coconut source)


                if _coconut_match_check_0:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)

                    return _coconut_tail_call_of(Number)(x)  #90 (line in Coconut source)

        if not _coconut_match_check_0:  #91 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #91 (line in Coconut source)
                if _coconut_match_args_len == 1:  #91 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[0]  #91 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_38, App):  #91 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, App, 'App', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #91 (line in Coconut source)
                            _coconut_match_temp_40 = _coconut_match_temp_39[0]  #91 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_39[1]  #91 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_40, Field)) and (_coconut.isinstance(_coconut_match_temp_41, ListLit)):  #91 (line in Coconut source)
                                _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, Field, 'Field', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                                _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                                if (_coconut_match_temp_42 is not None) and (_coconut_match_temp_42[1] == "array") and (_coconut_match_temp_43 is not None):  #91 (line in Coconut source)
                                    _coconut_match_temp_44 = _coconut_match_temp_42[0]  #91 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_43[1]  #91 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_44, Var):  #91 (line in Coconut source)
                                        _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, Var, 'Var', 2)  # type: _coconut_matched_fields  #91 (line in Coconut source)
                                        if (_coconut_match_temp_45 is not None) and (_coconut_match_temp_45[1] == 0):  #91 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #91 (line in Coconut source)
                                                _coconut_match_check_0 = True  #91 (line in Coconut source)
                if _coconut_match_check_0:  #91 (line in Coconut source)
                    items = _coconut_match_set_name_items  #91 (line in Coconut source)

                    _coconut_where_values_0 = [_arbitrary(item) for item in items]  #93 (line in Coconut source)
                    if None not in _coconut_where_values_0:  #92 (line in Coconut source)
                        return _coconut_tail_call_of(Array)(tuple(_coconut_where_values_0))  #92 (line in Coconut source)
                    return None  #92 (line in Coconut source)


        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #94 (line in Coconut source)
                if _coconut_match_args_len == 1:  #94 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0]  #94 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_46, App):  #94 (line in Coconut source)
                        _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, App, 'App', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                        if _coconut_match_temp_47 is not None:  #94 (line in Coconut source)
                            _coconut_match_temp_48 = _coconut_match_temp_47[0]  #94 (line in Coconut source)
                            _coconut_match_temp_49 = _coconut_match_temp_47[1]  #94 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_48, Field)) and (_coconut.isinstance(_coconut_match_temp_49, ListLit)):  #94 (line in Coconut source)
                                _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_48, Field, 'Field', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                                _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_49, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                                if (_coconut_match_temp_50 is not None) and (_coconut_match_temp_50[1] == "object") and (_coconut_match_temp_51 is not None):  #94 (line in Coconut source)
                                    _coconut_match_temp_52 = _coconut_match_temp_50[0]  #94 (line in Coconut source)
                                    _coconut_match_set_name_items = _coconut_match_temp_51[1]  #94 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_52, Var):  #94 (line in Coconut source)
                                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, Var, 'Var', 2)  # type: _coconut_matched_fields  #94 (line in Coconut source)
                                        if (_coconut_match_temp_53 is not None) and (_coconut_match_temp_53[1] == 0):  #94 (line in Coconut source)
                                            if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                                _coconut_match_check_0 = True  #94 (line in Coconut source)
                if _coconut_match_check_0:  #94 (line in Coconut source)
                    items = _coconut_match_set_name_items  #94 (line in Coconut source)

                    _coconut_where_entries_0 = map(_coconut_partial(_key_value, "mapKey", "mapValue"), items)  #96 (line in Coconut source)
                    _coconut_where_values_1 = {entry[0]: x for entry in _coconut_where_entries_0 if entry is not None for x in [_arbitrary(entry[1]),] if x is not None}  #98 (line in Coconut source)
                    if len(_coconut_where_values_1) == len(items):  #95 (line in Coconut source)
                        return _coconut_tail_call_of(Object)(frozendict(_coconut_where_values_1))  #95 (line in Coconut source)
                    return None  #95 (line in Coconut source)


        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)

                return None  #100 (line in Coconut source)






        if _coconut_match_check_0 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _arbitrary:', _coconut_match_args, _coconut_match_kwargs)  #83 (line in Coconut source)




@_coconut_tco  #106 (line in Coconut source)
def dhallToJSON(e: Expr) -> Either[CompileError, Value]:  #106 (line in Coconut source)
    """
    dhallToJSON :: Expr s Void -> Either CompileError Value
    -- an expression that has a type (and doesn't have imports) as JSON
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_json)(normalize(e))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dhallToJSON)  #106 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _json(e: Expr) -> Either[CompileError, Value]:  #114 (line in Coconut source)

        _coconut_case_fields_26 = _coconut_match_fields(None, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, Some, 'Some', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        if _coconut.isinstance(e, BoolLit):  #116 (line in Coconut source)
            _coconut_case_x_4 = _coconut.fields_of(BoolLit)(e)[0]  #116 (line in Coconut source)
            return Right(Bool(_coconut_case_x_4))  #116 (line in Coconut source)
        if (_coconut.isinstance(e, NaturalLit) or _coconut.isinstance(e, IntegerLit) or _coconut.isinstance(e, DoubleLit)):  #117 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #117 (line in Coconut source)
            return Right(Number(_coconut_case_x_5))  #117 (line in Coconut source)
        if _coconut.isinstance(e, TextLit) and _coconut.bool():  #118 (line in Coconut source)
            _coconut_case_item_34 = _coconut.fields_of(TextLit)(e)[0]  #118 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_34, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_34, (_coconut.str, _coconut.bytes))  #118 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_34) == 0  #118 (line in Coconut source)
            _coconut_case_x_6 = _coconut.fields_of(TextLit)(e)[1]  #118 (line in Coconut source)
            return Right(String(_coconut_case_x_6))  #118 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #119 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #119 (line in Coconut source)
            return _each(items).__fmap__(lambda xs: Array(tuple(xs)))  #119 (line in Coconut source)
        if _coconut.isinstance(e, Some):  #120 (line in Coconut source)
            _coconut_case_x_7 = _coconut_sentinel  #120 (line in Coconut source)
            return _json(_coconut_case_x_7)  #120 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_item_35 = _coconut.fields_of(App)(e)[0]  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_35, Builtin)  #121 (line in Coconut source)
            _coconut_case_item_36 = _coconut.fields_of(Builtin)(_coconut_case_item_35)[0]  #121 (line in Coconut source)
            assert _coconut_case_item_36 == "None"  #121 (line in Coconut source)
            return Right(Null())  #121 (line in Coconut source)
        if _coconut.isinstance(e, Builtin) and _coconut.bool():  #122 (line in Coconut source)
            _coconut_case_item_37 = _coconut.fields_of(Builtin)(e)[0]  #122 (line in Coconut source)
            assert _coconut_case_item_37 == "None"  #122 (line in Coconut source)
            _coconut_case_e_0 = e  #122 (line in Coconut source)
            return Left(CompileError(_coconut_case_e_0, "None needs the type of the value that isn't there"))  #122 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #123 (line in Coconut source)
            _coconut_case_e_1 = _coconut_sentinel  #123 (line in Coconut source)
            if temporalToText(_coconut_case_e_1) is not None:  #123 (line in Coconut source)
                return Right(String(T.cast(str, temporalToText(_coconut_case_e_1))))  #123 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #124 (line in Coconut source)
            _coconut_case_e_2 = fields = _coconut_sentinel  #124 (line in Coconut source)
            return (_nested(_coconut_case_e_2, fields) if fields.keys() == {"field", "nesting", "contents"} else _object(fields))  #125 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #127 (line in Coconut source)
            _coconut_case_item_38 = _coconut.fields_of(App)(e)[0]  #127 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_38, Field)  #127 (line in Coconut source)
            _coconut_case_item_39 = _coconut.fields_of(Field)(_coconut_case_item_38)[0]  #127 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_39, Union)  #127 (line in Coconut source)
            _coconut_case_x_8 = _coconut.fields_of(App)(e)[1]  #127 (line in Coconut source)
            return _json(_coconut_case_x_8)  #127 (line in Coconut source)
        if _coconut.isinstance(e, Field) and _coconut.bool():  #128 (line in Coconut source)
            _coconut_case_item_40 = _coconut.fields_of(Field)(e)[0]  #128 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_40, Union)  #128 (line in Coconut source)
            name = _coconut.fields_of(Field)(e)[1]  #128 (line in Coconut source)
            return Right(String(name))  #128 (line in Coconut source)
        if _coconut.isinstance(e, Lam):  #129 (line in Coconut source)
            _coconut_case_e_3 = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_case_match_to_0 = alphaNormalize(_coconut_case_e_3)  #130 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                tp = _coconut_sentinel  #131 (line in Coconut source)
                _coconut_case_x_9 = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Lam):  #131 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                if _coconut_match_temp_54 is not None:  #131 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_temp_54[1]  #131 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_temp_54[2]  #131 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_55, Const)) and (_coconut.isinstance(_coconut_match_temp_56, Lam)):  #131 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, Const, 'Const', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                        if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_57[0] == "Type") and (_coconut_match_temp_58 is not None):  #131 (line in Coconut source)
                            _coconut_match_set_name_tp = _coconut_match_temp_58[1]  #131 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_58[2]  #131 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_case_match_check_0:  #131 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #131 (line in Coconut source)
                _coconut_case_x_9 = _coconut_match_set_name_x  #131 (line in Coconut source)
            if _coconut_case_match_check_0 and not (tp in _json_types()):  #131 (line in Coconut source)
                _coconut_case_match_check_0 = False  #131 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    assert tp in _json_types()  #131 (line in Coconut source)
                return _made_of(_coconut_case_e_3, _arbitrary(_coconut_case_x_9))  #131 (line in Coconut source)
            return Left(CompileError(_coconut_case_e_3, "A function isn't a value"))  #132 (line in Coconut source)
        _coconut_case_e_4 = _coconut_sentinel  #133 (line in Coconut source)
        _coconut_where_text_0 = temporalToText(_coconut_case_e_4)  #135 (line in Coconut source)


        return Right(String(_coconut_where_text_0)) if _coconut_where_text_0 is not None else Left(CompileError(_coconut_case_e_4, "Not a value"))  #134 (line in Coconut source)

else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 e', {"e": 'Expr', "return": 'Either[CompileError, Value]'})  #115 (line in Coconut source)
    def _json(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_1:  #116 (line in Coconut source)
            if _coconut_match_args_len == 1:  #116 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #116 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, BoolLit):  #116 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, BoolLit, 'BoolLit', 1)  # type: _coconut_matched_fields  #116 (line in Coconut source)
                    if _coconut_match_temp_60 is not None:  #116 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_60[0]  #116 (line in Coconut source)
                        if not _coconut_match_kwargs:  #116 (line in Coconut source)
                            _coconut_match_check_1 = True  #116 (line in Coconut source)
            if _coconut_match_check_1:  #116 (line in Coconut source)
                x = _coconut_match_set_name_x  #116 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Bool(x))  #116 (line in Coconut source)

        if not _coconut_match_check_1:  #117 (line in Coconut source)
            if _coconut_match_args_len == 1:  #117 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0]  #117 (line in Coconut source)
                if not _coconut_match_kwargs:  #117 (line in Coconut source)
                    _coconut_match_check_1 = True  #117 (line in Coconut source)
            if _coconut_match_check_1:  #117 (line in Coconut source)
                _coconut_match_check_1 = False  #117 (line in Coconut source)
                if not _coconut_match_check_1:  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, NaturalLit):  #117 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, NaturalLit, 'NaturalLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_62 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_62[0]  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                    if _coconut_match_check_1:  #117 (line in Coconut source)
                        x = _coconut_match_set_name_x  #117 (line in Coconut source)

                if not _coconut_match_check_1:  #117 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_temp_61  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, IntegerLit):  #117 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, IntegerLit, 'IntegerLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_64[0]  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                    if _coconut_match_check_1:  #117 (line in Coconut source)
                        x = _coconut_match_set_name_x  #117 (line in Coconut source)

                if not _coconut_match_check_1:  #117 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_temp_61  #117 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_65, DoubleLit):  #117 (line in Coconut source)
                        _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #117 (line in Coconut source)
                        if _coconut_match_temp_66 is not None:  #117 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_66[0]  #117 (line in Coconut source)
                            _coconut_match_check_1 = True  #117 (line in Coconut source)
                    if _coconut_match_check_1:  #117 (line in Coconut source)
                        x = _coconut_match_set_name_x  #117 (line in Coconut source)


            if _coconut_match_check_1:  #117 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Number(x))  #117 (line in Coconut source)

        if not _coconut_match_check_1:  #118 (line in Coconut source)
            if _coconut_match_args_len == 1:  #118 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0]  #118 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_67, TextLit):  #118 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #118 (line in Coconut source)
                    if _coconut_match_temp_68 is not None:  #118 (line in Coconut source)
                        _coconut_match_temp_69 = _coconut_match_temp_68[0]  #118 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_68[1]  #118 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list) or _coconut.isinstance(_coconut_match_temp_69, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_69) == 0):  #118 (line in Coconut source)
                            if not _coconut_match_kwargs:  #118 (line in Coconut source)
                                _coconut_match_check_1 = True  #118 (line in Coconut source)
            if _coconut_match_check_1:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)
                if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_69, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_69, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_69, _coconut.str_like_types)):  #118 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _json:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #118 (line in Coconut source)

                return _coconut_tail_call_of(Right)(String(x))  #118 (line in Coconut source)

        if not _coconut_match_check_1:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, ListLit):  #119 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #119 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_71[1]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_1 = True  #119 (line in Coconut source)
            if _coconut_match_check_1:  #119 (line in Coconut source)
                items = _coconut_match_set_name_items  #119 (line in Coconut source)

                return _coconut_tail_call_of(_each(items).__fmap__)(lambda xs: Array(tuple(xs)))  #119 (line in Coconut source)

        if not _coconut_match_check_1:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, Some):  #120 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, Some, 'Some', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_73[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_1 = True  #120 (line in Coconut source)
            if _coconut_match_check_1:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)

                return _coconut_tail_call_of(_json)(x)  #120 (line in Coconut source)

        if not _coconut_match_check_1:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, App):  #121 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, App, 'App', 2)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #121 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_75[0]  #121 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_76, Builtin):  #121 (line in Coconut source)
                            _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                            if (_coconut_match_temp_77 is not None) and (_coconut_match_temp_77[0] == "None"):  #121 (line in Coconut source)
                                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                                    _coconut_match_check_1 = True  #121 (line in Coconut source)
            if _coconut_match_check_1:  #121 (line in Coconut source)

                return _coconut_tail_call_of(Right)(Null())  #121 (line in Coconut source)

        if not _coconut_match_check_1:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Builtin):  #122 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_78  #122 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if (_coconut_match_temp_79 is not None) and (_coconut_match_temp_79[0] == "None"):  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_1 = True  #122 (line in Coconut source)
            if _coconut_match_check_1:  #122 (line in Coconut source)
                e = _coconut_match_set_name_e  #122 (line in Coconut source)

                return _coconut_tail_call_of(Left)(CompileError(e, "None needs the type of the value that isn't there"))  #122 (line in Coconut source)

        if not _coconut_match_check_1:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, RecordLit):  #123 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_80  #123 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_1 = True  #123 (line in Coconut source)
            if _coconut_match_check_1:  #123 (line in Coconut source)
                e = _coconut_match_set_name_e  #123 (line in Coconut source)
                if temporalToText(e) is not None:  #123 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(String(T.cast(str, temporalToText(e))))  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_1 = False  #123 (line in Coconut source)

        if not _coconut_match_check_1:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, RecordLit):  #124 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_82  #124 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_83[0]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_1 = True  #124 (line in Coconut source)
            if _coconut_match_check_1:  #124 (line in Coconut source)
                e = _coconut_match_set_name_e  #124 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #124 (line in Coconut source)

                if fields.keys() == {"field", "nesting", "contents"}:  #125 (line in Coconut source)
                    return _coconut_tail_call_of(_nested)(e, fields)  #125 (line in Coconut source)
                return _coconut_tail_call_of(_object)(fields)  #125 (line in Coconut source)

        if not _coconut_match_check_1:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, App):  #127 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_84, App, 'App', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #127 (line in Coconut source)
                        _coconut_match_temp_86 = _coconut_match_temp_85[0]  #127 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_85[1]  #127 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_86, Field):  #127 (line in Coconut source)
                            _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, Field, 'Field', 2)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                            if _coconut_match_temp_87 is not None:  #127 (line in Coconut source)
                                _coconut_match_temp_88 = _coconut_match_temp_87[0]  #127 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_88, Union):  #127 (line in Coconut source)
                                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, Union, 'Union', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                                    if _coconut_match_temp_89 is not None:  #127 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                                            _coconut_match_check_1 = True  #127 (line in Coconut source)
            if _coconut_match_check_1:  #127 (line in Coconut source)
                x = _coconut_match_set_name_x  #127 (line in Coconut source)

                return _coconut_tail_call_of(_json)(x)  #127 (line in Coconut source)

        if not _coconut_match_check_1:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, Field):  #128 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, Field, 'Field', 2)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #128 (line in Coconut source)
                        _coconut_match_temp_92 = _coconut_match_temp_91[0]  #128 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_91[1]  #128 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_92, Union):  #128 (line in Coconut source)
                            _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, Union, 'Union', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                            if _coconut_match_temp_93 is not None:  #128 (line in Coconut source)
                                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                                    _coconut_match_check_1 = True  #128 (line in Coconut source)
            if _coconut_match_check_1:  #128 (line in Coconut source)
                name = _coconut_match_set_name_name  #128 (line in Coconut source)

                return _coconut_tail_call_of(Right)(String(name))  #128 (line in Coconut source)

        if not _coconut_match_check_1:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, Lam):  #129 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_94  #129 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_1 = True  #129 (line in Coconut source)
            if _coconut_match_check_1:  #129 (line in Coconut source)
                e = _coconut_match_set_name_e  #129 (line in Coconut source)

                _coconut_case_match_to_0 = alphaNormalize(e)  #130 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
                if TYPE_CHECKING:  #131 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_sentinel  #131 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                    tp = _coconut_sentinel  #131 (line in Coconut source)
                    x = _coconut_sentinel  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Lam):  #131 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_case_match_to_0, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #131 (line in Coconut source)
                        _coconut_match_temp_55 = _coconut_match_temp_54[1]  #131 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_54[2]  #131 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_55, Const)) and (_coconut.isinstance(_coconut_match_temp_56, Lam)):  #131 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, Const, 'Const', 1)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #131 (line in Coconut source)
                            if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_57[0] == "Type") and (_coconut_match_temp_58 is not None):  #131 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_58[1]  #131 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_58[2]  #131 (line in Coconut source)
                                _coconut_case_match_check_0 = True  #131 (line in Coconut source)
                if _coconut_case_match_check_0:  #131 (line in Coconut source)
                    tp = _coconut_match_set_name_tp  #131 (line in Coconut source)
                    x = _coconut_match_set_name_x  #131 (line in Coconut source)
                if _coconut_case_match_check_0 and not (tp in _json_types()):  #131 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #131 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #131 (line in Coconut source)
                    if TYPE_CHECKING:  #131 (line in Coconut source)
                        assert tp in _json_types()  #131 (line in Coconut source)
                    return _coconut_tail_call_of(_made_of)(e, _arbitrary(x))  #131 (line in Coconut source)
                return _coconut_tail_call_of(Left)(CompileError(e, "A function isn't a value"))  #132 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("e" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("e")  #133 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_96  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                e = _coconut_match_set_name_e  #133 (line in Coconut source)

                _coconut_where_text_0 = temporalToText(e)  #135 (line in Coconut source)


                if _coconut_where_text_0 is not None:  #134 (line in Coconut source)
                    return _coconut_tail_call_of(Right)(String(_coconut_where_text_0))  #134 (line in Coconut source)
                return _coconut_tail_call_of(Left)(CompileError(e, "Not a value"))  #134 (line in Coconut source)


        if _coconut_match_check_1 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _json:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




@_coconut_tco  #134 (line in Coconut source)
def _each(items: _coconut.typing.Iterable[Expr]) -> Either[CompileError, T.List[Value]]:  #138 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(traverse(_json, list(items)), Right([]))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_each)  #138 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def _made_of(e: Expr, found: _coconut.typing.Optional[Value]) -> Either[CompileError, Value]:  #142 (line in Coconut source)
    if found is not None:  #143 (line in Coconut source)
        return _coconut_tail_call_of(Right)(found)  #143 (line in Coconut source)
    return _coconut_tail_call_of(Left)(CompileError(e, "Not JSON"))  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_made_of)  #142 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _object(fields: T.Mapping[str, Expr]) -> Either[CompileError, Value]:  #146 (line in Coconut source)
    return _coconut_tail_call_of(_each(fields.values()).__fmap__)(lambda xs: Object(frozendict(zip(fields, xs))))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_object)  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _nested(e: Expr, fields: T.Mapping[str, Expr]) -> Either[CompileError, Value]:  #150 (line in Coconut source)
    """A record that says how to keep the name of a union's alternative, or one that only looks like it."""  #151 (line in Coconut source)
    name, contents = _alternative(fields["contents"])  #152 (line in Coconut source)
    _coconut_case_match_to_1 = (fields["field"], fields["nesting"])  #153 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #154 (line in Coconut source)
    if TYPE_CHECKING:  #154 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #154 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #154 (line in Coconut source)
        _coconut_match_set_name_ways = _coconut_sentinel  #154 (line in Coconut source)
        _coconut_match_set_name_nested = _coconut_sentinel  #154 (line in Coconut source)
        field = _coconut_sentinel  #154 (line in Coconut source)
        ways = _coconut_sentinel  #154 (line in Coconut source)
        nested = _coconut_sentinel  #154 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #154 (line in Coconut source)
        _coconut_match_temp_97 = _coconut_case_match_to_1[0]  #154 (line in Coconut source)
        _coconut_match_temp_98 = _coconut_case_match_to_1[1]  #154 (line in Coconut source)
        if (_coconut.isinstance(_coconut_match_temp_97, TextLit)) and (_coconut.isinstance(_coconut_match_temp_98, App)):  #154 (line in Coconut source)
            _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_97, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
            _coconut_match_temp_100 = _coconut_match_fields(_coconut_match_temp_98, App, 'App', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
            if (_coconut_match_temp_99 is not None) and (_coconut_match_temp_100 is not None):  #154 (line in Coconut source)
                _coconut_match_temp_101 = _coconut_match_temp_99[0]  #154 (line in Coconut source)
                _coconut_match_set_name_field = _coconut_match_temp_99[1]  #154 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_temp_100[0]  #154 (line in Coconut source)
                _coconut_match_temp_103 = _coconut_match_temp_100[1]  #154 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list) or _coconut.isinstance(_coconut_match_temp_101, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_101) == 0) and (_coconut.isinstance(_coconut_match_temp_102, Field)) and (_coconut.isinstance(_coconut_match_temp_103, TextLit)):  #154 (line in Coconut source)
                    _coconut_match_temp_104 = _coconut_match_fields(_coconut_match_temp_102, Field, 'Field', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_103, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                    if (_coconut_match_temp_104 is not None) and (_coconut_match_temp_104[1] == "Nested") and (_coconut_match_temp_105 is not None):  #154 (line in Coconut source)
                        _coconut_match_temp_106 = _coconut_match_temp_104[0]  #154 (line in Coconut source)
                        _coconut_match_temp_107 = _coconut_match_temp_105[0]  #154 (line in Coconut source)
                        _coconut_match_set_name_nested = _coconut_match_temp_105[1]  #154 (line in Coconut source)
                        if (_coconut.isinstance(_coconut_match_temp_106, Union)) and ((_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list) or _coconut.isinstance(_coconut_match_temp_107, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_107) == 0):  #154 (line in Coconut source)
                            _coconut_match_temp_108 = _coconut_match_fields(_coconut_match_temp_106, Union, 'Union', 1)  # type: _coconut_matched_fields  #154 (line in Coconut source)
                            if _coconut_match_temp_108 is not None:  #154 (line in Coconut source)
                                _coconut_match_set_name_ways = _coconut_match_temp_108[0]  #154 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #154 (line in Coconut source)
    if _coconut_case_match_check_1:  #154 (line in Coconut source)
        field = _coconut_match_set_name_field  #154 (line in Coconut source)
        ways = _coconut_match_set_name_ways  #154 (line in Coconut source)
        nested = _coconut_match_set_name_nested  #154 (line in Coconut source)
    if _coconut_case_match_check_1 and not (name is not None and _is_nesting(ways)):  #154 (line in Coconut source)
        _coconut_case_match_check_1 = False  #154 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_101, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_101, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_101, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_107, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_107, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_107, _coconut.str_like_types)):  #154 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TextLit((), field), App(Field(Union(ways), "Nested"), TextLit((), nested))) if name is not None and _is_nesting(ways):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            assert name is not None and _is_nesting(ways)  #154 (line in Coconut source)
        value = _json(contents) if contents is not None else Right(Null())  #155 (line in Coconut source)
        return _coconut_tail_call_of(value.__fmap__)(lambda x: Object(_coconut_frozendict({field: String(name), nested: x})))  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #157 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_sentinel  #157 (line in Coconut source)
            _coconut_match_set_name_way = _coconut_sentinel  #157 (line in Coconut source)
            field = _coconut_sentinel  #157 (line in Coconut source)
            way = _coconut_sentinel  #157 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #157 (line in Coconut source)
            _coconut_match_temp_109 = _coconut_case_match_to_1[0]  #157 (line in Coconut source)
            _coconut_match_set_name_way = _coconut_case_match_to_1[1]  #157 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_109, TextLit):  #157 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_fields(_coconut_match_temp_109, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #157 (line in Coconut source)
                if _coconut_match_temp_110 is not None:  #157 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_temp_110[0]  #157 (line in Coconut source)
                    _coconut_match_set_name_field = _coconut_match_temp_110[1]  #157 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list) or _coconut.isinstance(_coconut_match_temp_111, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_111) == 0):  #157 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_1:  #157 (line in Coconut source)
            field = _coconut_match_set_name_field  #157 (line in Coconut source)
            way = _coconut_match_set_name_way  #157 (line in Coconut source)
        if _coconut_case_match_check_1 and not (name is not None and _is_inline(way)):  #157 (line in Coconut source)
            _coconut_case_match_check_1 = False  #157 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_111, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_111, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_111, _coconut.str_like_types)):  #157 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (TextLit((), field), way) if name is not None and _is_inline(way):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #157 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
            if TYPE_CHECKING:  #157 (line in Coconut source)
                assert name is not None and _is_inline(way)  #157 (line in Coconut source)
            if contents is not None and not (isinstance)(contents, RecordLit):  #158 (line in Coconut source)
                return _coconut_tail_call_of(Left)(  #159 (line in Coconut source)
                    CompileError(e, f"❰{pretty(contents)}❱, which is the contents of an inline union, isn't a record"))  #160 (line in Coconut source)
            others = contents.fields if contents is not None else {}  #162 (line in Coconut source)
            return _coconut_tail_call_of(_object)(dict(sorted({**others, field: TextLit((), name)}.items())))  #163 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_object)(fields)  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nested)  #150 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    def _alternative(e: Expr) -> (_coconut.typing.Tuple[_coconut.typing.Optional[str], _coconut.typing.Optional[Expr]]):  #168 (line in Coconut source)
        """The name of a union's value, and what's in it."""  #168 (line in Coconut source)

        _coconut_case_fields_44 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
        if _coconut.isinstance(e, App) and _coconut.bool():  #171 (line in Coconut source)
            _coconut_case_item_41 = _coconut.fields_of(App)(e)[0]  #171 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_41, Field)  #171 (line in Coconut source)
            _coconut_case_name_0 = _coconut.fields_of(Field)(_coconut_case_item_41)[1]  #171 (line in Coconut source)
            x = _coconut.fields_of(App)(e)[1]  #171 (line in Coconut source)
            return (_coconut_case_name_0, x)  #171 (line in Coconut source)
        if _coconut.isinstance(e, Field):  #172 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(Field)(e)[1]  #172 (line in Coconut source)
            return (_coconut_case_name_1, None)  #172 (line in Coconut source)
        return (None, None)  #173 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_match_params('1 e', {"e": 'Expr', "return": '(_coconut.typing.Tuple[_coconut.typing.Optional[str], _coconut.typing.Optional[Expr]])'})  #168 (line in Coconut source)
    def _alternative(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """The name of a union's value, and what's in it."""  #168 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_2:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_112 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_112, App):  #171 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_fields(_coconut_match_temp_112, App, 'App', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_113 is not None:  #171 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_temp_113[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_113[1]  #171 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_114, Field):  #171 (line in Coconut source)
                            _coconut_match_temp_115 = _coconut_match_fields(_coconut_match_temp_114, Field, 'Field', 2)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                            if _coconut_match_temp_115 is not None:  #171 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_115[1]  #171 (line in Coconut source)
                                if not _coconut_match_kwargs:  #171 (line in Coconut source)
                                    _coconut_match_check_2 = True  #171 (line in Coconut source)
            if _coconut_match_check_2:  #171 (line in Coconut source)
                name = _coconut_match_set_name_name  #171 (line in Coconut source)
                x = _coconut_match_set_name_x  #171 (line in Coconut source)

                return (name, x)  #171 (line in Coconut source)

        if not _coconut_match_check_2:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_116 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_116, Field):  #172 (line in Coconut source)
                    _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_116, Field, 'Field', 2)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                    if _coconut_match_temp_117 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_117[1]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_2 = True  #172 (line in Coconut source)
            if _coconut_match_check_2:  #172 (line in Coconut source)
                name = _coconut_match_set_name_name  #172 (line in Coconut source)

                return (name, None)  #172 (line in Coconut source)

        if not _coconut_match_check_2:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  #173 (line in Coconut source)
                    _coconut_match_check_2 = True  #173 (line in Coconut source)
            if _coconut_match_check_2:  #173 (line in Coconut source)

                return (None, None)  #173 (line in Coconut source)



        if _coconut_match_check_2 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _alternative:', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




def _is_nesting(ways: T.Mapping[str, _coconut.typing.Optional[Expr]]) -> bool:  #176 (line in Coconut source)
    return ways.keys() == {"Inline", "Nested"} and ways["Nested"] == D.Text and ways["Inline"] in (None, Record({}))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_nesting)  #176 (line in Coconut source)


if TYPE_CHECKING:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    def _is_inline(way: Expr) -> bool:  #180 (line in Coconut source)

        _coconut_case_fields_47 = _coconut_match_fields(None, Field, 'Field', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, Union, 'Union', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
        if (_coconut.isinstance(way, Field) or _coconut.isinstance(way, App)) and _coconut.bool():  #182 (line in Coconut source)
            ways = _coconut_sentinel  #182 (line in Coconut source)
            return _is_nesting(ways)  #182 (line in Coconut source)
        return False  #183 (line in Coconut source)


# Leaving things out:


else:  #180 (line in Coconut source)
    @_coconut_tco  #180 (line in Coconut source)
    @_coconut_match_params('1 way', {"way": 'Expr', "return": 'bool'})  #181 (line in Coconut source)
    def _is_inline(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #180 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #180 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #180 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #180 (line in Coconut source)
        if not _coconut_match_check_3:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_118 = _coconut_match_args[0]  #182 (line in Coconut source)
                if not _coconut_match_kwargs:  #182 (line in Coconut source)
                    _coconut_match_check_3 = True  #182 (line in Coconut source)
            if _coconut_match_check_3:  #182 (line in Coconut source)
                _coconut_match_check_3 = False  #182 (line in Coconut source)
                if not _coconut_match_check_3:  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_118, Field):  #182 (line in Coconut source)
                        _coconut_match_temp_119 = _coconut_match_fields(_coconut_match_temp_118, Field, 'Field', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if (_coconut_match_temp_119 is not None) and (_coconut_match_temp_119[1] == "Inline"):  #182 (line in Coconut source)
                            _coconut_match_temp_120 = _coconut_match_temp_119[0]  #182 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_120, Union):  #182 (line in Coconut source)
                                _coconut_match_temp_121 = _coconut_match_fields(_coconut_match_temp_120, Union, 'Union', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                if _coconut_match_temp_121 is not None:  #182 (line in Coconut source)
                                    _coconut_match_set_name_ways = _coconut_match_temp_121[0]  #182 (line in Coconut source)
                                    _coconut_match_check_3 = True  #182 (line in Coconut source)
                    if _coconut_match_check_3:  #182 (line in Coconut source)
                        ways = _coconut_match_set_name_ways  #182 (line in Coconut source)

                if not _coconut_match_check_3:  #182 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_temp_118  #182 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_122, App):  #182 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_fields(_coconut_match_temp_122, App, 'App', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                        if _coconut_match_temp_123 is not None:  #182 (line in Coconut source)
                            _coconut_match_temp_124 = _coconut_match_temp_123[0]  #182 (line in Coconut source)
                            _coconut_match_temp_125 = _coconut_match_temp_123[1]  #182 (line in Coconut source)
                            if (_coconut.isinstance(_coconut_match_temp_124, Field)) and (_coconut.isinstance(_coconut_match_temp_125, RecordLit)):  #182 (line in Coconut source)
                                _coconut_match_temp_126 = _coconut_match_fields(_coconut_match_temp_124, Field, 'Field', 2)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_125, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                if (_coconut_match_temp_126 is not None) and (_coconut_match_temp_126[1] == "Inline") and (_coconut_match_temp_127 is not None):  #182 (line in Coconut source)
                                    _coconut_match_temp_128 = _coconut_match_temp_126[0]  #182 (line in Coconut source)
                                    if _coconut.isinstance(_coconut_match_temp_128, Union):  #182 (line in Coconut source)
                                        _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, Union, 'Union', 1)  # type: _coconut_matched_fields  #182 (line in Coconut source)
                                        if _coconut_match_temp_129 is not None:  #182 (line in Coconut source)
                                            _coconut_match_set_name_ways = _coconut_match_temp_129[0]  #182 (line in Coconut source)
                                            _coconut_match_check_3 = True  #182 (line in Coconut source)
                    if _coconut_match_check_3:  #182 (line in Coconut source)
                        ways = _coconut_match_set_name_ways  #182 (line in Coconut source)


            if _coconut_match_check_3:  #182 (line in Coconut source)

                return _coconut_tail_call_of(_is_nesting)(ways)  #182 (line in Coconut source)

        if not _coconut_match_check_3:  #183 (line in Coconut source)
            if _coconut_match_args_len == 1:  #183 (line in Coconut source)
                if not _coconut_match_kwargs:  #183 (line in Coconut source)
                    _coconut_match_check_3 = True  #183 (line in Coconut source)
            if _coconut_match_check_3:  #183 (line in Coconut source)

                return False  #183 (line in Coconut source)






        if _coconut_match_check_3 is False:  #180 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_inline:', _coconut_match_args, _coconut_match_kwargs)  #180 (line in Coconut source)




if TYPE_CHECKING:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    def omitNull(x: Value) -> Value:  #189 (line in Coconut source)
        """
    omitNull :: Value -> Value
    -- without the fields that are null
    """  #189 (line in Coconut source)

        _coconut_case_fields_51 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
        if _coconut.isinstance(x, Object):  #195 (line in Coconut source)
            fields = _coconut.fields_of(Object)(x)[0]  #195 (line in Coconut source)
            return Object(_present(omitNull, fields))  #195 (line in Coconut source)
        if _coconut.isinstance(x, Array):  #196 (line in Coconut source)
            xs = _coconut.fields_of(Array)(x)[0]  #196 (line in Coconut source)
            return Array(tuple(map(omitNull, xs)))  #196 (line in Coconut source)
        return x  #197 (line in Coconut source)


else:  #189 (line in Coconut source)
    @_coconut_tco  #189 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Value', "return": 'Value'})  #193 (line in Coconut source)
    def omitNull(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """
    omitNull :: Value -> Value
    -- without the fields that are null
    """  #189 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_4:  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, Object):  #195 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_fields(_coconut_match_temp_130, Object, 'Object', 1)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_131 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_131[0]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_4 = True  #195 (line in Coconut source)
            if _coconut_match_check_4:  #195 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #195 (line in Coconut source)

                return _coconut_tail_call_of(Object)(_present(omitNull, fields))  #195 (line in Coconut source)

        if not _coconut_match_check_4:  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #196 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, Array):  #196 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, Array, 'Array', 1)  # type: _coconut_matched_fields  #196 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #196 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_133[0]  #196 (line in Coconut source)
                        if not _coconut_match_kwargs:  #196 (line in Coconut source)
                            _coconut_match_check_4 = True  #196 (line in Coconut source)
            if _coconut_match_check_4:  #196 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #196 (line in Coconut source)

                return _coconut_tail_call_of(Array)(tuple(map(omitNull, xs)))  #196 (line in Coconut source)

        if not _coconut_match_check_4:  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #197 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_134  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_4 = True  #197 (line in Coconut source)
            if _coconut_match_check_4:  #197 (line in Coconut source)
                x = _coconut_match_set_name_x  #197 (line in Coconut source)

                return x  #197 (line in Coconut source)



        if _coconut_match_check_4 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def omitNull:', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




if TYPE_CHECKING:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    def omitEmpty(x: Value) -> Value:  #200 (line in Coconut source)
        """
    omitEmpty :: Value -> Value
    -- without the fields and items that are null, or that have nothing in them
    """  #200 (line in Coconut source)

        _coconut_case_fields_53 = _coconut_match_fields(None, Object, 'Object', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, Array, 'Array', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
        if _coconut.isinstance(x, Object):  #206 (line in Coconut source)
            fields = _coconut.fields_of(Object)(x)[0]  #206 (line in Coconut source)
            _coconut_where_rest_0 = _present(omitEmpty, fields)  #208 (line in Coconut source)
            return Object(_coconut_where_rest_0) if _coconut_where_rest_0 else Null()  #207 (line in Coconut source)

        if _coconut.isinstance(x, Array):  #209 (line in Coconut source)
            xs = _coconut.fields_of(Array)(x)[0]  #209 (line in Coconut source)
            _coconut_where_rest_1 = tuple((x for x in map(omitEmpty, xs) if x != Null()))  #211 (line in Coconut source)
            return Array(_coconut_where_rest_1) if _coconut_where_rest_1 else Null()  #210 (line in Coconut source)

        return x  #212 (line in Coconut source)


else:  #200 (line in Coconut source)
    @_coconut_tco  #200 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'Value', "return": 'Value'})  #204 (line in Coconut source)
    def omitEmpty(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #200 (line in Coconut source)
        """
    omitEmpty :: Value -> Value
    -- without the fields and items that are null, or that have nothing in them
    """  #200 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #200 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #200 (line in Coconut source)
        if not _coconut_match_check_5:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_135 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_135, Object):  #206 (line in Coconut source)
                    _coconut_match_temp_136 = _coconut_match_fields(_coconut_match_temp_135, Object, 'Object', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
                    if _coconut_match_temp_136 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_136[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_5 = True  #206 (line in Coconut source)
            if _coconut_match_check_5:  #206 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #206 (line in Coconut source)

                _coconut_where_rest_0 = _present(omitEmpty, fields)  #208 (line in Coconut source)
                if _coconut_where_rest_0:  #207 (line in Coconut source)
                    return _coconut_tail_call_of(Object)(_coconut_where_rest_0)  #207 (line in Coconut source)
                return _coconut_tail_call_of(Null)()  #207 (line in Coconut source)


        if not _coconut_match_check_5:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_137 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_137, Array):  #209 (line in Coconut source)
                    _coconut_match_temp_138 = _coconut_match_fields(_coconut_match_temp_137, Array, 'Array', 1)  # type: _coconut_matched_fields  #209 (line in Coconut source)
                    if _coconut_match_temp_138 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_138[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_5 = True  #209 (line in Coconut source)
            if _coconut_match_check_5:  #209 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #209 (line in Coconut source)

                _coconut_where_rest_1 = tuple((x for x in map(omitEmpty, xs) if x != Null()))  #211 (line in Coconut source)
                if _coconut_where_rest_1:  #210 (line in Coconut source)
                    return _coconut_tail_call_of(Array)(_coconut_where_rest_1)  #210 (line in Coconut source)
                return _coconut_tail_call_of(Null)()  #210 (line in Coconut source)


        if not _coconut_match_check_5:  #212 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #212 (line in Coconut source)
                _coconut_match_temp_139 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #212 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_139  #212 (line in Coconut source)
                if not _coconut_match_kwargs:  #212 (line in Coconut source)
                    _coconut_match_check_5 = True  #212 (line in Coconut source)
            if _coconut_match_check_5:  #212 (line in Coconut source)
                x = _coconut_match_set_name_x  #212 (line in Coconut source)

                return x  #212 (line in Coconut source)



        if _coconut_match_check_5 is False:  #200 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def omitEmpty:', _coconut_match_args, _coconut_match_kwargs)  #200 (line in Coconut source)




@_coconut_tco  #215 (line in Coconut source)
def _present(func: _coconut.typing.Callable[[Value], Value], fields: T.Mapping[str, Value]) -> T.Mapping[str, Value]:  #215 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)({name: y for name, y in ((name, func(x)) for name, x in fields.items()) if y != Null()})  #216 (line in Coconut source)


# Maps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_present)  #215 (line in Coconut source)


class _coconut_union_Conversion(_coconut.union_base):  #222 (line in Coconut source)
    """
    data Conversion = NoConversion | Conversion { mapKey :: Text, mapValue :: Text }
    -- the names of the fields in the lists of records that are objects in JSON
    """  #226 (line in Coconut source)
    __slots__ = ()  #222 (line in Coconut source)
    if TYPE_CHECKING:  #222 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoConversion], _coconut.typing.Type[MapConversion]], ...]]'  #222 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Conversion]]'  #222 (line in Coconut source)
    else:  #222 (line in Coconut source)
        _coconut_union_variants = ('NoConversion', 'MapConversion')  #222 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Conversion'))(_coconut_union_Conversion)  #222 (line in Coconut source)
class NoConversion(_coconut_union_Conversion, _coconut.collections.namedtuple("NoConversion", ()), _coconut.union_variant):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ()  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

class MapConversion(_coconut_union_Conversion, _coconut.typing.NamedTuple("MapConversion", [("mapKey", 'str'), ("mapValue", 'str')]), _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('mapKey', 'mapValue')  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        mapKey: str  #228 (line in Coconut source)
        mapValue: str  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mapKey, mapValue,) = _coconut.data_field_getters(2)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mapKey', 'mapValue'))  #228 (line in Coconut source)


#: defaultConversion :: Conversion
if TYPE_CHECKING:  #222 (line in Coconut source)
    Conversion = NoConversion | MapConversion  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _coconut_union_Conversion.__union_variants__ = (NoConversion, MapConversion)  #222 (line in Coconut source)
    _coconut_union_Conversion.__union__ = _coconut_union_Conversion  #222 (line in Coconut source)
    Conversion = _coconut_union_Conversion  #222 (line in Coconut source)

defaultConversion = MapConversion("mapKey", "mapValue")  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def convertToHomogeneousMaps(conversion: Conversion, e: Expr) -> Expr:  #235 (line in Coconut source)
    """
    convertToHomogeneousMaps :: Conversion -> Expr s Void -> Expr s Void
    -- an expression with records for its maps
    """  #239 (line in Coconut source)
    _coconut_case_match_to_2 = conversion  #240 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #241 (line in Coconut source)
    if TYPE_CHECKING:  #241 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #241 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, NoConversion):  #241 (line in Coconut source)
        _coconut_match_temp_140 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is NoConversion and _coconut.len(_coconut_case_match_to_2) == 0 else _coconut_match_data_fields(_coconut_case_match_to_2, NoConversion, 'NoConversion', 0)  #241 (line in Coconut source)
        if _coconut_match_temp_140 is not None:  #241 (line in Coconut source)
            _coconut_case_match_check_2 = True  #241 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #241 (line in Coconut source)
        return e  #241 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #242 (line in Coconut source)
            _coconut_match_set_name_key = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_sentinel  #242 (line in Coconut source)
            key = _coconut_sentinel  #242 (line in Coconut source)
            value = _coconut_sentinel  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, MapConversion):  #242 (line in Coconut source)
            _coconut_match_temp_141 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is MapConversion and _coconut.len(_coconut_case_match_to_2) == 2 else _coconut_match_data_fields(_coconut_case_match_to_2, MapConversion, 'MapConversion', 2)  #242 (line in Coconut source)
            if _coconut_match_temp_141 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_141[0]  #242 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_141[1]  #242 (line in Coconut source)
                _coconut_case_match_check_2 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_2:  #242 (line in Coconut source)
            key = _coconut_match_set_name_key  #242 (line in Coconut source)
            value = _coconut_match_set_name_value  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(_with_maps)(key, value, normalize(e))  #242 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #240 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, NoConversion) or _coconut.isinstance(_coconut_case_match_to_2, MapConversion):  #240 (line in Coconut source)
                _coconut.match_already_handled()  #240 (line in Coconut source)
            else:  #240 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #240 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #240 (line in Coconut source)

    raise _coconut_MatchError('match conversion:', _coconut_case_match_to_2)  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertToHomogeneousMaps)  #235 (line in Coconut source)


if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def _with_maps(key: str, value: str, e: Expr) -> Expr:  #245 (line in Coconut source)

        _coconut_case_fields_55 = _coconut_match_fields(None, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #247 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_57 = _coconut_match_fields(None, App, 'App', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_58 = _coconut_match_fields(None, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_59 = _coconut_match_fields(None, Record, 'Record', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
        _coconut_case_fields_60 = _coconut_match_fields(None, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
        if _coconut.isinstance(e, Lam):  #247 (line in Coconut source)
            _coconut_case_e_5 = e  #247 (line in Coconut source)
            return _coconut_case_e_5  #247 (line in Coconut source)
        if _coconut.isinstance(e, ListLit) and _coconut.bool():  #249 (line in Coconut source)
            _coconut_case_item_42 = _coconut.fields_of(ListLit)(e)[0]  #249 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_42, App)  #249 (line in Coconut source)
            _coconut_case_item_43 = _coconut.fields_of(App)(_coconut_case_item_42)[0]  #249 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_43, Builtin)  #249 (line in Coconut source)
            _coconut_case_item_44 = _coconut.fields_of(Builtin)(_coconut_case_item_43)[0]  #249 (line in Coconut source)
            assert _coconut_case_item_44 == "List"  #249 (line in Coconut source)
            _coconut_case_item_45 = _coconut.fields_of(App)(_coconut_case_item_42)[1]  #249 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_45, Record)  #249 (line in Coconut source)
            _coconut_case_item_46 = _coconut.fields_of(ListLit)(e)[1]  #249 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_46, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_46, (_coconut.str, _coconut.bytes))  #249 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_46) == 0  #249 (line in Coconut source)
            fields = _coconut.fields_of(Record)(_coconut_case_item_45)[0]  #249 (line in Coconut source)
            if fields.keys() == {key, value}:  #249 (line in Coconut source)
                return RecordLit({})  #250 (line in Coconut source)
        if _coconut.isinstance(e, ListLit):  #251 (line in Coconut source)
            items = _coconut.fields_of(ListLit)(e)[1]  #251 (line in Coconut source)
            if items and all((_key_value(key, value, x) is not None for x in items)):  #251 (line in Coconut source)
                return RecordLit({name: _with_maps(key, value, x) for name, x in map(_coconut_partial(_key_value, key, value), items)})  # type: ignore  #252 (line in Coconut source)
        _coconut_case_e_6 = _coconut_sentinel  #253 (line in Coconut source)
        return overSubExpressions(_coconut_partial(_with_maps, key, value), _coconut_case_e_6)  #253 (line in Coconut source)


else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 key, value, e', {"key": 'str', "value": 'str', "e": 'Expr', "return": 'Expr'})  #246 (line in Coconut source)
    def _with_maps(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_6:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, Lam):  #247 (line in Coconut source)
                    _coconut_match_set_name_e = _coconut_match_temp_142  #247 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, Lam, 'Lam', 3)  # type: _coconut_matched_fields  #247 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_6 = True  #247 (line in Coconut source)
            if _coconut_match_check_6:  #247 (line in Coconut source)
                e = _coconut_match_set_name_e  #247 (line in Coconut source)

                return e  #247 (line in Coconut source)

        if not _coconut_match_check_6:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("value" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[1]  #248 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[2]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, ListLit):  #248 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                    if _coconut_match_temp_145 is not None:  #248 (line in Coconut source)
                        _coconut_match_temp_146 = _coconut_match_temp_145[0]  #248 (line in Coconut source)
                        _coconut_match_temp_147 = _coconut_match_temp_145[1]  #248 (line in Coconut source)
                        if (  #248 (line in Coconut source)
                            _coconut.isinstance(_coconut_match_temp_146, App)) and ((_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list) or _coconut.isinstance(_coconut_match_temp_147, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_147) == 0):  #249 (line in Coconut source)
                            _coconut_match_temp_148 = _coconut_match_fields(_coconut_match_temp_146, App, 'App', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                            if _coconut_match_temp_148 is not None:  #248 (line in Coconut source)
                                _coconut_match_temp_149 = _coconut_match_temp_148[0]  #248 (line in Coconut source)
                                _coconut_match_temp_150 = _coconut_match_temp_148[1]  #248 (line in Coconut source)
                                if (  #248 (line in Coconut source)
                                    _coconut.isinstance(_coconut_match_temp_149, Builtin)) and (_coconut.isinstance(_coconut_match_temp_150, Record)):  #249 (line in Coconut source)
                                    _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_149, Builtin, 'Builtin', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                                    _coconut_match_temp_152 = _coconut_match_fields(_coconut_match_temp_150, Record, 'Record', 1)  # type: _coconut_matched_fields  #248 (line in Coconut source)
                                    if (_coconut_match_temp_151 is not None) and (_coconut_match_temp_151[0] ==  #248 (line in Coconut source)
                                        "List") and (_coconut_match_temp_152 is not None):  #249 (line in Coconut source)
                                        _coconut_match_set_name_fields = _coconut_match_temp_152[0]  #248 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                                            _coconut_match_check_6 = True  #248 (line in Coconut source)
            if _coconut_match_check_6:  #248 (line in Coconut source)
                key = _coconut_match_set_name_key  #248 (line in Coconut source)
                value = _coconut_match_set_name_value  #248 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #248 (line in Coconut source)
                if fields.keys() == {key, value}:  #249 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_147, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_147, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_147, _coconut.str_like_types)):  #248 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _with_maps:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)

                    return _coconut_tail_call_of(RecordLit)({})  #250 (line in Coconut source)
                else:  #249 (line in Coconut source)
                    _coconut_match_check_6 = False  #248 (line in Coconut source)

        if not _coconut_match_check_6:  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("value" not in _coconut_match_kwargs):  #251 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #251 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[1]  #251 (line in Coconut source)
                _coconut_match_temp_153 = _coconut_match_args[2]  #251 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_153, ListLit):  #251 (line in Coconut source)
                    _coconut_match_temp_154 = _coconut_match_fields(_coconut_match_temp_153, ListLit, 'ListLit', 2)  # type: _coconut_matched_fields  #251 (line in Coconut source)
                    if _coconut_match_temp_154 is not None:  #251 (line in Coconut source)
                        _coconut_match_set_name_items = _coconut_match_temp_154[1]  #251 (line in Coconut source)
                        if not _coconut_match_kwargs:  #251 (line in Coconut source)
                            _coconut_match_check_6 = True  #251 (line in Coconut source)
            if _coconut_match_check_6:  #251 (line in Coconut source)
                key = _coconut_match_set_name_key  #251 (line in Coconut source)
                value = _coconut_match_set_name_value  #251 (line in Coconut source)
                items = _coconut_match_set_name_items  #251 (line in Coconut source)
                if items and all((_key_value(key, value, x) is not None for x in items)):  #251 (line in Coconut source)

                    return _coconut_tail_call_of(RecordLit)({name: _with_maps(key, value, x) for name, x in map(_coconut_partial(_key_value, key, value), items)})  # type: ignore  #252 (line in Coconut source)
                else:  #251 (line in Coconut source)
                    _coconut_match_check_6 = False  #251 (line in Coconut source)

        if not _coconut_match_check_6:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("e" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_155 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #253 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #253 (line in Coconut source)
                _coconut_match_temp_157 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("e")  #253 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_155  #253 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_156  #253 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_157  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_6 = True  #253 (line in Coconut source)
            if _coconut_match_check_6:  #253 (line in Coconut source)
                key = _coconut_match_set_name_key  #253 (line in Coconut source)
                value = _coconut_match_set_name_value  #253 (line in Coconut source)
                e = _coconut_match_set_name_e  #253 (line in Coconut source)

                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_with_maps, key, value), e)  #253 (line in Coconut source)



        if _coconut_match_check_6 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _with_maps:', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




if TYPE_CHECKING:  #256 (line in Coconut source)
    def _key_value(key: str, value: str, e: Expr) -> _coconut.typing.Optional[(_coconut.typing.Tuple[str, Expr])]:  #256 (line in Coconut source)

        _coconut_case_fields_61 = _coconut_match_fields(None, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut.isinstance(e, RecordLit):  #258 (line in Coconut source)
            fields = _coconut.fields_of(RecordLit)(e)[0]  #258 (line in Coconut source)
            if fields.keys() == {key, value}:  #258 (line in Coconut source)
                _coconut_case_match_to_3 = fields[key]  #259 (line in Coconut source)
                _coconut_case_match_check_3 = False  # type: _coconut.bool  #260 (line in Coconut source)
                if TYPE_CHECKING:  #260 (line in Coconut source)
                    _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #260 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_sentinel  #260 (line in Coconut source)
                    name = _coconut_sentinel  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, TextLit):  #260 (line in Coconut source)
                    _coconut_match_temp_158 = _coconut_match_fields(_coconut_case_match_to_3, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if _coconut_match_temp_158 is not None:  #260 (line in Coconut source)
                        _coconut_match_temp_159 = _coconut_match_temp_158[0]  #260 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_158[1]  #260 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list) or _coconut.isinstance(_coconut_match_temp_159, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_159) == 0):  #260 (line in Coconut source)
                            _coconut_case_match_check_3 = True  #260 (line in Coconut source)
                if _coconut_case_match_check_3:  #260 (line in Coconut source)
                    name = _coconut_match_set_name_name  #260 (line in Coconut source)
                if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_159, _coconut.str_like_types)):  #260 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TextLit((), name) = (name, fields[value])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
                if _coconut_case_match_check_3 is True:  #260 (line in Coconut source)
                    return (name, fields[value])  #260 (line in Coconut source)
                if _coconut_case_match_check_3 is False:  #261 (line in Coconut source)
                    if TYPE_CHECKING:  #261 (line in Coconut source)
                        _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #261 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_sentinel  #261 (line in Coconut source)
                        name = _coconut_sentinel  #261 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, Field):  #261 (line in Coconut source)
                        _coconut_match_temp_160 = _coconut_match_fields(_coconut_case_match_to_3, Field, 'Field', 2)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                        if _coconut_match_temp_160 is not None:  #261 (line in Coconut source)
                            _coconut_match_temp_161 = _coconut_match_temp_160[0]  #261 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_160[1]  #261 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_161, Union):  #261 (line in Coconut source)
                                _coconut_match_temp_162 = _coconut_match_fields(_coconut_match_temp_161, Union, 'Union', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                                if _coconut_match_temp_162 is not None:  #261 (line in Coconut source)
                                    _coconut_case_match_check_3 = True  #261 (line in Coconut source)
                    if _coconut_case_match_check_3:  #261 (line in Coconut source)
                        name = _coconut_match_set_name_name  #261 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #261 (line in Coconut source)
                        return (name, fields[value])  #261 (line in Coconut source)
                return None  #262 (line in Coconut source)
        return None  #263 (line in Coconut source)


# Numbers that JSON doesn't have:


else:  #256 (line in Coconut source)
    @_coconut_match_params('3 key, value, e', {"key": 'str', "value": 'str', "e": 'Expr', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[str, Expr])]'})  #256 (line in Coconut source)
    def _key_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #256 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #256 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #256 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #256 (line in Coconut source)
        if not _coconut_match_check_7:  #258 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("key" not in _coconut_match_kwargs) and ("value" not in _coconut_match_kwargs):  #258 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_args[0]  #258 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_args[1]  #258 (line in Coconut source)
                _coconut_match_temp_163 = _coconut_match_args[2]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_163, RecordLit):  #258 (line in Coconut source)
                    _coconut_match_temp_164 = _coconut_match_fields(_coconut_match_temp_163, RecordLit, 'RecordLit', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_164 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_fields = _coconut_match_temp_164[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_7 = True  #258 (line in Coconut source)
            if _coconut_match_check_7:  #258 (line in Coconut source)
                key = _coconut_match_set_name_key  #258 (line in Coconut source)
                value = _coconut_match_set_name_value  #258 (line in Coconut source)
                fields = _coconut_match_set_name_fields  #258 (line in Coconut source)
                if fields.keys() == {key, value}:  #258 (line in Coconut source)

                    _coconut_case_match_to_3 = fields[key]  #259 (line in Coconut source)
                    _coconut_case_match_check_3 = False  # type: _coconut.bool  #260 (line in Coconut source)
                    if TYPE_CHECKING:  #260 (line in Coconut source)
                        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #260 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_sentinel  #260 (line in Coconut source)
                        name = _coconut_sentinel  #260 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_3, TextLit):  #260 (line in Coconut source)
                        _coconut_match_temp_158 = _coconut_match_fields(_coconut_case_match_to_3, TextLit, 'TextLit', 2)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                        if _coconut_match_temp_158 is not None:  #260 (line in Coconut source)
                            _coconut_match_temp_159 = _coconut_match_temp_158[0]  #260 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_158[1]  #260 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list) or _coconut.isinstance(_coconut_match_temp_159, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_159) == 0):  #260 (line in Coconut source)
                                _coconut_case_match_check_3 = True  #260 (line in Coconut source)
                    if _coconut_case_match_check_3:  #260 (line in Coconut source)
                        name = _coconut_match_set_name_name  #260 (line in Coconut source)
                    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_159, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_159, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_159, _coconut.str_like_types)):  #260 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case TextLit((), name) = (name, fields[value])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
                    if _coconut_case_match_check_3 is True:  #260 (line in Coconut source)
                        return (name, fields[value])  #260 (line in Coconut source)
                    if _coconut_case_match_check_3 is False:  #261 (line in Coconut source)
                        if TYPE_CHECKING:  #261 (line in Coconut source)
                            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #261 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_sentinel  #261 (line in Coconut source)
                            name = _coconut_sentinel  #261 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_3, Field):  #261 (line in Coconut source)
                            _coconut_match_temp_160 = _coconut_match_fields(_coconut_case_match_to_3, Field, 'Field', 2)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                            if _coconut_match_temp_160 is not None:  #261 (line in Coconut source)
                                _coconut_match_temp_161 = _coconut_match_temp_160[0]  #261 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_160[1]  #261 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_161, Union):  #261 (line in Coconut source)
                                    _coconut_match_temp_162 = _coconut_match_fields(_coconut_match_temp_161, Union, 'Union', 1)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                                    if _coconut_match_temp_162 is not None:  #261 (line in Coconut source)
                                        _coconut_case_match_check_3 = True  #261 (line in Coconut source)
                        if _coconut_case_match_check_3:  #261 (line in Coconut source)
                            name = _coconut_match_set_name_name  #261 (line in Coconut source)
                        if _coconut_case_match_check_3 is True:  #261 (line in Coconut source)
                            return (name, fields[value])  #261 (line in Coconut source)
                    return None  #262 (line in Coconut source)
                else:  #258 (line in Coconut source)
                    _coconut_match_check_7 = False  #258 (line in Coconut source)

        if not _coconut_match_check_7:  #263 (line in Coconut source)
            if _coconut_match_args_len == 3:  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_7 = True  #263 (line in Coconut source)
            if _coconut_match_check_7:  #263 (line in Coconut source)

                return None  #263 (line in Coconut source)






        if _coconut_match_check_7 is False:  #256 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _key_value:', _coconut_match_args, _coconut_match_kwargs)  #256 (line in Coconut source)




class _coconut_union_SpecialDoubleMode(_coconut.union_base):  #269 (line in Coconut source)
    """
    data SpecialDoubleMode = UseYAMLEncoding | ForbidWithinJSON | ApproximateWithinJSON
    -- what to do with Infinity and NaN: write them as YAML does, raise an
    --  error, or use the largest number, and null for NaN
    """  #274 (line in Coconut source)
    __slots__ = ()  #269 (line in Coconut source)
    if TYPE_CHECKING:  #269 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[UseYAMLEncoding], _coconut.typing.Type[ForbidWithinJSON], _coconut.typing.Type[ApproximateWithinJSON]], ...]]'  #269 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SpecialDoubleMode]]'  #269 (line in Coconut source)
    else:  #269 (line in Coconut source)
        _coconut_union_variants = ('UseYAMLEncoding', 'ForbidWithinJSON', 'ApproximateWithinJSON')  #269 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SpecialDoubleMode'))(_coconut_union_SpecialDoubleMode)  #269 (line in Coconut source)
class UseYAMLEncoding(_coconut_union_SpecialDoubleMode, _coconut.collections.namedtuple("UseYAMLEncoding", ()), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ()  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)

class ForbidWithinJSON(_coconut_union_SpecialDoubleMode, _coconut.collections.namedtuple("ForbidWithinJSON", ()), _coconut.union_variant):  #276 (line in Coconut source)
    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ()  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)

class ApproximateWithinJSON(_coconut_union_SpecialDoubleMode, _coconut.collections.namedtuple("ApproximateWithinJSON", ()), _coconut.union_variant):  #277 (line in Coconut source)
    __slots__ = ()  #277 (line in Coconut source)
    _coconut_is_data = True  #277 (line in Coconut source)
    __match_args__ = ()  #277 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #277 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #277 (line in Coconut source)
    def __eq__(self, other):  #277 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #277 (line in Coconut source)
    def __hash__(self):  #277 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #277 (line in Coconut source)
    if not TYPE_CHECKING:  #277 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #277 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #277 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #277 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #277 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #277 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #277 (line in Coconut source)



if TYPE_CHECKING:  #269 (line in Coconut source)
    SpecialDoubleMode = UseYAMLEncoding | ForbidWithinJSON | ApproximateWithinJSON  #269 (line in Coconut source)
else:  #269 (line in Coconut source)
    _coconut_union_SpecialDoubleMode.__union_variants__ = (UseYAMLEncoding, ForbidWithinJSON, ApproximateWithinJSON)  #269 (line in Coconut source)
    _coconut_union_SpecialDoubleMode.__union__ = _coconut_union_SpecialDoubleMode  #269 (line in Coconut source)
    SpecialDoubleMode = _coconut_union_SpecialDoubleMode  #269 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def handleSpecialDoubles(mode: SpecialDoubleMode, e: Expr) -> Either[CompileError, Expr]:  #280 (line in Coconut source)
    """
    handleSpecialDoubles :: SpecialDoubleMode -> Expr s Void -> Either CompileError (Expr s Void)
    """  #283 (line in Coconut source)
    try:  #284 (line in Coconut source)
        return Right(_special(mode, e))  #285 (line in Coconut source)
    except CompileError as err:  #286 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleSpecialDoubles)  #280 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _special(mode: SpecialDoubleMode, e: Expr) -> Expr:  #290 (line in Coconut source)

        _coconut_case_fields_62 = _coconut_match_fields(None, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        if _coconut.isinstance(e, DoubleLit):  #292 (line in Coconut source)
            x = _coconut.fields_of(DoubleLit)(e)[0]  #292 (line in Coconut source)
            if not _math.isfinite(x):  #292 (line in Coconut source)
                _coconut_case_match_to_4 = mode  #293 (line in Coconut source)
                _coconut_case_match_check_4 = False  # type: _coconut.bool  #294 (line in Coconut source)
                if TYPE_CHECKING:  #294 (line in Coconut source)
                    _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_4, UseYAMLEncoding):  #294 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_data_fields(_coconut_case_match_to_4, UseYAMLEncoding, 'UseYAMLEncoding', 0)  #294 (line in Coconut source)
                    if _coconut_match_temp_165 is not None:  #294 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #294 (line in Coconut source)
                if _coconut_case_match_check_4 is True:  #294 (line in Coconut source)
                    return TextLit((), "nan" if _math.isnan(x) else "inf" if x > 0 else "-inf")  #294 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #295 (line in Coconut source)
                    if TYPE_CHECKING:  #295 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #295 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, ForbidWithinJSON):  #295 (line in Coconut source)
                        _coconut_match_temp_166 = _coconut_match_data_fields(_coconut_case_match_to_4, ForbidWithinJSON, 'ForbidWithinJSON', 0)  #295 (line in Coconut source)
                        if _coconut_match_temp_166 is not None:  #295 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #295 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #295 (line in Coconut source)
                        return _not_a_number(x)  #295 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #296 (line in Coconut source)
                    if TYPE_CHECKING:  #296 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #296 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, ApproximateWithinJSON):  #296 (line in Coconut source)
                        _coconut_match_temp_167 = _coconut_match_data_fields(_coconut_case_match_to_4, ApproximateWithinJSON, 'ApproximateWithinJSON', 0)  #296 (line in Coconut source)
                        if _coconut_match_temp_167 is not None:  #296 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #296 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #296 (line in Coconut source)
                        return App(D.None_, D.Double) if _math.isnan(x) else DoubleLit(_math.copysign(1.7976931348623157e308, x))  #296 (line in Coconut source)
                if _coconut_case_match_check_4 is False:  #293 (line in Coconut source)
                    if TYPE_CHECKING:  #293 (line in Coconut source)
                        _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #293 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, UseYAMLEncoding) or _coconut.isinstance(_coconut_case_match_to_4, ForbidWithinJSON) or _coconut.isinstance(_coconut_case_match_to_4, ApproximateWithinJSON):  #293 (line in Coconut source)
                            _coconut.match_already_handled()  #293 (line in Coconut source)
                        else:  #293 (line in Coconut source)
                            _coconut.match_must_be_total(_coconut_case_match_to_4)  #293 (line in Coconut source)
                            _coconut.match_unhandled(_coconut_case_match_to_4)  #293 (line in Coconut source)

                raise _coconut_MatchError('match mode:', _coconut_case_match_to_4)  #293 (line in Coconut source)

        return overSubExpressions(_coconut_partial(_special, mode), e)  #297 (line in Coconut source)


else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('0 mode, e', {"mode": 'SpecialDoubleMode', "e": 'Expr', "return": 'Expr'})  #291 (line in Coconut source)
    def _special(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_8:  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("mode" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_args[1]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, DoubleLit):  #292 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, DoubleLit, 'DoubleLit', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_169[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_8 = True  #292 (line in Coconut source)
            if _coconut_match_check_8:  #292 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #292 (line in Coconut source)
                x = _coconut_match_set_name_x  #292 (line in Coconut source)
                if not _math.isfinite(x):  #292 (line in Coconut source)

                    _coconut_case_match_to_4 = mode  #293 (line in Coconut source)
                    _coconut_case_match_check_4 = False  # type: _coconut.bool  #294 (line in Coconut source)
                    if TYPE_CHECKING:  #294 (line in Coconut source)
                        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #294 (line in Coconut source)
                    if _coconut.isinstance(_coconut_case_match_to_4, UseYAMLEncoding):  #294 (line in Coconut source)
                        _coconut_match_temp_165 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is UseYAMLEncoding and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, UseYAMLEncoding, 'UseYAMLEncoding', 0)  #294 (line in Coconut source)
                        if _coconut_match_temp_165 is not None:  #294 (line in Coconut source)
                            _coconut_case_match_check_4 = True  #294 (line in Coconut source)
                    if _coconut_case_match_check_4 is True:  #294 (line in Coconut source)
                        return _coconut_tail_call_of(TextLit)((), "nan" if _math.isnan(x) else "inf" if x > 0 else "-inf")  #294 (line in Coconut source)
                    if _coconut_case_match_check_4 is False:  #295 (line in Coconut source)
                        if TYPE_CHECKING:  #295 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #295 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, ForbidWithinJSON):  #295 (line in Coconut source)
                            _coconut_match_temp_166 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is ForbidWithinJSON and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, ForbidWithinJSON, 'ForbidWithinJSON', 0)  #295 (line in Coconut source)
                            if _coconut_match_temp_166 is not None:  #295 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #295 (line in Coconut source)
                        if _coconut_case_match_check_4 is True:  #295 (line in Coconut source)
                            return _coconut_tail_call_of(_not_a_number)(x)  #295 (line in Coconut source)
                    if _coconut_case_match_check_4 is False:  #296 (line in Coconut source)
                        if TYPE_CHECKING:  #296 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #296 (line in Coconut source)
                        if _coconut.isinstance(_coconut_case_match_to_4, ApproximateWithinJSON):  #296 (line in Coconut source)
                            _coconut_match_temp_167 = _coconut_case_match_to_4 if _coconut_type(_coconut_case_match_to_4) is ApproximateWithinJSON and _coconut.len(_coconut_case_match_to_4) == 0 else _coconut_match_data_fields(_coconut_case_match_to_4, ApproximateWithinJSON, 'ApproximateWithinJSON', 0)  #296 (line in Coconut source)
                            if _coconut_match_temp_167 is not None:  #296 (line in Coconut source)
                                _coconut_case_match_check_4 = True  #296 (line in Coconut source)
                        if _coconut_case_match_check_4 is True:  #296 (line in Coconut source)
                            if _math.isnan(x):  #296 (line in Coconut source)
                                return _coconut_tail_call_of(App)(D.None_, D.Double)  #296 (line in Coconut source)
                            return _coconut_tail_call_of(DoubleLit)(_math.copysign(1.7976931348623157e308, x))  #296 (line in Coconut source)
                    if _coconut_case_match_check_4 is False:  #293 (line in Coconut source)
                        if TYPE_CHECKING:  #293 (line in Coconut source)
                            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #293 (line in Coconut source)
                            if _coconut.isinstance(_coconut_case_match_to_4, UseYAMLEncoding) or _coconut.isinstance(_coconut_case_match_to_4, ForbidWithinJSON) or _coconut.isinstance(_coconut_case_match_to_4, ApproximateWithinJSON):  #293 (line in Coconut source)
                                _coconut.match_already_handled()  #293 (line in Coconut source)
                            else:  #293 (line in Coconut source)
                                _coconut.match_must_be_total(_coconut_case_match_to_4)  #293 (line in Coconut source)
                                _coconut.match_unhandled(_coconut_case_match_to_4)  #293 (line in Coconut source)

                    raise _coconut_MatchError('match mode:', _coconut_case_match_to_4)  #293 (line in Coconut source)

                else:  #292 (line in Coconut source)
                    _coconut_match_check_8 = False  #292 (line in Coconut source)

        if not _coconut_match_check_8:  #297 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("mode" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("e" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_170 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("mode")  #297 (line in Coconut source)
                _coconut_match_temp_171 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("e")  #297 (line in Coconut source)
                _coconut_match_set_name_mode = _coconut_match_temp_170  #297 (line in Coconut source)
                _coconut_match_set_name_e = _coconut_match_temp_171  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_8 = True  #297 (line in Coconut source)
            if _coconut_match_check_8:  #297 (line in Coconut source)
                mode = _coconut_match_set_name_mode  #297 (line in Coconut source)
                e = _coconut_match_set_name_e  #297 (line in Coconut source)

                return _coconut_tail_call_of(overSubExpressions)(_coconut_partial(_special, mode), e)  #297 (line in Coconut source)



        if _coconut_match_check_8 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _special:', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




def _not_a_number(x: float) -> Expr:  #300 (line in Coconut source)
    raise CompileError(DoubleLit(x), "JSON doesn't have NaN or infinite numbers")  #301 (line in Coconut source)


# From text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_not_a_number)  #300 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def codeToValue(  #307 (line in Coconut source)
    code: str,  #308 (line in Coconut source)
    conversion: Conversion=defaultConversion,  #309 (line in Coconut source)
    mode: SpecialDoubleMode=ForbidWithinJSON(),  #310 (line in Coconut source)
    path: _coconut.typing.Optional[str]=None,  #311 (line in Coconut source)
    ) -> IO[Value]:  #312 (line in Coconut source)
    """
    codeToValue :: Conversion -> SpecialDoubleMode -> Maybe FilePath -> Text -> IO Value
    -- JSON from an expression's text, whose imports are relative to where the
    --  path is, if there is one
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _value(code, conversion, mode, path))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(codeToValue)  #307 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _value(code: str, conversion: Conversion, mode: SpecialDoubleMode, path: _coconut.typing.Optional[str]) -> Value:  #321 (line in Coconut source)
    parsed = throws(exprFromText(("(input)" if path is None else path), code))  #322 (line in Coconut source)
    resolved = unIO(loadRelativeTo(_os.path.dirname(path or "") or ".", parsed))  #323 (line in Coconut source)
    throws(typeOf(resolved))  #324 (line in Coconut source)
    return _coconut_tail_call_of(throws)(dhallToJSON(throws(handleSpecialDoubles(mode, convertToHomogeneousMaps(conversion, resolved)))))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_value)  #321 (line in Coconut source)


__all__ = [  #328 (line in Coconut source)
    "CompileError",  #329 (line in Coconut source)
    "dhallToJSON",  #330 (line in Coconut source)
    "omitNull",  #331 (line in Coconut source)
    "omitEmpty",  #332 (line in Coconut source)
    "Conversion",  #333 (line in Coconut source)
    "NoConversion",  #334 (line in Coconut source)
    "MapConversion",  #335 (line in Coconut source)
    "defaultConversion",  #336 (line in Coconut source)
    "convertToHomogeneousMaps",  #337 (line in Coconut source)
    "SpecialDoubleMode",  #338 (line in Coconut source)
    "UseYAMLEncoding",  #339 (line in Coconut source)
    "ForbidWithinJSON",  #340 (line in Coconut source)
    "ApproximateWithinJSON",  #341 (line in Coconut source)
    "handleSpecialDoubles",  #342 (line in Coconut source)
    "codeToValue"]  #343 (line in Coconut source)
