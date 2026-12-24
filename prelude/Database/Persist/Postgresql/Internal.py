#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x309fe5c7

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Database/Persist/Postgresql/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Persist.Postgresql.Internal: how Database.Persist.Postgresql reads
and writes values, and what makes a table be as its entity says.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from fractions import Fraction as _Fraction  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.ok import Errors  #12 (line in Coconut source)
from prelude.base.ok import Ok  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import either  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Control.Monad import mapM  #24 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #25 (line in Coconut source)
from prelude.Data.Time import UTCTime  #25 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #26 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #33 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistArray  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistBool  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistByteString  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDay  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistDouble  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistInt64  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistList  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistLiteral  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistMap  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistNull  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistRational  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistText  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistTimeOfDay  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistUTCTime  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import PersistValue  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBlob  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlBool  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDay  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlDayTime  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt32  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlInt64  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlNumeric  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlOther  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlReal  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlString  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlTime  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import SqlType  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import fromPersistValueError  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import persistParser  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import sqlType  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistJSON  #34 (line in Coconut source)
from prelude.Database.Persist.PersistValue import toPersistValue  #34 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import CautiousMigration  #68 (line in Coconut source)
from prelude.Database.Persist.SqlBackend import Row  #68 (line in Coconut source)
from prelude.Database.Persist.Types import Cascade  #69 (line in Coconut source)
from prelude.Database.Persist.Types import CascadeAction  #69 (line in Coconut source)
from prelude.Database.Persist.Types import EntityDef  #69 (line in Coconut source)
from prelude.Database.Persist.Types import FieldDef  #69 (line in Coconut source)
from prelude.Database.Persist.Types import Restrict  #69 (line in Coconut source)
from prelude.Database.Persist.Types import SetDefault  #69 (line in Coconut source)
from prelude.Database.Persist.Types import SetNull  #69 (line in Coconut source)
from prelude.Database.Persist.Types import entityDef  #69 (line in Coconut source)
from prelude.Database.Persist.Types import getEntityKeyFields  #69 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Oid  #80 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple import Connection  #81 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple import query  #81 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Conversion  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import Field  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import FieldParser  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import fromField  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import pgArrayFieldParser  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.FromField import typeInfo  #82 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Action  #90 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Many  #90 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Plain  #90 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import nominalDiffTimeToBuilder  #91 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import parseCalendarDiffTime  #91 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.ToField import toField  #95 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.TypeInfo import Array  #96 (line in Coconut source)
import prelude.Database.PostgreSQL.Simple.TypeInfo.Static as _TI  #97 (line in Coconut source)
import prelude.Database.PostgreSQL.LibPQ as _PQ  #98 (line in Coconut source)


# Values:


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def toParameter(x: PersistValue) -> Action:  #104 (line in Coconut source)
        """
    -- (Haskell's instance ToField P) what a value is in a query. Lists and maps
    --  are JSON
    """  #104 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, PersistLiteral, 'PersistLiteral', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(PersistNull, _coconut.typing.cast(PersistNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #110 (line in Coconut source)
            return Plain(b"null")  #110 (line in Coconut source)
        if _coconut.isinstance(x, PersistLiteral):  #111 (line in Coconut source)
            sql = _coconut.fields_of(PersistLiteral)(x)[0]  #111 (line in Coconut source)
            return Plain(sql.encode())  #111 (line in Coconut source)
        if _coconut.isinstance(x, PersistRational):  #112 (line in Coconut source)
            _coconut_case_x_0 = _coconut.fields_of(PersistRational)(x)[0]  #112 (line in Coconut source)
            return Plain(_decimal(_coconut_case_x_0))  #112 (line in Coconut source)
        if _coconut.isinstance(x, PersistArray) and _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(PersistArray)(x)[0]  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #113 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #113 (line in Coconut source)
            return Plain(b"'{}'")  #113 (line in Coconut source)
        if _coconut.isinstance(x, PersistArray):  #114 (line in Coconut source)
            xs = _coconut.fields_of(PersistArray)(x)[0]  #114 (line in Coconut source)
            elements = flatten(((Plain(b","), toParameter(x)) for x in xs))  #115 (line in Coconut source)
            return Many([Plain(b"ARRAY["), *_coconut_iter_getitem(elements, _coconut.slice(1, None)), Plain(b"]")])  #116 (line in Coconut source)
        if _coconut.bool():  #117 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #117 (line in Coconut source)
            return toField(toPersistJSON(_coconut_case_x_1))  #117 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #118 (line in Coconut source)
        return toField(T.cast(T.Any, _coconut_case_x_2)[0])  #118 (line in Coconut source)


# (as many digits as sqlType gives a Fraction, if it doesn't come out even before that)
else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'PersistValue', "return": 'Action'})  #108 (line in Coconut source)
    def toParameter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    -- (Haskell's instance ToField P) what a value is in a query. Lists and maps
    --  are JSON
    """  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PersistNull):  #110 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(b"null")  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, PersistLiteral):  #111 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, PersistLiteral, 'PersistLiteral', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_sql = _coconut_match_temp_3[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #111 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(sql.encode())  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, PersistRational):  #112 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(_decimal(x))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, PersistArray):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #113 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #113 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_8) == 0):  #113 (line in Coconut source)
                            if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def toParameter:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(b"'{}'")  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #114 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, PersistArray):  #114 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #114 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #114 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #114 (line in Coconut source)

                elements = flatten(((Plain(b","), toParameter(x)) for x in xs))  #115 (line in Coconut source)
                return _coconut_tail_call_of(Many)([Plain(b"ARRAY["), *_coconut_iter_getitem(elements, _coconut.slice(1, None)), Plain(b"]")])  #116 (line in Coconut source)

        if not _coconut_match_check_0:  #117 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #117 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #117 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #117 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_11, (PersistList, PersistMap)):  #117 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #117 (line in Coconut source)
                    if not _coconut_match_kwargs:  #117 (line in Coconut source)
                        _coconut_match_check_0 = True  #117 (line in Coconut source)
            if _coconut_match_check_0:  #117 (line in Coconut source)
                x = _coconut_match_set_name_x  #117 (line in Coconut source)

                return _coconut_tail_call_of(toField)(toPersistJSON(x))  #117 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #118 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_12  #118 (line in Coconut source)
                if not _coconut_match_kwargs:  #118 (line in Coconut source)
                    _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                x = _coconut_match_set_name_x  #118 (line in Coconut source)

                return _coconut_tail_call_of(toField)(T.cast(T.Any, x)[0])  #118 (line in Coconut source)




        if _coconut_match_check_0 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toParameter:', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




_DIGITS = 20  #122 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def _decimal(x: _Fraction) -> bytes:  #125 (line in Coconut source)
    whole, part = divmod(round(abs(x) * 10**_DIGITS), 10**_DIGITS)  #126 (line in Coconut source)
# (a space keeps -- from being the start of a comment)
    return _coconut_tail_call_of(f"{' -' if x < 0 else ''}{whole}.{part:0{_DIGITS}}".rstrip("0").rstrip(".").encode)()  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decimal)  #125 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #131 (line in Coconut source)

def _from(tp: type[_coconut_typevar_A_0], make: _coconut.typing.Callable[[_coconut_typevar_A_0], PersistValue]) -> FieldParser[PersistValue]:  #131 (line in Coconut source)
    parser = fromField(tp)  #132 (line in Coconut source)
    return lambda f, value: (fmap)(make, parser(f, value))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from)  #131 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _local_time(t: LocalTime) -> PersistValue:  #136 (line in Coconut source)
    return _coconut_tail_call_of(PersistUTCTime)(localTimeToUTC(utc, t))  #136 (line in Coconut source)


#: Haskell's builtinGetters
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_time)  #136 (line in Coconut source)


_PARSERS: dict[Oid, FieldParser[PersistValue]] = {  #140 (line in Coconut source)
    _TI.boolOid: _from(bool, PersistBool),  #141 (line in Coconut source)
    _TI.byteaOid: _from(bytes, PersistByteString), **{  #142 (line in Coconut source)
        oid: _from(int, PersistInt64)  #144 (line in Coconut source)
        for oid in (_TI.int2Oid, _TI.int4Oid, _TI.int8Oid)},  #145 (line in Coconut source)
    **{oid: _from(float, PersistDouble) for oid in (_TI.float4Oid, _TI.float8Oid)}, **{  #147 (line in Coconut source)
        oid: _from(str, PersistText)  #149 (line in Coconut source)
        for oid in (_TI.charOid, _TI.nameOid, _TI.textOid, _TI.bpcharOid, _TI.varcharOid)},  #150 (line in Coconut source)
    _TI.numericOid: _from(_Fraction, PersistRational),  #152 (line in Coconut source)
    _TI.dateOid: _from(Day, PersistDay),  #153 (line in Coconut source)
    _TI.timeOid: _from(TimeOfDay, PersistTimeOfDay),  #154 (line in Coconut source)
    _TI.timestampOid: _from(LocalTime, _local_time),  #155 (line in Coconut source)
    _TI.timestamptzOid: _from(UTCTime, PersistUTCTime),  #156 (line in Coconut source)
    _TI.voidOid: lambda _, _value: Ok(PersistNull())}  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


if TYPE_CHECKING:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    def fromColumn(f: Field, value: Maybe[bytes]) -> Conversion[PersistValue]:  #161 (line in Coconut source)
        """
    -- (Haskell's instance FromField P) a column of a result. Any type that
    --  isn't one of the usual ones is its text, as is JSON
    """  #161 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #161 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(value, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #161 (line in Coconut source)
                pass  #161 (line in Coconut source)
            else:  #161 (line in Coconut source)
                _coconut.match_must_be_total(value)  #161 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(value, _coconut_case_instance_1):  #167 (line in Coconut source)
            return Ok(PersistNull())  #167 (line in Coconut source)
        if f.typeOid in _PARSERS:  #168 (line in Coconut source)
            return _PARSERS[f.typeOid](f, value)  #168 (line in Coconut source)
        if (isinstance)(typeInfo(f), Array):  #169 (line in Coconut source)
            return ((fmap)(lambda xs: PersistArray(tuple(xs.unwrap())),  #171 (line in Coconut source)
                pgArrayFieldParser(fromColumn)(f, value)))  #170 (line in Coconut source)
        if _coconut.isinstance(value, Just):  #173 (line in Coconut source)
            text = _coconut.fields_of(Just)(value)[0]  #173 (line in Coconut source)
            return Ok(PersistText(text.decode("utf-8", "replace")))  #173 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[PersistValue]'})  #165 (line in Coconut source)
    def fromColumn(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #161 (line in Coconut source)
        """
    -- (Haskell's instance FromField P) a column of a result. Any type that
    --  isn't one of the usual ones is its text, as is JSON
    """  #161 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #161 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #161 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #161 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #161 (line in Coconut source)
        if not _coconut_match_check_1:  #167 (line in Coconut source)
            if _coconut_match_args_len == 2:  #167 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #167 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, Nothing):  #167 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
            if _coconut_match_check_1:  #167 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(PersistNull())  #167 (line in Coconut source)

        if not _coconut_match_check_1:  #168 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #168 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #168 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #168 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #168 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_15  #168 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_16  #168 (line in Coconut source)
                if not _coconut_match_kwargs:  #168 (line in Coconut source)
                    _coconut_match_check_1 = True  #168 (line in Coconut source)
            if _coconut_match_check_1:  #168 (line in Coconut source)
                f = _coconut_match_set_name_f  #168 (line in Coconut source)
                value = _coconut_match_set_name_value  #168 (line in Coconut source)
                if f.typeOid in _PARSERS:  #168 (line in Coconut source)

                    return _coconut_tail_call_of(_PARSERS[f.typeOid])(f, value)  #168 (line in Coconut source)
                else:  #168 (line in Coconut source)
                    _coconut_match_check_1 = False  #168 (line in Coconut source)

        if not _coconut_match_check_1:  #169 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #169 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("f" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #169 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("f")  #169 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #169 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_17  #169 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_18  #169 (line in Coconut source)
                if not _coconut_match_kwargs:  #169 (line in Coconut source)
                    _coconut_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_match_check_1:  #169 (line in Coconut source)
                f = _coconut_match_set_name_f  #169 (line in Coconut source)
                value = _coconut_match_set_name_value  #169 (line in Coconut source)
                if (isinstance)(typeInfo(f), Array):  #169 (line in Coconut source)

                    return _coconut_tail_call_of((fmap))(lambda xs: PersistArray(tuple(xs.unwrap())),  #171 (line in Coconut source)
                        pgArrayFieldParser(fromColumn)(f, value))  #170 (line in Coconut source)
                else:  #169 (line in Coconut source)
                    _coconut_match_check_1 = False  #169 (line in Coconut source)

        if not _coconut_match_check_1:  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #173 (line in Coconut source)
            if _coconut_match_args_len == 2:  #173 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Just):  #173 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_20[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                text = _coconut_match_set_name_text  #173 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(PersistText(text.decode("utf-8", "replace")))  #173 (line in Coconut source)



        if _coconut_match_check_1 is False:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromColumn:', _coconut_match_args, _coconut_match_kwargs)  #161 (line in Coconut source)




def convertedRow(fields: _coconut.typing.Sequence[Field], row: _coconut.typing.Sequence[(_coconut.typing.Optional[bytes])]) -> Row:  #176 (line in Coconut source)
    return [_converted(fromColumn(f, nothing if value is None else Just(value)))  #177 (line in Coconut source)
        for f, value in zip(fields, row)]  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convertedRow)  #176 (line in Coconut source)


if TYPE_CHECKING:  #182 (line in Coconut source)
    def _converted(result: Conversion[PersistValue]) -> PersistValue:  #182 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #182 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Ok, 1)[0] or Ok) or _coconut.isinstance(result, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #182 (line in Coconut source)
                pass  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(result)  #182 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
        if _coconut.isinstance(result, Ok):  #184 (line in Coconut source)
            x = _coconut.fields_of(Ok)(result)[0]  #184 (line in Coconut source)
            return x  #184 (line in Coconut source)
        if _coconut.isinstance(result, Errors):  #185 (line in Coconut source)
            errs = _coconut.fields_of(Errors)(result)[0]  #185 (line in Coconut source)
            raise errs[0]  #186 (line in Coconut source)


        raise _coconut.NotImplementedError  #182 (line in Coconut source)
else:  #182 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Conversion[PersistValue]', "return": 'PersistValue'})  #182 (line in Coconut source)
    def _converted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        if not _coconut_match_check_2:  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #184 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Ok):  #184 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return x  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Errors):  #185 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_errs = _coconut_match_temp_24[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                errs = _coconut_match_set_name_errs  #185 (line in Coconut source)

                raise errs[0]  #186 (line in Coconut source)



        if _coconut_match_check_2 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted:', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




def resultFields(conn: Connection, result: _PQ.Result) -> T.List[Field]:  #189 (line in Coconut source)
    return [Field(result, i, Oid(column.typeOid), conn)  #190 (line in Coconut source)
        for i, column in enumerate(result.columns)]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultFields)  #189 (line in Coconut source)


class PgInterval(_coconut.typing.NamedTuple("PgInterval", [("getPgInterval", 'NominalDiffTime')])):  #195 (line in Coconut source)
    """
    newtype PgInterval = PgInterval { getPgInterval :: NominalDiffTime }
    -- a length of time in an INTERVAL column
    """  #199 (line in Coconut source)

    __slots__ = ()  #195 (line in Coconut source)
    _coconut_is_data = True  #195 (line in Coconut source)
    __match_args__ = ('getPgInterval',)  #195 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #195 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #195 (line in Coconut source)
    def __eq__(self, other):  #195 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #195 (line in Coconut source)
    if not TYPE_CHECKING:  #195 (line in Coconut source)
        getPgInterval: NominalDiffTime  #195 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #195 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #195 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #195 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #195 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #195 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPgInterval,) = _coconut.data_field_getters(1)  #195 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #195 (line in Coconut source)

    @_coconut_tco  #201 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #201 (line in Coconut source)
        return _coconut_tail_call_of(PersistText)(nominalDiffTimeToBuilder(self.getPgInterval).decode())  #202 (line in Coconut source)


    @staticmethod  #204 (line in Coconut source)
    @_coconut_tco  #205 (line in Coconut source)
    def __fromPersistValue__(value: PersistValue) -> Either[str, PgInterval]:  #205 (line in Coconut source)
        _coconut_case_match_to_0 = value  #206 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #207 (line in Coconut source)
            text = _coconut_sentinel  #207 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PersistText):  #207 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_0, PersistText, 'PersistText', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #207 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_25[0]  #207 (line in Coconut source)
                _coconut_case_match_check_0 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_0:  #207 (line in Coconut source)
            text = _coconut_match_set_name_text  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
            return _coconut_tail_call_of(parseCalendarDiffTime(text.encode()).__bind__)(_interval)  #207 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            try: assert not _coconut.isinstance(value, _coconut.unhandled_data_type(PersistText, 1)[0] or PersistText)  #208 (line in Coconut source)
            finally: pass  #208 (line in Coconut source)
        return _coconut_tail_call_of(Left)(fromPersistValueError("PgInterval", "interval", value))  #208 (line in Coconut source)


    @staticmethod  #210 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def __sqlType__() -> SqlType:  #211 (line in Coconut source)
        return _coconut_tail_call_of(SqlOther)("INTERVAL")  #211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPgInterval',))  #211 (line in Coconut source)

if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _interval(t: CalendarDiffTime) -> Either[str, PgInterval]:  #214 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
        if _coconut.isinstance(t, CalendarDiffTime) and _coconut.bool():  #216 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(CalendarDiffTime)(t)[0]  #216 (line in Coconut source)
            assert _coconut_case_item_1 == 0  #216 (line in Coconut source)
            time = _coconut.fields_of(CalendarDiffTime)(t)[1]  #216 (line in Coconut source)
            return Right(PgInterval(time))  #216 (line in Coconut source)
        return Left(f"an interval with months isn't a length of time: {t}")  #217 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'CalendarDiffTime', "return": 'Either[str, PgInterval]'})  #215 (line in Coconut source)
    def _interval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_3:  #216 (line in Coconut source)
            if _coconut_match_args_len == 1:  #216 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #216 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, CalendarDiffTime):  #216 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] == 0):  #216 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_27[1]  #216 (line in Coconut source)
                        if not _coconut_match_kwargs:  #216 (line in Coconut source)
                            _coconut_match_check_3 = True  #216 (line in Coconut source)
            if _coconut_match_check_3:  #216 (line in Coconut source)
                time = _coconut_match_set_name_time  #216 (line in Coconut source)

                return _coconut_tail_call_of(Right)(PgInterval(time))  #216 (line in Coconut source)

        if not _coconut_match_check_3:  #217 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #217 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_28  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_3 = True  #217 (line in Coconut source)
            if _coconut_match_check_3:  #217 (line in Coconut source)
                t = _coconut_match_set_name_t  #217 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"an interval with months isn't a length of time: {t}")  #217 (line in Coconut source)



        if _coconut_match_check_3 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interval:', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #220 (line in Coconut source)
if TYPE_CHECKING:  #220 (line in Coconut source)
    class _coconut_data_fields_PostgresArray(_coconut.typing.Tuple['T.List[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #220 (line in Coconut source)
        __match_args__ = ('getPostgresArray',)  #220 (line in Coconut source)
        def __new__(cls, getPostgresArray: 'T.List[_coconut_typevar_A_1]'):  #220 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #220 (line in Coconut source)
        @_coconut.property  #220 (line in Coconut source)
        def getPostgresArray(self) -> 'T.List[_coconut_typevar_A_1]':  #220 (line in Coconut source)
            raise _coconut.NotImplementedError()  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    class _coconut_data_fields_PostgresArray(_coconut.typing.NamedTuple("PostgresArray", [("getPostgresArray", 'T.List[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #220 (line in Coconut source)
        __slots__ = ()  #220 (line in Coconut source)
class PostgresArray(_coconut_data_fields_PostgresArray[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #220 (line in Coconut source)
    """
    newtype PostgresArray a = PostgresArray [a]
    -- one of PostgreSQL's arrays, where a list is JSON
    """  #224 (line in Coconut source)

    __slots__ = ()  #220 (line in Coconut source)
    _coconut_is_data = True  #220 (line in Coconut source)
    __match_args__ = ('getPostgresArray',)  #220 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #220 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #220 (line in Coconut source)
    def __eq__(self, other):  #220 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #220 (line in Coconut source)
    def __hash__(self):  #220 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #220 (line in Coconut source)
    if not TYPE_CHECKING:  #220 (line in Coconut source)
        getPostgresArray: T.List[_coconut_typevar_A_1]  #220 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #220 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #220 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #220 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #220 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #220 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPostgresArray,) = _coconut.data_field_getters(1)  #220 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #220 (line in Coconut source)

    @_coconut_tco  #226 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #226 (line in Coconut source)
        return _coconut_tail_call_of(PersistArray)(tuple(map(toPersistValue, self.getPostgresArray)))  #227 (line in Coconut source)


    @staticmethod  #229 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def __fromPersistValue__(  #230 (line in Coconut source)
        value: PersistValue,  #231 (line in Coconut source)
        tp: T.Any=T.Any  #232 (line in Coconut source)
        ) -> Either[str, PostgresArray[T.Any]]:  #233 (line in Coconut source)
        _coconut_case_match_to_1 = value  #234 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut_sentinel  #235 (line in Coconut source)
            xs = _coconut_sentinel  #235 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, PersistArray):  #235 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #235 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #235 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_29[0]  #235 (line in Coconut source)
                _coconut_case_match_check_1 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_1:  #235 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #235 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #235 (line in Coconut source)
            return _coconut_tail_call_of(either)(Left, _coconut_base_compose(PostgresArray, (Right, 0, False)), mapM(persistParser(tp), list(xs)))  #235 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            try: assert not _coconut.isinstance(value, _coconut.unhandled_data_type(PersistArray, 1)[0] or PersistArray)  #236 (line in Coconut source)
            finally: pass  #236 (line in Coconut source)
        return _coconut_tail_call_of(Left)(fromPersistValueError("PostgresArray", "array", value))  #236 (line in Coconut source)


    @staticmethod  #238 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def __sqlType__(tp: T.Any=str) -> SqlType:  #239 (line in Coconut source)
        return _coconut_tail_call_of(SqlOther)(showSqlType(sqlType(tp)) + "[]")  #240 (line in Coconut source)


# SQL:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPostgresArray',))  #240 (line in Coconut source)

def escape(name: str) -> str:  #246 (line in Coconut source)
    """
    escape :: Text -> Text
    -- a name, in quotes
    """  #250 (line in Coconut source)
    return '"' + name.replace('"', '""') + '"'  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escape)  #246 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    def showSqlType(tp: SqlType) -> str:  #254 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #254 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SqlInt32, 'SqlInt32', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SqlInt64, 'SqlInt64', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SqlString, _coconut.typing.cast(SqlString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #259 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #259 (line in Coconut source)
            return "VARCHAR"  #259 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SqlInt32, _coconut.typing.cast(SqlInt32, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #260 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #260 (line in Coconut source)
            return "INT4"  #260 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SqlInt64, _coconut.typing.cast(SqlInt64, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #261 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #261 (line in Coconut source)
            return "INT8"  #261 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SqlReal, _coconut.typing.cast(SqlReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #262 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #262 (line in Coconut source)
            return "DOUBLE PRECISION"  #262 (line in Coconut source)
        if _coconut.isinstance(tp, SqlNumeric):  #263 (line in Coconut source)
            precision = _coconut.fields_of(SqlNumeric)(tp)[0]  #263 (line in Coconut source)
            scale = _coconut.fields_of(SqlNumeric)(tp)[1]  #263 (line in Coconut source)
            return f"NUMERIC({precision},{scale})"  #263 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SqlDay, _coconut.typing.cast(SqlDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #264 (line in Coconut source)
            return "DATE"  #264 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SqlTime, _coconut.typing.cast(SqlTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #265 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_7):  #265 (line in Coconut source)
            return "TIME"  #265 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(SqlDayTime, _coconut.typing.cast(SqlDayTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #266 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_8):  #266 (line in Coconut source)
            return "TIMESTAMP WITH TIME ZONE"  #266 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(SqlBlob, _coconut.typing.cast(SqlBlob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #267 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_9):  #267 (line in Coconut source)
            return "BYTEA"  #267 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(SqlBool, _coconut.typing.cast(SqlBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_10):  #268 (line in Coconut source)
            return "BOOLEAN"  #268 (line in Coconut source)
        if _coconut.isinstance(tp, SqlOther):  #269 (line in Coconut source)
            name = _coconut.fields_of(SqlOther)(tp)[0]  #269 (line in Coconut source)
            return name  #269 (line in Coconut source)
        return str(tp)  #270 (line in Coconut source)


# Migrations:


else:  #254 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'SqlType', "return": 'str'})  #254 (line in Coconut source)
    def showSqlType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #254 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        if not _coconut_match_check_4:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SqlString):  #259 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_4 = True  #259 (line in Coconut source)
            if _coconut_match_check_4:  #259 (line in Coconut source)

                return "VARCHAR"  #259 (line in Coconut source)

        if not _coconut_match_check_4:  #260 (line in Coconut source)
            if _coconut_match_args_len == 1:  #260 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SqlInt32):  #260 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, SqlInt32, 'SqlInt32', 0)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_4 = True  #260 (line in Coconut source)
            if _coconut_match_check_4:  #260 (line in Coconut source)

                return "INT4"  #260 (line in Coconut source)

        if not _coconut_match_check_4:  #261 (line in Coconut source)
            if _coconut_match_args_len == 1:  #261 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, SqlInt64):  #261 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, SqlInt64, 'SqlInt64', 0)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_4 = True  #261 (line in Coconut source)
            if _coconut_match_check_4:  #261 (line in Coconut source)

                return "INT8"  #261 (line in Coconut source)

        if not _coconut_match_check_4:  #262 (line in Coconut source)
            if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #262 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SqlReal):  #262 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #262 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #262 (line in Coconut source)
                        if not _coconut_match_kwargs:  #262 (line in Coconut source)
                            _coconut_match_check_4 = True  #262 (line in Coconut source)
            if _coconut_match_check_4:  #262 (line in Coconut source)

                return "DOUBLE PRECISION"  #262 (line in Coconut source)

        if not _coconut_match_check_4:  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, SqlNumeric):  #263 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_precision = _coconut_match_temp_39[0]  #263 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_39[1]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_4 = True  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)
                precision = _coconut_match_set_name_precision  #263 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #263 (line in Coconut source)

                return f"NUMERIC({precision},{scale})"  #263 (line in Coconut source)

        if not _coconut_match_check_4:  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, SqlDay):  #264 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_4 = True  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)

                return "DATE"  #264 (line in Coconut source)

        if not _coconut_match_check_4:  #265 (line in Coconut source)
            if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, SqlTime):  #265 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_4 = True  #265 (line in Coconut source)
            if _coconut_match_check_4:  #265 (line in Coconut source)

                return "TIME"  #265 (line in Coconut source)

        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, SqlDayTime):  #266 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)

                return "TIMESTAMP WITH TIME ZONE"  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, SqlBlob):  #267 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_4 = True  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)

                return "BYTEA"  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, SqlBool):  #268 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)

                return "BOOLEAN"  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, SqlOther):  #269 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_51[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)
                name = _coconut_match_set_name_name  #269 (line in Coconut source)

                return name  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #270 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_52  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_4 = True  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #270 (line in Coconut source)

                return str(tp)  #270 (line in Coconut source)






        if _coconut_match_check_4 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlType:', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




class ColumnReference(_coconut.typing.NamedTuple("ColumnReference", [("crTableName", 'str'), ("crConstraintName", 'str'), ("crColumns", 'str'), ("crOnDelete", 'str'), ("crOnUpdate", 'str')])):  #276 (line in Coconut source)
    """
    data ColumnReference
      = ColumnReference { crTableName :: EntityNameDB, crConstraintName :: ConstraintNameDB, crFieldCascade :: FieldCascade }
    -- a foreign key, whose actions are PostgreSQL's letters for them
    """  #287 (line in Coconut source)


    __slots__ = ()  #276 (line in Coconut source)
    _coconut_is_data = True  #276 (line in Coconut source)
    __match_args__ = ('crTableName', 'crConstraintName', 'crColumns', 'crOnDelete', 'crOnUpdate')  #276 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #276 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #276 (line in Coconut source)
    def __eq__(self, other):  #276 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #276 (line in Coconut source)
    def __hash__(self):  #276 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #276 (line in Coconut source)
    if not TYPE_CHECKING:  #276 (line in Coconut source)
        crTableName: str  #276 (line in Coconut source)
        crConstraintName: str  #276 (line in Coconut source)
        crColumns: str  #276 (line in Coconut source)
        crOnDelete: str  #276 (line in Coconut source)
        crOnUpdate: str  #276 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #276 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #276 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #276 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #276 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #276 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (crTableName, crConstraintName, crColumns, crOnDelete, crOnUpdate,) = _coconut.data_field_getters(5)  #276 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #276 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('crTableName', 'crConstraintName', 'crColumns', 'crOnDelete', 'crOnUpdate'))  #276 (line in Coconut source)

class Column(_coconut.typing.NamedTuple("Column", [("cName", 'str'), ("cNull", 'bool'), ("cSqlType", 'str'), ("cDefault", 'Maybe[str]'), ("cReference", 'Maybe[ColumnReference]')])):  #290 (line in Coconut source)
    """
    data Column
    -- one of a table's, either as it is or as it should be
    """  #300 (line in Coconut source)


    __slots__ = ()  #290 (line in Coconut source)
    _coconut_is_data = True  #290 (line in Coconut source)
    __match_args__ = ('cName', 'cNull', 'cSqlType', 'cDefault', 'cReference')  #290 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #290 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #290 (line in Coconut source)
    def __eq__(self, other):  #290 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #290 (line in Coconut source)
    def __hash__(self):  #290 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #290 (line in Coconut source)
    if not TYPE_CHECKING:  #290 (line in Coconut source)
        cName: str  #290 (line in Coconut source)
        cNull: bool  #290 (line in Coconut source)
        cSqlType: str  #290 (line in Coconut source)
        cDefault: Maybe[str]  #290 (line in Coconut source)
        cReference: Maybe[ColumnReference]  #290 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #290 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #290 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #290 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #290 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #290 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cName, cNull, cSqlType, cDefault, cReference,) = _coconut.data_field_getters(5)  #290 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #290 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cName', 'cNull', 'cSqlType', 'cDefault', 'cReference'))  #290 (line in Coconut source)

_ACTIONS: dict[str, str] = {  #303 (line in Coconut source)
    "c": "CASCADE", "r": "RESTRICT", "n": "SET NULL", "d": "SET DEFAULT"}  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    def _action_letter(action: Maybe[CascadeAction]) -> str:  #308 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #308 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #308 (line in Coconut source)
                pass  #308 (line in Coconut source)
            elif _coconut.isinstance(action, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #308 (line in Coconut source)
                _coconut.match_unhandled(action)  #308 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Just)(action)[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Cascade, 0)[0] or Cascade) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Restrict, 0)[0] or Restrict) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetNull, 0)[0] or SetNull) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetDefault, 0)[0] or SetDefault):  #308 (line in Coconut source)
                    pass  #308 (line in Coconut source)
                else:  #308 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                _coconut.match_must_be_total(action)  #308 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #312 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #310 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_11):  #310 (line in Coconut source)
            return "a"  #310 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Cascade, _coconut.typing.cast(Cascade, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #311 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #311 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(Just)(action)[0]  #311 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_12)  #311 (line in Coconut source)
            return "c"  #311 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Restrict, _coconut.typing.cast(Restrict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #312 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #312 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Just)(action)[0]  #312 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_13)  #312 (line in Coconut source)
            return "r"  #312 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(SetNull, _coconut.typing.cast(SetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #313 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #313 (line in Coconut source)
            _coconut_case_item_4 = _coconut.fields_of(Just)(action)[0]  #313 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_14)  #313 (line in Coconut source)
            return "n"  #313 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(SetDefault, _coconut.typing.cast(SetDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #314 (line in Coconut source)
            _coconut_case_item_5 = _coconut.fields_of(Just)(action)[0]  #314 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_15)  #314 (line in Coconut source)
            return "d"  #314 (line in Coconut source)


#: maximumIdentifierLength :: Int
#: -- PostgreSQL leaves out the rest of a longer name
        raise _coconut.NotImplementedError  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    @_coconut_match_params('1 action', {"action": 'Maybe[CascadeAction]', "return": 'str'})  #308 (line in Coconut source)
    def _action_letter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if not _coconut_match_check_5:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, Nothing):  #310 (line in Coconut source)
                    _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_54 is not None:  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_5 = True  #310 (line in Coconut source)
            if _coconut_match_check_5:  #310 (line in Coconut source)

                return "a"  #310 (line in Coconut source)

        if not _coconut_match_check_5:  #311 (line in Coconut source)
            if _coconut_match_args_len == 1:  #311 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, Just):  #311 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_fields(_coconut_match_temp_55, Just, 'Just', 1)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_56 is not None:  #311 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_56[0]  #311 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_57, Cascade):  #311 (line in Coconut source)
                            _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                            if _coconut_match_temp_58 is not None:  #311 (line in Coconut source)
                                if not _coconut_match_kwargs:  #311 (line in Coconut source)
                                    _coconut_match_check_5 = True  #311 (line in Coconut source)
            if _coconut_match_check_5:  #311 (line in Coconut source)

                return "c"  #311 (line in Coconut source)

        if not _coconut_match_check_5:  #312 (line in Coconut source)
            if not TYPE_CHECKING:  #312 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Just)) if _coconut_match_args_len == 1 else False  #312 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #312 (line in Coconut source)
                if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #312 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_59, Just):  #312 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Just, 'Just', 1)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #312 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[0]  #312 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_61, Restrict):  #312 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #312 (line in Coconut source)
                                if _coconut_match_temp_62 is not None:  #312 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #312 (line in Coconut source)
                                        _coconut_match_check_5 = True  #312 (line in Coconut source)
                if _coconut_match_check_5:  #312 (line in Coconut source)

                    return "r"  #312 (line in Coconut source)

        if not _coconut_match_check_5:  #313 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #313 (line in Coconut source)
                if _coconut_match_args_len == 1:  #313 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #313 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_63, Just):  #313 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Just, 'Just', 1)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #313 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_temp_64[0]  #313 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_65, SetNull):  #313 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #313 (line in Coconut source)
                                if _coconut_match_temp_66 is not None:  #313 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #313 (line in Coconut source)
                                        _coconut_match_check_5 = True  #313 (line in Coconut source)
                if _coconut_match_check_5:  #313 (line in Coconut source)

                    return "n"  #313 (line in Coconut source)

        if not _coconut_match_check_5:  #314 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #314 (line in Coconut source)
                if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #314 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_67, Just):  #314 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Just, 'Just', 1)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #314 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_68[0]  #314 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_69, SetDefault):  #314 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                                if _coconut_match_temp_70 is not None:  #314 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #314 (line in Coconut source)
                                        _coconut_match_check_5 = True  #314 (line in Coconut source)
                if _coconut_match_check_5:  #314 (line in Coconut source)

                    return "d"  #314 (line in Coconut source)





        if _coconut_match_check_5 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _action_letter:', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




maximumIdentifierLength = 63  #319 (line in Coconut source)


def refName(table: str, column: str) -> str:  #322 (line in Coconut source)
    """
    refName :: EntityNameDB -> FieldNameDB -> ConstraintNameDB
    -- a foreign key's name, with less of the longer of the two if it's too long
    """  #326 (line in Coconut source)
    room = maximumIdentifierLength - len("__fkey")  #327 (line in Coconut source)
    half = room // 2  #328 (line in Coconut source)
    of_table = max(half, room - len(column))  #329 (line in Coconut source)
    of_column = max(room - half, room - len(table))  #330 (line in Coconut source)
    return f"{table[:of_table]}_{column[:of_column]}_fkey" if len(table) + len(column) > room else (  #331 (line in Coconut source)
        f"{table}_{column}_fkey")  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refName)  #322 (line in Coconut source)


def _wanted_column(definition: EntityDef, field: FieldDef) -> Column:  #336 (line in Coconut source)
    return Column(  #337 (line in Coconut source)
        field.fieldDB,  #338 (line in Coconut source)
        field.fieldNullable,  #339 (line in Coconut source)
        showSqlType(field.fieldSqlType),  #340 (line in Coconut source)
        field.fieldDefault,  #341 (line in Coconut source)
        (fmap)(_coconut_partial(_reference, definition, field), field.fieldReference))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted_column)  #336 (line in Coconut source)


def _reference(definition: EntityDef, field: FieldDef, entity: type) -> ColumnReference:  #346 (line in Coconut source)
    referred = entityDef(entity)  #347 (line in Coconut source)
    return ColumnReference(  #348 (line in Coconut source)
        referred.entityDB,  #349 (line in Coconut source)
        refName(definition.entityDB, field.fieldDB),  #350 (line in Coconut source)
        _names((key.fieldDB for key in getEntityKeyFields(referred))),  #351 (line in Coconut source)
        _action_letter(field.fieldOnDelete),  #352 (line in Coconut source)
        _action_letter(field.fieldOnUpdate))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #346 (line in Coconut source)


def _names(names: _coconut.typing.Iterable[str]) -> str:  #357 (line in Coconut source)
    return ",".join(map(escape, names))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #357 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _default(default: Maybe[str]) -> str:  #360 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("", (_coconut_left_section(_coconut.operator.add, " DEFAULT ")), default)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #360 (line in Coconut source)


def _column_sql(column: Column) -> str:  #363 (line in Coconut source)
    null = "NULL" if column.cNull else "NOT NULL"  #364 (line in Coconut source)
    return f"{escape(column.cName)} {column.cSqlType} {null}{_default(column.cDefault)}"  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_sql)  #363 (line in Coconut source)


def _add_reference(table: str, column: Column) -> CautiousMigration:  #368 (line in Coconut source)
    return [(  #371 (line in Coconut source)
            False,  #370 (line in Coconut source)
            f"{_alter(table)} ADD CONSTRAINT {escape(found.crConstraintName)} FOREIGN KEY({escape(column.cName)}) "  #371 (line in Coconut source)
            + f"REFERENCES {escape(found.crTableName)}({found.crColumns})"  #372 (line in Coconut source)
            + _action_sql("DELETE", found.crOnDelete)  #373 (line in Coconut source)
            + _action_sql("UPDATE", found.crOnUpdate))  #374 (line in Coconut source)
        for found in column.cReference]  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_reference)  #368 (line in Coconut source)


def _action_sql(event: str, letter: str) -> str:  #380 (line in Coconut source)
    return f" ON {event} {_ACTIONS[letter]}" if letter in _ACTIONS else ""  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_action_sql)  #380 (line in Coconut source)


def _alter(table: str) -> str:  #384 (line in Coconut source)
    return f"ALTER TABLE {escape(table)}"  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alter)  #384 (line in Coconut source)


def _add_unique(table: str, name: str, columns: _coconut.typing.Iterable[str]) -> (_coconut.typing.Tuple[bool, str]):  #387 (line in Coconut source)
    return (False, f"{_alter(table)} ADD CONSTRAINT {escape(name)} UNIQUE({_names(columns)})")  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_unique)  #387 (line in Coconut source)


def _uniques(definition: EntityDef) -> T.List[(_coconut.typing.Tuple[str, T.List[str]])]:  #391 (line in Coconut source)
    return [(found.uniqueDBName, [name for _, name in found.uniqueFields])  #392 (line in Coconut source)
        for found in definition.entityUniques]  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniques)  #391 (line in Coconut source)


def creation(definition: EntityDef) -> CautiousMigration:  #397 (line in Coconut source)
    """
    -- what makes a table that isn't there: first the table, then the keys that
    --  it refers to others with, since those might not be there yet
    """  #401 (line in Coconut source)
    columns = [_wanted_column(definition, field) for field in definition.entityFields]  #402 (line in Coconut source)
    rows = ",".join(map(_column_sql, columns))  #403 (line in Coconut source)
    table = definition.entityDB  #404 (line in Coconut source)
    _coconut_case_match_to_2 = definition.entityId  #405 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #406 (line in Coconut source)
    if TYPE_CHECKING:  #406 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #406 (line in Coconut source)
        _coconut_match_set_name_field = _coconut_sentinel  #406 (line in Coconut source)
        field = _coconut_sentinel  #406 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just):  #406 (line in Coconut source)
        _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        if _coconut_match_temp_71 is not None:  #406 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_71[0]  #406 (line in Coconut source)
            _coconut_case_match_check_2 = True  #406 (line in Coconut source)
    if _coconut_case_match_check_2:  #406 (line in Coconut source)
        field = _coconut_match_set_name_field  #406 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            try: assert _coconut.isinstance(definition.entityId, Just)  #406 (line in Coconut source)
            finally: pass  #406 (line in Coconut source)
        contents = ",".join([_key_sql(field), *([rows,] if rows else [])])  #406 (line in Coconut source)
    else:  #407 (line in Coconut source)
        if TYPE_CHECKING:  #407 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #407 (line in Coconut source)
            try: assert not _coconut.isinstance(definition.entityId, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #407 (line in Coconut source)
            finally: pass  #407 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing):  #407 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #407 (line in Coconut source)
            if _coconut_match_temp_72 is not None:  #407 (line in Coconut source)
                _coconut_case_match_check_2 = True  #407 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #407 (line in Coconut source)
            if TYPE_CHECKING:  #407 (line in Coconut source)
                try: assert _coconut.isinstance(definition.entityId, Nothing)  #407 (line in Coconut source)
                finally: pass  #407 (line in Coconut source)
            contents = f"{rows},PRIMARY KEY ({_names((key.fieldDB for key in definition.entityPrimary))})"  #407 (line in Coconut source)
        else:  #405 (line in Coconut source)
            if TYPE_CHECKING:  #405 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #405 (line in Coconut source)
                    _coconut.match_already_handled()  #405 (line in Coconut source)
                else:  #405 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #405 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #405 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #405 (line in Coconut source)
                raise _coconut_MatchError('contents = match definition.entityId:', _coconut_case_match_to_2)  #405 (line in Coconut source)

    return [  #408 (line in Coconut source)
        (False, f"CREATe TABLE {escape(table)}({contents})"),  #410 (line in Coconut source)
        *(_add_unique(table, name, names) for name, names in _uniques(definition)),  #411 (line in Coconut source)
        *(step for column in columns for step in _add_reference(table, column))]  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(creation)  #397 (line in Coconut source)


def _key_sql(field: FieldDef) -> str:  #416 (line in Coconut source)
# (whose values are from a sequence, if there's no other default)
    serial = (  #418 (line in Coconut source)
        (isinstance)(field.fieldSqlType, SqlInt64) and  #419 (line in Coconut source)
        (isinstance)(field.fieldDefault, Nothing))  #420 (line in Coconut source)
    tp = "SERIAL8" if serial else showSqlType(field.fieldSqlType)  #422 (line in Coconut source)
    return f"{escape(field.fieldDB)} {tp} PRIMARY KEY{_default(field.fieldDefault)}"  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_sql)  #416 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def migration(conn: Connection, definition: EntityDef) -> IO[CautiousMigration]:  #426 (line in Coconut source)
    """
    -- (Haskell's migrateStructured) what makes a table be as its definition says
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #430 (line in Coconut source)
        lambda: _changes(  #431 (line in Coconut source)
            definition,  #432 (line in Coconut source)
            _columns(conn, definition.entityDB),  #433 (line in Coconut source)
            _existing_uniques(conn, definition.entityDB))  #434 (line in Coconut source)
        if _exists(conn, definition.entityDB)  #436 (line in Coconut source)
        else creation(definition))  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migration)  #426 (line in Coconut source)


def _exists(conn: Connection, table: str) -> bool:  #441 (line in Coconut source)
    return bool(unIO(query(  #442 (line in Coconut source)
        str,  #443 (line in Coconut source)
        conn,  #444 (line in Coconut source)
        "SELECT tablename::text FROM pg_catalog.pg_tables WHERE schemaname=current_schema() AND tablename=?",  #445 (line in Coconut source)
        [table,])))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #441 (line in Coconut source)


if TYPE_CHECKING:  #450 (line in Coconut source)
    _ColumnRow = _coconut.TypeAliasType("_ColumnRow", '(_coconut.typing.Tuple[str, bool, str, _coconut.typing.Optional[str], _coconut.typing.Optional[int], _coconut.typing.Optional[int], _coconut.typing.Optional[int]])')  # type: _coconut.typing.TypeAlias  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    _ColumnRow = _coconut_type_alias('_ColumnRow', '(_coconut.typing.Tuple[str, bool, str, _coconut.typing.Optional[str], _coconut.typing.Optional[int], _coconut.typing.Optional[int], _coconut.typing.Optional[int]])', _coconut.globals())  #450 (line in Coconut source)



def _columns(conn: Connection, table: str) -> T.List[Column]:  #453 (line in Coconut source)
    """The columns that a table has, with their foreign keys."""  #454 (line in Coconut source)
    _coconut_where_references_0 = _references(conn, table)  #472 (line in Coconut source)


    return [  #455 (line in Coconut source)
        Column(  #456 (line in Coconut source)
            name,  #457 (line in Coconut source)
            null,  #458 (line in Coconut source)
            _type_name(tp, length, precision, scale),  #459 (line in Coconut source)
            nothing if default is None else Just(_without_casts(default)),  #460 (line in Coconut source)
            _coconut_where_references_0.get(name, nothing))  #461 (line in Coconut source)
        for name, null, tp, default, length, precision, scale in unIO(query(  #463 (line in Coconut source)
            _ColumnRow,  #464 (line in Coconut source)
            conn,  #465 (line in Coconut source)
            "SELECT column_name::text, is_nullable = 'YES', COALESCE(domain_name, udt_name)::text, column_default::text, "  #466 (line in Coconut source)
            + "character_maximum_length::int, numeric_precision::int, numeric_scale::int FROM information_schema.columns "  #467 (line in Coconut source)
            + "WHERE table_schema=current_schema() AND table_name=? ORDER BY ordinal_position",  #468 (line in Coconut source)
            [table,]))]  #469 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #453 (line in Coconut source)


def _type_name(tp: str, length: _coconut.typing.Optional[int], precision: _coconut.typing.Optional[int], scale: _coconut.typing.Optional[int]) -> str:  #475 (line in Coconut source)
    return (f"{tp}({length})" if length is not None else  #476 (line in Coconut source)
        f"numeric({precision},{scale})" if tp == "numeric" and precision is not None else  #477 (line in Coconut source)
        tp[1:] + "[]" if tp.startswith("_") else tp)  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #475 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def _without_casts(default: str) -> str:  #482 (line in Coconut source)
    """A default as it was given, more or less: 'a' is 'a'::character varying."""  #483 (line in Coconut source)
    return _coconut_tail_call_of(default.removesuffix("::character varying").removesuffix)("::text")  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_casts)  #482 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    _ReferenceRow = _coconut.TypeAliasType("_ReferenceRow", '(_coconut.typing.Tuple[str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #487 (line in Coconut source)
else:  #487 (line in Coconut source)
    _ReferenceRow = _coconut_type_alias('_ReferenceRow', '(_coconut.typing.Tuple[str, str, str, str, str, str])', _coconut.globals())  #487 (line in Coconut source)



def _references(conn: Connection, table: str) -> T.Mapping[str, Maybe[ColumnReference]]:  #490 (line in Coconut source)
    """The foreign keys that a migration made, by their columns."""  #491 (line in Coconut source)
    return {  #492 (line in Coconut source)
        column: Just(ColumnReference(referred, name, escape(key), on_delete, on_update))  #493 (line in Coconut source)
        for column, name, referred, key, on_delete, on_update in unIO(query(  #494 (line in Coconut source)
            _ReferenceRow,  #495 (line in Coconut source)
            conn,  #496 (line in Coconut source)
            "SELECT a.attname::text, c.conname::text, t.relname::text, k.attname::text, c.confdeltype::text, c.confupdtype::text "  #497 (line in Coconut source)
            + "FROM pg_constraint c JOIN pg_class s ON s.oid = c.conrelid JOIN pg_class t ON t.oid = c.confrelid "  #498 (line in Coconut source)
            + "JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = c.conkey[1] "  #499 (line in Coconut source)
            + "JOIN pg_attribute k ON k.attrelid = c.confrelid AND k.attnum = c.confkey[1] "  #500 (line in Coconut source)
            + "JOIN pg_namespace n ON n.oid = s.relnamespace "  #501 (line in Coconut source)
            + "WHERE c.contype = 'f' AND array_length(c.conkey, 1) = 1 AND n.nspname = current_schema() AND s.relname = ?",  #502 (line in Coconut source)
            [table,]))  #503 (line in Coconut source)
        if name == refName(table, column)}  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_references)  #490 (line in Coconut source)


if TYPE_CHECKING:  #509 (line in Coconut source)
    _UniqueRow = _coconut.TypeAliasType("_UniqueRow", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #509 (line in Coconut source)
else:  #509 (line in Coconut source)
    _UniqueRow = _coconut_type_alias('_UniqueRow', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #509 (line in Coconut source)



def _existing_uniques(conn: Connection, table: str) -> T.Mapping[str, T.List[str]]:  #512 (line in Coconut source)
    return (collectby)(_coconut.operator.itemgetter((0)), unIO(query(  #513 (line in Coconut source)
        _UniqueRow,  #514 (line in Coconut source)
        conn,  #515 (line in Coconut source)
        "SELECT c.conname::text, a.attname::text FROM pg_constraint c JOIN pg_class s ON s.oid = c.conrelid "  #516 (line in Coconut source)
        + "JOIN pg_namespace n ON n.oid = s.relnamespace "  #517 (line in Coconut source)
        + "JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = ANY (c.conkey) "  #518 (line in Coconut source)
        + "WHERE c.contype = 'u' AND n.nspname = current_schema() AND s.relname = ?",  #519 (line in Coconut source)
        [table,]))  #520 (line in Coconut source)
        , value_func=_coconut.operator.itemgetter((1)))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_existing_uniques)  #512 (line in Coconut source)


def _changes(  #524 (line in Coconut source)
    definition: EntityDef,  #525 (line in Coconut source)
    old: T.List[Column],  #526 (line in Coconut source)
    old_uniques: T.Mapping[str, T.List[str]]  #527 (line in Coconut source)
    ) -> CautiousMigration:  #528 (line in Coconut source)
    table = definition.entityDB  #529 (line in Coconut source)
    before = {column.cName: column for column in old}  #530 (line in Coconut source)
    keys = [_wanted_column(definition, field) for field in definition.entityId]  #531 (line in Coconut source)
    wanted = [_wanted_column(definition, field) for field in definition.entityFields]  #532 (line in Coconut source)
    names = {column.cName for column in keys + wanted}  #533 (line in Coconut source)
    uniques = dict(_uniques(definition))  #534 (line in Coconut source)
    return [*(  #535 (line in Coconut source)
            step  #537 (line in Coconut source)
            for key in keys  #538 (line in Coconut source)
            if key.cName in before  #539 (line in Coconut source)
            for step in _alterations(table, key, before[key.cName])), *(  #540 (line in Coconut source)
            step  #543 (line in Coconut source)
            for column in wanted  #544 (line in Coconut source)
            for step in (  #545 (line in Coconut source)
                _alterations(table, column, before[column.cName])  #546 (line in Coconut source)
                if column.cName in before  #547 (line in Coconut source)
                else [  #548 (line in Coconut source)
                    (False, f"{_alter(table)} ADD COLUMN {_column_sql(column)}"),  #549 (line in Coconut source)
                    *_add_reference(table, column)])), *((  #550 (line in Coconut source)
                name not in definition.entitySafeToRemove,  #556 (line in Coconut source)
                f"{_alter(table)} DROP COLUMN {escape(name)}")  #557 (line in Coconut source)
            for name in before  #559 (line in Coconut source)
            if name not in names), *(  #560 (line in Coconut source)
            (False, f"{_alter(table)} DROP CONSTRAINT {escape(name)}")  #564 (line in Coconut source)
            for name, columns in old_uniques.items()  #565 (line in Coconut source)
            if not name.startswith("__manual_") and sorted(  #566 (line in Coconut source)
                uniques.get(name, [])  #567 (line in Coconut source)
            ) != sorted(columns)  #568 (line in Coconut source)
            and (name in uniques or all((column in names for column in columns)))), *(  #570 (line in Coconut source)
            _add_unique(table, name, columns)  #573 (line in Coconut source)
            for name, columns in uniques.items()  #574 (line in Coconut source)
            if sorted(old_uniques.get(name, [])) != sorted(columns))]  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #524 (line in Coconut source)


def _alterations(table: str, new: Column, old: Column) -> CautiousMigration:  #580 (line in Coconut source)
    """What makes a column be as it should."""  #581 (line in Coconut source)
    same_reference = new.cReference == old.cReference  #582 (line in Coconut source)
    _coconut_where_column_0 = f"{_alter(table)} ALTER COLUMN {escape(new.cName)}"  #596 (line in Coconut source)


    return [*(  #583 (line in Coconut source)
            (False, f"{_alter(table)} DROP CONSTRAINT {escape(found.crConstraintName)}")  #585 (line in Coconut source)
            for found in old.cReference  #586 (line in Coconut source)
            if not same_reference),  #587 (line in Coconut source)
        *((False, step) for step in (  #589 (line in Coconut source)
            *_default_changes(_coconut_where_column_0, new, old),  #590 (line in Coconut source)
            *_null_changes(table, _coconut_where_column_0, new, old),  #591 (line in Coconut source)
            *_type_changes(_coconut_where_column_0, new, old))),  #592 (line in Coconut source)
        *([] if same_reference else _add_reference(table, new))]  #594 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alterations)  #580 (line in Coconut source)


def _default_changes(column: str, new: Column, old: Column) -> T.List[str]:  #599 (line in Coconut source)
    _coconut_case_match_to_3 = (new.cDefault, old.cDefault)  #600 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #601 (line in Coconut source)
    if TYPE_CHECKING:  #601 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #601 (line in Coconut source)
        _coconut_match_set_name_default = _coconut_sentinel  #601 (line in Coconut source)
        default = _coconut_sentinel  #601 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #601 (line in Coconut source)
        _coconut_match_temp_73 = _coconut_case_match_to_3[1]  #601 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_73, Just):  #601 (line in Coconut source)
            _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #601 (line in Coconut source)
            if _coconut_match_temp_74 is not None:  #601 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_match_temp_74[0]  #601 (line in Coconut source)
                _coconut_case_match_check_3 = True  #601 (line in Coconut source)
    if _coconut_case_match_check_3:  #601 (line in Coconut source)
        default = _coconut_match_set_name_default  #601 (line in Coconut source)
    if _coconut_case_match_check_3 and not (default.startswith("nextval")):  #601 (line in Coconut source)
        _coconut_case_match_check_3 = False  #601 (line in Coconut source)
    if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #601 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(default)) if default.startswith("nextval") = []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #601 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #601 (line in Coconut source)
        if TYPE_CHECKING:  #601 (line in Coconut source)
            assert default.startswith("nextval")  #601 (line in Coconut source)
        return []  #601 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #602 (line in Coconut source)
        if not TYPE_CHECKING:  #602 (line in Coconut source)
            try:  #602 (line in Coconut source)
                _coconut_match_temp_75 = wanted  #602 (line in Coconut source)
            except _coconut.NameError:  #602 (line in Coconut source)
                _coconut_match_temp_75 = _coconut_sentinel  #602 (line in Coconut source)
        if TYPE_CHECKING:  #602 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #602 (line in Coconut source)
            _coconut_match_set_name_wanted = _coconut_sentinel  #602 (line in Coconut source)
            wanted = _coconut_sentinel  #602 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #602 (line in Coconut source)
            _coconut_match_set_name_wanted = _coconut_case_match_to_3[0]  #602 (line in Coconut source)
            wanted = _coconut_match_set_name_wanted  #602 (line in Coconut source)
            if _coconut_case_match_to_3[1] == wanted:  #602 (line in Coconut source)
                _coconut_case_match_check_3 = True  #602 (line in Coconut source)
        if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #602 (line in Coconut source)
            wanted = _coconut_match_temp_75  #602 (line in Coconut source)
            if _coconut_match_temp_75 is _coconut_sentinel:  #602 (line in Coconut source)
                del wanted  #602 (line in Coconut source)
        if _coconut_case_match_check_3:  #602 (line in Coconut source)
            wanted = _coconut_match_set_name_wanted  #602 (line in Coconut source)
        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #602 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (wanted, ==wanted) = []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #602 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #602 (line in Coconut source)
            return []  #602 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #603 (line in Coconut source)
        if not TYPE_CHECKING:  #603 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence)) else -1  #603 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #603 (line in Coconut source)
            if TYPE_CHECKING:  #603 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #603 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #603 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_3[0]  #603 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Nothing):  #603 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #603 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #603 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #603 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #603 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), _) = [f"{column} DROP DEFAULT"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #603 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #603 (line in Coconut source)
            return [f"{column} DROP DEFAULT",]  #603 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #604 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #604 (line in Coconut source)
            if TYPE_CHECKING:  #604 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #604 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #604 (line in Coconut source)
                default = _coconut_sentinel  #604 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #604 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_3[0]  #604 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Just):  #604 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, Just, 'Just', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #604 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_79[0]  #604 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #604 (line in Coconut source)
            if _coconut_case_match_check_3:  #604 (line in Coconut source)
                default = _coconut_match_set_name_default  #604 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #604 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(default), _) = [f"{column} SET DEFAULT {default}"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #604 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #604 (line in Coconut source)
            return [f"{column} SET DEFAULT {default}",]  #604 (line in Coconut source)


    raise _coconut_MatchError('match (new.cDefault, old.cDefault):', _coconut_case_match_to_3)  #600 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_changes)  #599 (line in Coconut source)


def _null_changes(table: str, column: str, new: Column, old: Column) -> T.List[str]:  #607 (line in Coconut source)
    _coconut_where_name_0 = escape(new.cName)  #617 (line in Coconut source)


    _coconut_case_match_to_4 = (new.cNull, old.cNull, new.cDefault)  #608 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #609 (line in Coconut source)
    if TYPE_CHECKING:  #609 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #609 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is True) and (_coconut_case_match_to_4[1] is False):  #609 (line in Coconut source)
        _coconut_case_match_check_4 = True  #609 (line in Coconut source)
    if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #609 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, _) = [f"{column} DROP NOT NULL"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #609 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #609 (line in Coconut source)
        return [f"{column} DROP NOT NULL",]  #609 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #610 (line in Coconut source)
        if not TYPE_CHECKING:  #610 (line in Coconut source)
            _coconut_case_fact_2 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence)) else -1  #610 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 3:  #610 (line in Coconut source)
            if TYPE_CHECKING:  #610 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #610 (line in Coconut source)
                _coconut_match_set_name_default = _coconut_sentinel  #610 (line in Coconut source)
                default = _coconut_sentinel  #610 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is False) and (_coconut_case_match_to_4[1] is True):  #610 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_case_match_to_4[2]  #610 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, Just):  #610 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, Just, 'Just', 1)  # type: _coconut_matched_fields  #610 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #610 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_81[0]  #610 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #610 (line in Coconut source)
            if _coconut_case_match_check_4:  #610 (line in Coconut source)
                default = _coconut_match_set_name_default  #610 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #610 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, Just(default)) = [\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #610 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #610 (line in Coconut source)
            return [f"UPDATE {escape(table)} SET {_coconut_where_name_0}={default} WHERE {_coconut_where_name_0} IS NULL",  #611 (line in Coconut source)
                f"{column} SET NOT NULL"]  #612 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 3:  #614 (line in Coconut source)
            if TYPE_CHECKING:  #614 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #614 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is False) and (_coconut_case_match_to_4[1] is True):  #614 (line in Coconut source)
                _coconut_case_match_check_4 = True  #614 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #614 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, _) = [f"{column} SET NOT NULL"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #614 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #614 (line in Coconut source)
            return [f"{column} SET NOT NULL",]  #614 (line in Coconut source)
    return []  #615 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null_changes)  #607 (line in Coconut source)


def _type_changes(column: str, new: Column, old: Column) -> T.List[str]:  #620 (line in Coconut source)
    _coconut_case_match_to_5 = (_normal_type(new.cSqlType), _normal_type(old.cSqlType))  #621 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #622 (line in Coconut source)
    if not TYPE_CHECKING:  #622 (line in Coconut source)
        try:  #622 (line in Coconut source)
            _coconut_match_temp_82 = tp  #622 (line in Coconut source)
        except _coconut.NameError:  #622 (line in Coconut source)
            _coconut_match_temp_82 = _coconut_sentinel  #622 (line in Coconut source)
    if TYPE_CHECKING:  #622 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #622 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut_sentinel  #622 (line in Coconut source)
        tp = _coconut_sentinel  #622 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #622 (line in Coconut source)
        _coconut_match_set_name_tp = _coconut_case_match_to_5[0]  #622 (line in Coconut source)
        tp = _coconut_match_set_name_tp  #622 (line in Coconut source)
        if _coconut_case_match_to_5[1] == tp:  #622 (line in Coconut source)
            _coconut_case_match_check_5 = True  #622 (line in Coconut source)
    if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #622 (line in Coconut source)
        tp = _coconut_match_temp_82  #622 (line in Coconut source)
        if _coconut_match_temp_82 is _coconut_sentinel:  #622 (line in Coconut source)
            del tp  #622 (line in Coconut source)
    if _coconut_case_match_check_5:  #622 (line in Coconut source)
        tp = _coconut_match_set_name_tp  #622 (line in Coconut source)
    if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #622 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (tp, ==tp) = []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #622 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #622 (line in Coconut source)
        return []  #622 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #623 (line in Coconut source)
        if TYPE_CHECKING:  #623 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #623 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #623 (line in Coconut source)
            _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #623 (line in Coconut source)
            _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #623 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_83, _coconut.list) or _coconut.isinstance(_coconut_match_temp_83, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_83) == 3) and (_coconut_match_temp_83[0] == "timestamptz") and ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_84) == 3) and (_coconut_match_temp_84[0] == "timestamp"):  #623 (line in Coconut source)
                _coconut_case_match_check_5 = True  #623 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_83, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_83, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #623 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (("timestamptz", _, _), ("timestamp", _, _)) = [\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #623 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #623 (line in Coconut source)
            return [f"{column} TYPE {new.cSqlType} USING {escape(new.cName)} AT TIME ZONE 'UTC'",]  #624 (line in Coconut source)
    return [f"{column} TYPE {new.cSqlType}",]  #626 (line in Coconut source)


# (and a VARCHAR without a length is TEXT)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_changes)  #620 (line in Coconut source)


_SAME_TYPES: dict[str, str] = {  #630 (line in Coconut source)
    "text": "varchar",  #631 (line in Coconut source)
    "character varying": "varchar",  #632 (line in Coconut source)
    "character": "bpchar",  #633 (line in Coconut source)
    "char": "bpchar",  #634 (line in Coconut source)
    "smallint": "int2",  #635 (line in Coconut source)
    "integer": "int4",  #636 (line in Coconut source)
    "int": "int4",  #637 (line in Coconut source)
    "serial": "int4",  #638 (line in Coconut source)
    "bigint": "int8",  #639 (line in Coconut source)
    "bigserial": "int8",  #640 (line in Coconut source)
    "serial8": "int8",  #641 (line in Coconut source)
    "real": "float4",  #642 (line in Coconut source)
    "double precision": "float8",  #643 (line in Coconut source)
    "decimal": "numeric",  #644 (line in Coconut source)
    "boolean": "bool",  #645 (line in Coconut source)
    "time without time zone": "time",  #646 (line in Coconut source)
    "time with time zone": "timetz",  #647 (line in Coconut source)
    "timestamp without time zone": "timestamp",  #648 (line in Coconut source)
    "timestamp with time zone": "timestamptz"}  #649 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #630 (line in Coconut source)


_TYPE = _re.compile(r"(.*?)\s*(\([^)]*\))?\s*((?:\[\])?)")  #653 (line in Coconut source)


def _normal_type(name: str) -> (_coconut.typing.Tuple[str, str, str]):  #656 (line in Coconut source)
    """A type without what can be written in other ways: its name, size, and whether it's an array."""  #657 (line in Coconut source)
    _coconut_where_base_0, _coconut_where_size_0, _coconut_where_array_0 = T.cast(T.Any, _TYPE.fullmatch(name.lower())).groups()  #659 (line in Coconut source)


    return (str(_SAME_TYPES.get(_coconut_where_base_0, _coconut_where_base_0)), (("" if _coconut_where_size_0 is None else _coconut_where_size_0)).replace(" ", ""), _coconut_where_array_0)  #658 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_type)  #656 (line in Coconut source)


__all__ = [  #662 (line in Coconut source)
    "toParameter",  #663 (line in Coconut source)
    "fromColumn",  #664 (line in Coconut source)
    "convertedRow",  #665 (line in Coconut source)
    "resultFields",  #666 (line in Coconut source)
    "PgInterval",  #667 (line in Coconut source)
    "PostgresArray",  #668 (line in Coconut source)
    "escape",  #669 (line in Coconut source)
    "showSqlType",  #670 (line in Coconut source)
    "ColumnReference",  #671 (line in Coconut source)
    "Column",  #672 (line in Coconut source)
    "maximumIdentifierLength",  #673 (line in Coconut source)
    "refName",  #674 (line in Coconut source)
    "creation",  #675 (line in Coconut source)
    "migration"]  #676 (line in Coconut source)
