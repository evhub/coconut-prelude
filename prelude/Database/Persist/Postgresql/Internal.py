#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf013aa9b

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import re as _re  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
            sql = _coconut.data_fields_tuple(_coconut.fields_of(PersistLiteral)(x))[0]  #111 (line in Coconut source)
            return Plain(sql.encode())  #111 (line in Coconut source)
        if _coconut.isinstance(x, PersistRational):  #112 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(PersistRational)(x))[0]  #112 (line in Coconut source)
            return Plain(_decimal(_coconut_case_x_0))  #112 (line in Coconut source)
        if _coconut.isinstance(x, PersistArray) and _coconut.bool():  #113 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(PersistArray)(x))[0]  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #113 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 0  #113 (line in Coconut source)
            return Plain(b"'{}'")  #113 (line in Coconut source)
        if _coconut.isinstance(x, PersistArray):  #114 (line in Coconut source)
            xs = _coconut_sentinel  #114 (line in Coconut source)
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
    @_coconut_match_params('0 x', {"x": 'PersistValue', "return": 'Action'})  #104 (line in Coconut source)
    def toParameter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)
        """
    -- (Haskell's instance ToField P) what a value is in a query. Lists and maps
    --  are JSON
    """  #104 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not TYPE_CHECKING:  #104 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #104 (line in Coconut source)
        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 1:  #110 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, PersistNull if TYPE_CHECKING or _coconut_type(PersistNull) is _coconut_type else _coconut_checkable(PersistNull)):  #110 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, PersistNull, 'PersistNull', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_1, PersistNull, 'PersistNull', 0, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(b"null")  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 1:  #111 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, PersistLiteral if TYPE_CHECKING or _coconut_type(PersistLiteral) is _coconut_type else _coconut_checkable(PersistLiteral)):  #111 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, PersistLiteral, 'PersistLiteral', 1)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_sql = _coconut_match_temp_4[0]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #111 (line in Coconut source)
                        _coconut_match_check_0 = None  #111 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, PersistLiteral, 'PersistLiteral', 1, ())  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                sql = _coconut_match_set_name_sql  #111 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(sql.encode())  #111 (line in Coconut source)

        if not _coconut_match_check_0:  #112 (line in Coconut source)
            if _coconut_match_args_len == 1:  #112 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #112 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, PersistRational if TYPE_CHECKING or _coconut_type(PersistRational) is _coconut_type else _coconut_checkable(PersistRational)):  #112 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, PersistRational, 'PersistRational', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #112 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #112 (line in Coconut source)
                        if not _coconut_match_kwargs:  #112 (line in Coconut source)
                            _coconut_match_check_0 = True  #112 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #112 (line in Coconut source)
                        _coconut_match_check_0 = None  #112 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, PersistRational, 'PersistRational', 1, ())  #112 (line in Coconut source)
            if _coconut_match_check_0:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)

                return _coconut_tail_call_of(Plain)(_decimal(x))  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            if not TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], PersistArray if TYPE_CHECKING or _coconut_type(PersistArray) is _coconut_type else _coconut_checkable(PersistArray))) if _coconut_match_args_len == 1 else False  #113 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #113 (line in Coconut source)
                if _coconut_match_args_len == 1:  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #113 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_7, PersistArray if TYPE_CHECKING or _coconut_type(PersistArray) is _coconut_type else _coconut_checkable(PersistArray))):  #113 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_7, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #113 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_temp_0[0]  #113 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list) or _coconut.isinstance(_coconut_match_temp_8, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_8, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_8) == 0):  #113 (line in Coconut source)
                                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                    _coconut_match_check_0 = True  #113 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #113 (line in Coconut source)
                            _coconut_match_check_0 = None  #113 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, PersistArray, 'PersistArray', 1, ())  #113 (line in Coconut source)
                if _coconut_match_check_0:  #113 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_8, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_8, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_8, _coconut.str_like_types)):  #113 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(PersistArray(()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(b"'{}'")  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #114 (line in Coconut source)
                if _coconut_match_args_len == 1:  #114 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #114 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_9, PersistArray if TYPE_CHECKING or _coconut_type(PersistArray) is _coconut_type else _coconut_checkable(PersistArray))):  #114 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, PersistArray, 'PersistArray', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #114 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #114 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_10[0]  #114 (line in Coconut source)
                            if not _coconut_match_kwargs:  #114 (line in Coconut source)
                                _coconut_match_check_0 = True  #114 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #114 (line in Coconut source)
                            _coconut_match_check_0 = None  #114 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, PersistArray, 'PersistArray', 1, ())  #114 (line in Coconut source)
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




        if not _coconut_match_check_0:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toParameter', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #104 (line in Coconut source)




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
            text = _coconut.data_fields_tuple(_coconut.fields_of(Just)(value))[0]  #173 (line in Coconut source)
            return Ok(PersistText(text.decode("utf-8", "replace")))  #173 (line in Coconut source)


        raise _coconut.NotImplementedError  #161 (line in Coconut source)
else:  #161 (line in Coconut source)
    @_coconut_tco  #161 (line in Coconut source)
    @_coconut_match_params('0 f, value', {"f": 'Field', "value": 'Maybe[bytes]', "return": 'Conversion[PersistValue]'})  #161 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_13, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #167 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #167 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #167 (line in Coconut source)
                        if not _coconut_match_kwargs:  #167 (line in Coconut source)
                            _coconut_match_check_1 = True  #167 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #167 (line in Coconut source)
                        _coconut_match_check_1 = None  #167 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_13, Nothing, 'Nothing', 0, ())  #167 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_19, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #173 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Just, 'Just', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_20[0]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_1 = True  #173 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #173 (line in Coconut source)
                        _coconut_match_check_1 = None  #173 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, Just, 'Just', 1, ())  #173 (line in Coconut source)
            if _coconut_match_check_1:  #173 (line in Coconut source)
                text = _coconut_match_set_name_text  #173 (line in Coconut source)

                return _coconut_tail_call_of(Ok)(PersistText(text.decode("utf-8", "replace")))  #173 (line in Coconut source)



        if not _coconut_match_check_1:  #161 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromColumn', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #161 (line in Coconut source)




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
            x = _coconut.data_fields_tuple(_coconut.fields_of(Ok)(result))[0]  #184 (line in Coconut source)
            return x  #184 (line in Coconut source)
        if _coconut.isinstance(result, Errors):  #185 (line in Coconut source)
            errs = _coconut.data_fields_tuple(_coconut.fields_of(Errors)(result))[0]  #185 (line in Coconut source)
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
                if _coconut.isinstance(_coconut_match_temp_21, Ok if TYPE_CHECKING or _coconut_type(Ok) is _coconut_type else _coconut_checkable(Ok)):  #184 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #184 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22[0]  #184 (line in Coconut source)
                        if not _coconut_match_kwargs:  #184 (line in Coconut source)
                            _coconut_match_check_2 = True  #184 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #184 (line in Coconut source)
                        _coconut_match_check_2 = None  #184 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_21, Ok, 'Ok', 1, ())  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)

                return x  #184 (line in Coconut source)

        if not _coconut_match_check_2:  #185 (line in Coconut source)
            if _coconut_match_args_len == 1:  #185 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Errors if TYPE_CHECKING or _coconut_type(Errors) is _coconut_type else _coconut_checkable(Errors)):  #185 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_23, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #185 (line in Coconut source)
                        _coconut_match_set_name_errs = _coconut_match_temp_24[0]  #185 (line in Coconut source)
                        if not _coconut_match_kwargs:  #185 (line in Coconut source)
                            _coconut_match_check_2 = True  #185 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #185 (line in Coconut source)
                        _coconut_match_check_2 = None  #185 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_23, Errors, 'Errors', 1, ())  #185 (line in Coconut source)
            if _coconut_match_check_2:  #185 (line in Coconut source)
                errs = _coconut_match_set_name_errs  #185 (line in Coconut source)

                raise errs[0]  #186 (line in Coconut source)



        if not _coconut_match_check_2:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _converted', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #182 (line in Coconut source)




def resultFields(conn: Connection, result: _PQ.Result) -> T.List[Field]:  #189 (line in Coconut source)
    return [Field(result, i, Oid(column.typeOid), conn)  #190 (line in Coconut source)
        for i, column in enumerate(result.columns)]  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(resultFields)  #189 (line in Coconut source)


class PgInterval(_coconut.NamedTuple("PgInterval", [("getPgInterval", 'NominalDiffTime')])):  #195 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #195 (line in Coconut source)
    def __hash__(self):  #195 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #195 (line in Coconut source)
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
            _coconut_match_set_name_text = _coconut.unmatched  #207 (line in Coconut source)
            text = _coconut.unmatched  #207 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, PersistText if TYPE_CHECKING or _coconut_type(PersistText) is _coconut_type else _coconut_checkable(PersistText)):  #207 (line in Coconut source)
            _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_0, PersistText, 'PersistText', 1)  # type: _coconut_matched_fields  #207 (line in Coconut source)
            if _coconut_match_temp_25 is not None:  #207 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_25[0]  #207 (line in Coconut source)
                _coconut_case_match_check_0 = True  #207 (line in Coconut source)
        if _coconut_case_match_check_0:  #207 (line in Coconut source)
            text = _coconut_match_set_name_text  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
            return _coconut_tail_call_of(parseCalendarDiffTime(text.encode()).__bind__)(  #207 (line in Coconut source)
                _interval)  #208 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            assert not _coconut.isinstance(value, _coconut.unhandled_data_type(PersistText, 1)[0] or PersistText)  #210 (line in Coconut source)
        return _coconut_tail_call_of(Left)(fromPersistValueError("PgInterval", "interval", value))  #210 (line in Coconut source)


    @staticmethod  #212 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def __sqlType__() -> SqlType:  #213 (line in Coconut source)
        return _coconut_tail_call_of(SqlOther)("INTERVAL")  #213 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPgInterval',))  #213 (line in Coconut source)

if TYPE_CHECKING:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def _interval(t: CalendarDiffTime) -> Either[str, PgInterval]:  #216 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        if _coconut.isinstance(t, CalendarDiffTime) and _coconut.bool():  #218 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffTime)(t))[0]  #218 (line in Coconut source)
            assert _coconut_case_item_1 == 0  #218 (line in Coconut source)
            time = _coconut.data_fields_tuple(_coconut.fields_of(CalendarDiffTime)(t))[1]  #218 (line in Coconut source)
            return Right(PgInterval(time))  #218 (line in Coconut source)
        return Left(f"an interval with months isn't a length of time: {t}")  #219 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'CalendarDiffTime', "return": 'Either[str, PgInterval]'})  #216 (line in Coconut source)
    def _interval(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        if not _coconut_match_check_3:  #218 (line in Coconut source)
            if _coconut_match_args_len == 1:  #218 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #218 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, CalendarDiffTime if TYPE_CHECKING or _coconut_type(CalendarDiffTime) is _coconut_type else _coconut_checkable(CalendarDiffTime)):  #218 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, CalendarDiffTime, 'CalendarDiffTime', 2)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if (_coconut_match_temp_27 is not None) and (_coconut_match_temp_27[0] == 0):  #218 (line in Coconut source)
                        _coconut_match_set_name_time = _coconut_match_temp_27[1]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_3 = True  #218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #218 (line in Coconut source)
                        _coconut_match_check_3 = None  #218 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_26, CalendarDiffTime, 'CalendarDiffTime', 2, ())  #218 (line in Coconut source)
            if _coconut_match_check_3:  #218 (line in Coconut source)
                time = _coconut_match_set_name_time  #218 (line in Coconut source)

                return _coconut_tail_call_of(Right)(PgInterval(time))  #218 (line in Coconut source)

        if not _coconut_match_check_3:  #219 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #219 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_28  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                t = _coconut_match_set_name_t  #219 (line in Coconut source)

                return _coconut_tail_call_of(Left)(f"an interval with months isn't a length of time: {t}")  #219 (line in Coconut source)



        if not _coconut_match_check_3:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interval', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #216 (line in Coconut source)




_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #222 (line in Coconut source)
if TYPE_CHECKING:  #222 (line in Coconut source)
    class _coconut_data_fields_PostgresArray(_coconut.typing.Tuple['T.List[_coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #222 (line in Coconut source)
        __match_args__ = ('getPostgresArray',)  #222 (line in Coconut source)
        def __new__(cls, getPostgresArray: 'T.List[_coconut_typevar_A_1]'):  #222 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #222 (line in Coconut source)
        @_coconut.property  #222 (line in Coconut source)
        def getPostgresArray(self) -> 'T.List[_coconut_typevar_A_1]':  #222 (line in Coconut source)
            raise _coconut.NotImplementedError()  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    class _coconut_data_fields_PostgresArray(_coconut.NamedTuple("PostgresArray", [("getPostgresArray", 'T.List[_coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #222 (line in Coconut source)
        __slots__ = ()  #222 (line in Coconut source)
class PostgresArray(_coconut_data_fields_PostgresArray[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #222 (line in Coconut source)
    """
    newtype PostgresArray a = PostgresArray [a]
    -- one of PostgreSQL's arrays, where a list is JSON
    """  #226 (line in Coconut source)

    __slots__ = ()  #222 (line in Coconut source)
    _coconut_is_data = True  #222 (line in Coconut source)
    __match_args__ = ('getPostgresArray',)  #222 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #222 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #222 (line in Coconut source)
    def __eq__(self, other):  #222 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #222 (line in Coconut source)
    def __hash__(self):  #222 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #222 (line in Coconut source)
    if not TYPE_CHECKING:  #222 (line in Coconut source)
        getPostgresArray: T.List[_coconut_typevar_A_1]  #222 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #222 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #222 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #222 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #222 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #222 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #222 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getPostgresArray,) = _coconut.data_field_getters(1)  #222 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #222 (line in Coconut source)

    @_coconut_tco  #228 (line in Coconut source)
    def __toPersistValue__(self) -> PersistValue:  #228 (line in Coconut source)
        return _coconut_tail_call_of(PersistArray)(tuple(map(toPersistValue, self.getPostgresArray)))  #229 (line in Coconut source)


    @staticmethod  #231 (line in Coconut source)
    @_coconut_tco  #232 (line in Coconut source)
    def __fromPersistValue__(  #232 (line in Coconut source)
        value: PersistValue,  #233 (line in Coconut source)
        tp: T.Any=T.Any  #234 (line in Coconut source)
        ) -> Either[str, PostgresArray[T.Any]]:  #235 (line in Coconut source)
        _coconut_case_match_to_1 = value  #236 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #237 (line in Coconut source)
        if TYPE_CHECKING:  #237 (line in Coconut source)
            _coconut_match_set_name_xs = _coconut.unmatched  #237 (line in Coconut source)
            xs = _coconut.unmatched  #237 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, PersistArray if TYPE_CHECKING or _coconut_type(PersistArray) is _coconut_type else _coconut_checkable(PersistArray)):  #237 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, PersistArray, 'PersistArray', 1)  # type: _coconut_matched_fields  #237 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #237 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_29[0]  #237 (line in Coconut source)
                _coconut_case_match_check_1 = True  #237 (line in Coconut source)
        if _coconut_case_match_check_1:  #237 (line in Coconut source)
            xs = _coconut_match_set_name_xs  #237 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #237 (line in Coconut source)
            return _coconut_tail_call_of(either)(  #237 (line in Coconut source)
                Left, _coconut_base_compose(PostgresArray, (Right, 0, False)), mapM(persistParser(tp), list(xs)))  #238 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            assert not _coconut.isinstance(value, _coconut.unhandled_data_type(PersistArray, 1)[0] or PersistArray)  #240 (line in Coconut source)
        return _coconut_tail_call_of(Left)(fromPersistValueError("PostgresArray", "array", value))  #240 (line in Coconut source)


    @staticmethod  #242 (line in Coconut source)
    @_coconut_tco  #243 (line in Coconut source)
    def __sqlType__(tp: T.Any=str) -> SqlType:  #243 (line in Coconut source)
        return _coconut_tail_call_of(SqlOther)(showSqlType(sqlType(tp)) + "[]")  #244 (line in Coconut source)


    # SQL:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getPostgresArray',))  #244 (line in Coconut source)

def escape(name: str) -> str:  #250 (line in Coconut source)
    """
    escape :: Text -> Text
    -- a name, in quotes
    """  #254 (line in Coconut source)
    return '"' + name.replace('"', '""') + '"'  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(escape)  #250 (line in Coconut source)


if TYPE_CHECKING:  #258 (line in Coconut source)
    def showSqlType(tp: SqlType) -> str:  #258 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #258 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, SqlInt32, 'SqlInt32', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, SqlInt64, 'SqlInt64', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #271 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SqlString, _coconut.typing.cast(SqlString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #263 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_2):  #263 (line in Coconut source)
            return "VARCHAR"  #263 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(SqlInt32, _coconut.typing.cast(SqlInt32, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #264 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_3):  #264 (line in Coconut source)
            return "INT4"  #264 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(SqlInt64, _coconut.typing.cast(SqlInt64, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #265 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_4):  #265 (line in Coconut source)
            return "INT8"  #265 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(SqlReal, _coconut.typing.cast(SqlReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #266 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_5):  #266 (line in Coconut source)
            return "DOUBLE PRECISION"  #266 (line in Coconut source)
        if _coconut.isinstance(tp, SqlNumeric):  #267 (line in Coconut source)
            precision = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumeric)(tp))[0]  #267 (line in Coconut source)
            scale = _coconut.data_fields_tuple(_coconut.fields_of(SqlNumeric)(tp))[1]  #267 (line in Coconut source)
            return f"NUMERIC({precision},{scale})"  #267 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(SqlDay, _coconut.typing.cast(SqlDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #268 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_6):  #268 (line in Coconut source)
            return "DATE"  #268 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(SqlTime, _coconut.typing.cast(SqlTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #269 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_7):  #269 (line in Coconut source)
            return "TIME"  #269 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(SqlDayTime, _coconut.typing.cast(SqlDayTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #270 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_8):  #270 (line in Coconut source)
            return "TIMESTAMP WITH TIME ZONE"  #270 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(SqlBlob, _coconut.typing.cast(SqlBlob, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #271 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_9):  #271 (line in Coconut source)
            return "BYTEA"  #271 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(SqlBool, _coconut.typing.cast(SqlBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #272 (line in Coconut source)
        if _coconut.is_instance(tp, _coconut_case_instance_10):  #272 (line in Coconut source)
            return "BOOLEAN"  #272 (line in Coconut source)
        if _coconut.isinstance(tp, SqlOther):  #273 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(SqlOther)(tp))[0]  #273 (line in Coconut source)
            return name  #273 (line in Coconut source)
        return str(tp)  #274 (line in Coconut source)


# Migrations:


else:  #258 (line in Coconut source)
    @_coconut_match_params('0 tp', {"tp": 'SqlType', "return": 'str'})  #258 (line in Coconut source)
    def showSqlType(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #258 (line in Coconut source)
        """
    showSqlType :: SqlType -> Text
    """  #258 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #258 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #258 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #258 (line in Coconut source)
        if not _coconut_match_check_4:  #263 (line in Coconut source)
            if _coconut_match_args_len == 1:  #263 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, SqlString if TYPE_CHECKING or _coconut_type(SqlString) is _coconut_type else _coconut_checkable(SqlString)):  #263 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, SqlString, 'SqlString', 0)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_4 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #263 (line in Coconut source)
                        _coconut_match_check_4 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_30, SqlString, 'SqlString', 0, ())  #263 (line in Coconut source)
            if _coconut_match_check_4:  #263 (line in Coconut source)

                return "VARCHAR"  #263 (line in Coconut source)

        if not _coconut_match_check_4:  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #264 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, SqlInt32 if TYPE_CHECKING or _coconut_type(SqlInt32) is _coconut_type else _coconut_checkable(SqlInt32)):  #264 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, SqlInt32, 'SqlInt32', 0)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_4 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #264 (line in Coconut source)
                        _coconut_match_check_4 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_32, SqlInt32, 'SqlInt32', 0, ())  #264 (line in Coconut source)
            if _coconut_match_check_4:  #264 (line in Coconut source)

                return "INT4"  #264 (line in Coconut source)

        if not _coconut_match_check_4:  #265 (line in Coconut source)
            if _coconut_match_args_len == 1:  #265 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, SqlInt64 if TYPE_CHECKING or _coconut_type(SqlInt64) is _coconut_type else _coconut_checkable(SqlInt64)):  #265 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, SqlInt64, 'SqlInt64', 0)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_4 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #265 (line in Coconut source)
                        _coconut_match_check_4 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_34, SqlInt64, 'SqlInt64', 0, ())  #265 (line in Coconut source)
            if _coconut_match_check_4:  #265 (line in Coconut source)

                return "INT8"  #265 (line in Coconut source)

        if not _coconut_match_check_4:  #266 (line in Coconut source)
            if _coconut_match_args_len == 1:  #266 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #266 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, SqlReal if TYPE_CHECKING or _coconut_type(SqlReal) is _coconut_type else _coconut_checkable(SqlReal)):  #266 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, SqlReal, 'SqlReal', 0)  # type: _coconut_matched_fields  #266 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #266 (line in Coconut source)
                        if not _coconut_match_kwargs:  #266 (line in Coconut source)
                            _coconut_match_check_4 = True  #266 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #266 (line in Coconut source)
                        _coconut_match_check_4 = None  #266 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_36, SqlReal, 'SqlReal', 0, ())  #266 (line in Coconut source)
            if _coconut_match_check_4:  #266 (line in Coconut source)

                return "DOUBLE PRECISION"  #266 (line in Coconut source)

        if not _coconut_match_check_4:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, SqlNumeric if TYPE_CHECKING or _coconut_type(SqlNumeric) is _coconut_type else _coconut_checkable(SqlNumeric)):  #267 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, SqlNumeric, 'SqlNumeric', 2)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_precision = _coconut_match_temp_39[0]  #267 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_39[1]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_4 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #267 (line in Coconut source)
                        _coconut_match_check_4 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_38, SqlNumeric, 'SqlNumeric', 2, ())  #267 (line in Coconut source)
            if _coconut_match_check_4:  #267 (line in Coconut source)
                precision = _coconut_match_set_name_precision  #267 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #267 (line in Coconut source)

                return f"NUMERIC({precision},{scale})"  #267 (line in Coconut source)

        if not _coconut_match_check_4:  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, SqlDay if TYPE_CHECKING or _coconut_type(SqlDay) is _coconut_type else _coconut_checkable(SqlDay)):  #268 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, SqlDay, 'SqlDay', 0)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_4 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #268 (line in Coconut source)
                        _coconut_match_check_4 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_40, SqlDay, 'SqlDay', 0, ())  #268 (line in Coconut source)
            if _coconut_match_check_4:  #268 (line in Coconut source)

                return "DATE"  #268 (line in Coconut source)

        if not _coconut_match_check_4:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, SqlTime if TYPE_CHECKING or _coconut_type(SqlTime) is _coconut_type else _coconut_checkable(SqlTime)):  #269 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, SqlTime, 'SqlTime', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_4 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #269 (line in Coconut source)
                        _coconut_match_check_4 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_42, SqlTime, 'SqlTime', 0, ())  #269 (line in Coconut source)
            if _coconut_match_check_4:  #269 (line in Coconut source)

                return "TIME"  #269 (line in Coconut source)

        if not _coconut_match_check_4:  #270 (line in Coconut source)
            if _coconut_match_args_len == 1:  #270 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #270 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, SqlDayTime if TYPE_CHECKING or _coconut_type(SqlDayTime) is _coconut_type else _coconut_checkable(SqlDayTime)):  #270 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, SqlDayTime, 'SqlDayTime', 0)  # type: _coconut_matched_fields  #270 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #270 (line in Coconut source)
                        if not _coconut_match_kwargs:  #270 (line in Coconut source)
                            _coconut_match_check_4 = True  #270 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #270 (line in Coconut source)
                        _coconut_match_check_4 = None  #270 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_44, SqlDayTime, 'SqlDayTime', 0, ())  #270 (line in Coconut source)
            if _coconut_match_check_4:  #270 (line in Coconut source)

                return "TIMESTAMP WITH TIME ZONE"  #270 (line in Coconut source)

        if not _coconut_match_check_4:  #271 (line in Coconut source)
            if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #271 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, SqlBlob if TYPE_CHECKING or _coconut_type(SqlBlob) is _coconut_type else _coconut_checkable(SqlBlob)):  #271 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, SqlBlob, 'SqlBlob', 0)  # type: _coconut_matched_fields  #271 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #271 (line in Coconut source)
                        if not _coconut_match_kwargs:  #271 (line in Coconut source)
                            _coconut_match_check_4 = True  #271 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #271 (line in Coconut source)
                        _coconut_match_check_4 = None  #271 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_46, SqlBlob, 'SqlBlob', 0, ())  #271 (line in Coconut source)
            if _coconut_match_check_4:  #271 (line in Coconut source)

                return "BYTEA"  #271 (line in Coconut source)

        if not _coconut_match_check_4:  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[0]  #272 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, SqlBool if TYPE_CHECKING or _coconut_type(SqlBool) is _coconut_type else _coconut_checkable(SqlBool)):  #272 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, SqlBool, 'SqlBool', 0)  # type: _coconut_matched_fields  #272 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #272 (line in Coconut source)
                        if not _coconut_match_kwargs:  #272 (line in Coconut source)
                            _coconut_match_check_4 = True  #272 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #272 (line in Coconut source)
                        _coconut_match_check_4 = None  #272 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_48, SqlBool, 'SqlBool', 0, ())  #272 (line in Coconut source)
            if _coconut_match_check_4:  #272 (line in Coconut source)

                return "BOOLEAN"  #272 (line in Coconut source)

        if not _coconut_match_check_4:  #273 (line in Coconut source)
            if _coconut_match_args_len == 1:  #273 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, SqlOther if TYPE_CHECKING or _coconut_type(SqlOther) is _coconut_type else _coconut_checkable(SqlOther)):  #273 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, SqlOther, 'SqlOther', 1)  # type: _coconut_matched_fields  #273 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #273 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_51[0]  #273 (line in Coconut source)
                        if not _coconut_match_kwargs:  #273 (line in Coconut source)
                            _coconut_match_check_4 = True  #273 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #273 (line in Coconut source)
                        _coconut_match_check_4 = None  #273 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_50, SqlOther, 'SqlOther', 1, ())  #273 (line in Coconut source)
            if _coconut_match_check_4:  #273 (line in Coconut source)
                name = _coconut_match_set_name_name  #273 (line in Coconut source)

                return name  #273 (line in Coconut source)

        if not _coconut_match_check_4:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #274 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_52  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_4 = True  #274 (line in Coconut source)
            if _coconut_match_check_4:  #274 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #274 (line in Coconut source)

                return str(tp)  #274 (line in Coconut source)






        if not _coconut_match_check_4:  #258 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def showSqlType', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #258 (line in Coconut source)




class ColumnReference(_coconut.NamedTuple("ColumnReference", [("crTableName", 'str'), ("crConstraintName", 'str'), ("crColumns", 'str'), ("crOnDelete", 'str'), ("crOnUpdate", 'str')])):  #280 (line in Coconut source)
    """
    data ColumnReference
      = ColumnReference { crTableName :: EntityNameDB, crConstraintName :: ConstraintNameDB, crFieldCascade :: FieldCascade }
    -- a foreign key, whose actions are PostgreSQL's letters for them
    """  #291 (line in Coconut source)


    __slots__ = ()  #280 (line in Coconut source)
    _coconut_is_data = True  #280 (line in Coconut source)
    __match_args__ = ('crTableName', 'crConstraintName', 'crColumns', 'crOnDelete', 'crOnUpdate')  #280 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #280 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #280 (line in Coconut source)
    def __eq__(self, other):  #280 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #280 (line in Coconut source)
    def __hash__(self):  #280 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #280 (line in Coconut source)
    if not TYPE_CHECKING:  #280 (line in Coconut source)
        crTableName: str  #280 (line in Coconut source)
        crConstraintName: str  #280 (line in Coconut source)
        crColumns: str  #280 (line in Coconut source)
        crOnDelete: str  #280 (line in Coconut source)
        crOnUpdate: str  #280 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #280 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #280 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #280 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #280 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #280 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (crTableName, crConstraintName, crColumns, crOnDelete, crOnUpdate,) = _coconut.data_field_getters(5)  #280 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #280 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('crTableName', 'crConstraintName', 'crColumns', 'crOnDelete', 'crOnUpdate'))  #280 (line in Coconut source)

class Column(_coconut.NamedTuple("Column", [("cName", 'str'), ("cNull", 'bool'), ("cSqlType", 'str'), ("cDefault", 'Maybe[str]'), ("cReference", 'Maybe[ColumnReference]')])):  #294 (line in Coconut source)
    """
    data Column
    -- one of a table's, either as it is or as it should be
    """  #304 (line in Coconut source)


    __slots__ = ()  #294 (line in Coconut source)
    _coconut_is_data = True  #294 (line in Coconut source)
    __match_args__ = ('cName', 'cNull', 'cSqlType', 'cDefault', 'cReference')  #294 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #294 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #294 (line in Coconut source)
    def __eq__(self, other):  #294 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #294 (line in Coconut source)
    def __hash__(self):  #294 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #294 (line in Coconut source)
    if not TYPE_CHECKING:  #294 (line in Coconut source)
        cName: str  #294 (line in Coconut source)
        cNull: bool  #294 (line in Coconut source)
        cSqlType: str  #294 (line in Coconut source)
        cDefault: Maybe[str]  #294 (line in Coconut source)
        cReference: Maybe[ColumnReference]  #294 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #294 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #294 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #294 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #294 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #294 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cName, cNull, cSqlType, cDefault, cReference,) = _coconut.data_field_getters(5)  #294 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #294 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cName', 'cNull', 'cSqlType', 'cDefault', 'cReference'))  #294 (line in Coconut source)

_ACTIONS: dict[str, str] = {  #307 (line in Coconut source)
    "c": "CASCADE", "r": "RESTRICT", "n": "SET NULL", "d": "SET DEFAULT"}  #308 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #307 (line in Coconut source)


if TYPE_CHECKING:  #312 (line in Coconut source)
    def _action_letter(action: Maybe[CascadeAction]) -> str:  #312 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #312 (line in Coconut source)
            if _coconut.isinstance(action, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #312 (line in Coconut source)
                pass  #312 (line in Coconut source)
            elif _coconut.isinstance(action, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #312 (line in Coconut source)
                _coconut.match_unhandled(action)  #312 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Cascade, 0)[0] or Cascade) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Restrict, 0)[0] or Restrict) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetNull, 0)[0] or SetNull) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(SetDefault, 0)[0] or SetDefault):  #312 (line in Coconut source)
                    pass  #312 (line in Coconut source)
                else:  #312 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #312 (line in Coconut source)
            else:  #312 (line in Coconut source)
                _coconut.match_must_be_total(action)  #312 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #314 (line in Coconut source)
        if _coconut.is_instance(action, _coconut_case_instance_11):  #314 (line in Coconut source)
            return "a"  #314 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(Cascade, _coconut.typing.cast(Cascade, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #315 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #315 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #315 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_12)  #315 (line in Coconut source)
            return "c"  #315 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(Restrict, _coconut.typing.cast(Restrict, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #316 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #316 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #316 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_13)  #316 (line in Coconut source)
            return "r"  #316 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(SetNull, _coconut.typing.cast(SetNull, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #317 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #317 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #317 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_14)  #317 (line in Coconut source)
            return "n"  #317 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(SetDefault, _coconut.typing.cast(SetDefault, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #318 (line in Coconut source)
        if _coconut.isinstance(action, Just) and _coconut.bool():  #318 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(action))[0]  #318 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_15)  #318 (line in Coconut source)
            return "d"  #318 (line in Coconut source)


        #: maximumIdentifierLength :: Int
        #: -- PostgreSQL leaves out the rest of a longer name
        raise _coconut.NotImplementedError  #312 (line in Coconut source)
else:  #312 (line in Coconut source)
    @_coconut_match_params('1 action', {"action": 'Maybe[CascadeAction]', "return": 'str'})  #312 (line in Coconut source)
    def _action_letter(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #312 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #312 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #312 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #312 (line in Coconut source)
        if not TYPE_CHECKING:  #312 (line in Coconut source)
            _coconut_match_temp_53 = _coconut_sentinel  #312 (line in Coconut source)
        if not _coconut_match_check_5:  #314 (line in Coconut source)
            if _coconut_match_args_len == 1:  #314 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[0]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #314 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #314 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_5 = True  #314 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #314 (line in Coconut source)
                        _coconut_match_check_5 = None  #314 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_54, Nothing, 'Nothing', 0, ())  #314 (line in Coconut source)
            if _coconut_match_check_5:  #314 (line in Coconut source)

                return "a"  #314 (line in Coconut source)

        if not _coconut_match_check_5:  #315 (line in Coconut source)
            if not TYPE_CHECKING:  #315 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #315 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #315 (line in Coconut source)
                if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[0]  #315 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_56, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #315 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_56, Just, 'Just', 1)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                        if _coconut_match_temp_53 is not None:  #315 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_temp_53[0]  #315 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_57, Cascade if TYPE_CHECKING or _coconut_type(Cascade) is _coconut_type else _coconut_checkable(Cascade)):  #315 (line in Coconut source)
                                _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_57, Cascade, 'Cascade', 0)  # type: _coconut_matched_fields  #315 (line in Coconut source)
                                if _coconut_match_temp_58 is not None:  #315 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #315 (line in Coconut source)
                                        _coconut_match_check_5 = True  #315 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #315 (line in Coconut source)
                                    _coconut_match_check_5 = None  #315 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_57, Cascade, 'Cascade', 0, ())  #315 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #315 (line in Coconut source)
                            _coconut_match_check_5 = None  #315 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_56, Just, 'Just', 1, ())  #315 (line in Coconut source)
                if _coconut_match_check_5:  #315 (line in Coconut source)

                    return "c"  #315 (line in Coconut source)

        if not _coconut_match_check_5:  #316 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #316 (line in Coconut source)
                if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[0]  #316 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_59, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #316 (line in Coconut source)
                        _coconut_match_temp_60 = _coconut_match_fields(_coconut_match_temp_59, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_53 is not _coconut_match_temp_59 else _coconut_match_temp_59  # type: _coconut_matched_fields  #316 (line in Coconut source)
                        if _coconut_match_temp_60 is not None:  #316 (line in Coconut source)
                            _coconut_match_temp_61 = _coconut_match_temp_60[0]  #316 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_61, Restrict if TYPE_CHECKING or _coconut_type(Restrict) is _coconut_type else _coconut_checkable(Restrict)):  #316 (line in Coconut source)
                                _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_61, Restrict, 'Restrict', 0)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                                if _coconut_match_temp_62 is not None:  #316 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #316 (line in Coconut source)
                                        _coconut_match_check_5 = True  #316 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #316 (line in Coconut source)
                                    _coconut_match_check_5 = None  #316 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_61, Restrict, 'Restrict', 0, ())  #316 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_60 is None:  #316 (line in Coconut source)
                            _coconut_match_check_5 = None  #316 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_59, Just, 'Just', 1, ())  #316 (line in Coconut source)
                if _coconut_match_check_5:  #316 (line in Coconut source)

                    return "r"  #316 (line in Coconut source)

        if not _coconut_match_check_5:  #317 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #317 (line in Coconut source)
                if _coconut_match_args_len == 1:  #317 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0]  #317 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_63, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #317 (line in Coconut source)
                        _coconut_match_temp_64 = _coconut_match_fields(_coconut_match_temp_63, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_53 is not _coconut_match_temp_63 else _coconut_match_temp_63  # type: _coconut_matched_fields  #317 (line in Coconut source)
                        if _coconut_match_temp_64 is not None:  #317 (line in Coconut source)
                            _coconut_match_temp_65 = _coconut_match_temp_64[0]  #317 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_65, SetNull if TYPE_CHECKING or _coconut_type(SetNull) is _coconut_type else _coconut_checkable(SetNull)):  #317 (line in Coconut source)
                                _coconut_match_temp_66 = _coconut_match_fields(_coconut_match_temp_65, SetNull, 'SetNull', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                                if _coconut_match_temp_66 is not None:  #317 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #317 (line in Coconut source)
                                        _coconut_match_check_5 = True  #317 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_66 is None:  #317 (line in Coconut source)
                                    _coconut_match_check_5 = None  #317 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_65, SetNull, 'SetNull', 0, ())  #317 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_64 is None:  #317 (line in Coconut source)
                            _coconut_match_check_5 = None  #317 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_63, Just, 'Just', 1, ())  #317 (line in Coconut source)
                if _coconut_match_check_5:  #317 (line in Coconut source)

                    return "n"  #317 (line in Coconut source)

        if not _coconut_match_check_5:  #318 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1:  #318 (line in Coconut source)
                if _coconut_match_args_len == 1:  #318 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0]  #318 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_67, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #318 (line in Coconut source)
                        _coconut_match_temp_68 = _coconut_match_fields(_coconut_match_temp_67, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_53 is not _coconut_match_temp_67 else _coconut_match_temp_67  # type: _coconut_matched_fields  #318 (line in Coconut source)
                        if _coconut_match_temp_68 is not None:  #318 (line in Coconut source)
                            _coconut_match_temp_69 = _coconut_match_temp_68[0]  #318 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_69, SetDefault if TYPE_CHECKING or _coconut_type(SetDefault) is _coconut_type else _coconut_checkable(SetDefault)):  #318 (line in Coconut source)
                                _coconut_match_temp_70 = _coconut_match_fields(_coconut_match_temp_69, SetDefault, 'SetDefault', 0)  # type: _coconut_matched_fields  #318 (line in Coconut source)
                                if _coconut_match_temp_70 is not None:  #318 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #318 (line in Coconut source)
                                        _coconut_match_check_5 = True  #318 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_70 is None:  #318 (line in Coconut source)
                                    _coconut_match_check_5 = None  #318 (line in Coconut source)
                                    _coconut_match_left_out_5 = (_coconut_match_temp_69, SetDefault, 'SetDefault', 0, ())  #318 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_68 is None:  #318 (line in Coconut source)
                            _coconut_match_check_5 = None  #318 (line in Coconut source)
                            _coconut_match_left_out_5 = (_coconut_match_temp_67, Just, 'Just', 1, ())  #318 (line in Coconut source)
                if _coconut_match_check_5:  #318 (line in Coconut source)

                    return "d"  #318 (line in Coconut source)





        if not _coconut_match_check_5:  #312 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _action_letter', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #312 (line in Coconut source)




maximumIdentifierLength = 63  #323 (line in Coconut source)


def refName(table: str, column: str) -> str:  #326 (line in Coconut source)
    """
    refName :: EntityNameDB -> FieldNameDB -> ConstraintNameDB
    -- a foreign key's name, with less of the longer of the two if it's too long
    """  #330 (line in Coconut source)
    room = maximumIdentifierLength - len("__fkey")  #331 (line in Coconut source)
    half = room // 2  #332 (line in Coconut source)
    of_table = max(half, room - len(column))  #333 (line in Coconut source)
    of_column = max(room - half, room - len(table))  #334 (line in Coconut source)
    return f"{table[:of_table]}_{column[:of_column]}_fkey" if len(table) + len(column) > room else (  #335 (line in Coconut source)
        f"{table}_{column}_fkey")  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refName)  #326 (line in Coconut source)


def _wanted_column(definition: EntityDef, field: FieldDef) -> Column:  #340 (line in Coconut source)
    return Column(  #341 (line in Coconut source)
        field.fieldDB,  #342 (line in Coconut source)
        field.fieldNullable,  #343 (line in Coconut source)
        showSqlType(field.fieldSqlType),  #344 (line in Coconut source)
        field.fieldDefault,  #345 (line in Coconut source)
        (fmap)(_coconut_partial(_reference, definition, field), field.fieldReference))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted_column)  #340 (line in Coconut source)


def _reference(definition: EntityDef, field: FieldDef, entity: type) -> ColumnReference:  #350 (line in Coconut source)
    referred = entityDef(entity)  #351 (line in Coconut source)
    return ColumnReference(  #352 (line in Coconut source)
        referred.entityDB,  #353 (line in Coconut source)
        refName(definition.entityDB, field.fieldDB),  #354 (line in Coconut source)
        _names((key.fieldDB for key in getEntityKeyFields(referred))),  #355 (line in Coconut source)
        _action_letter(field.fieldOnDelete),  #356 (line in Coconut source)
        _action_letter(field.fieldOnUpdate))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #350 (line in Coconut source)


def _names(names: _coconut.typing.Iterable[str]) -> str:  #361 (line in Coconut source)
    return ",".join(map(escape, names))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_names)  #361 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def _default(default: Maybe[str]) -> str:  #364 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("", (_coconut_left_section(_coconut.operator.add, " DEFAULT ")), default)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default)  #364 (line in Coconut source)


def _column_sql(column: Column) -> str:  #367 (line in Coconut source)
    null = "NULL" if column.cNull else "NOT NULL"  #368 (line in Coconut source)
    return f"{escape(column.cName)} {column.cSqlType} {null}{_default(column.cDefault)}"  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_column_sql)  #367 (line in Coconut source)


def _add_reference(table: str, column: Column) -> CautiousMigration:  #372 (line in Coconut source)
    return [(  #375 (line in Coconut source)
            False,  #374 (line in Coconut source)
            f"{_alter(table)} ADD CONSTRAINT {escape(found.crConstraintName)} FOREIGN KEY({escape(column.cName)}) "  #375 (line in Coconut source)
            + f"REFERENCES {escape(found.crTableName)}({found.crColumns})"  #376 (line in Coconut source)
            + _action_sql("DELETE", found.crOnDelete)  #377 (line in Coconut source)
            + _action_sql("UPDATE", found.crOnUpdate))  #378 (line in Coconut source)
        for found in column.cReference]  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_reference)  #372 (line in Coconut source)


def _action_sql(event: str, letter: str) -> str:  #384 (line in Coconut source)
    return f" ON {event} {_ACTIONS[letter]}" if letter in _ACTIONS else ""  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_action_sql)  #384 (line in Coconut source)


def _alter(table: str) -> str:  #388 (line in Coconut source)
    return f"ALTER TABLE {escape(table)}"  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alter)  #388 (line in Coconut source)


def _add_unique(table: str, name: str, columns: _coconut.typing.Iterable[str]) -> (_coconut.typing.Tuple[bool, str]):  #391 (line in Coconut source)
    return (False, f"{_alter(table)} ADD CONSTRAINT {escape(name)} UNIQUE({_names(columns)})")  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_unique)  #391 (line in Coconut source)


def _uniques(definition: EntityDef) -> T.List[(_coconut.typing.Tuple[str, T.List[str]])]:  #395 (line in Coconut source)
    return [(found.uniqueDBName, [name for _, name in found.uniqueFields])  #396 (line in Coconut source)
        for found in definition.entityUniques]  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uniques)  #395 (line in Coconut source)


def creation(definition: EntityDef) -> CautiousMigration:  #401 (line in Coconut source)
    """
    -- what makes a table that isn't there: first the table, then the keys that
    --  it refers to others with, since those might not be there yet
    """  #405 (line in Coconut source)
    columns = [_wanted_column(definition, field) for field in definition.entityFields]  #406 (line in Coconut source)
    rows = ",".join(map(_column_sql, columns))  #407 (line in Coconut source)
    table = definition.entityDB  #408 (line in Coconut source)
    _coconut_case_match_to_2 = definition.entityId  #409 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #410 (line in Coconut source)
    if TYPE_CHECKING:  #410 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #410 (line in Coconut source)
        _coconut_match_set_name_field = _coconut.unmatched  #410 (line in Coconut source)
        field = _coconut.unmatched  #410 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #410 (line in Coconut source)
        _coconut_match_temp_71 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        if _coconut_match_temp_71 is not None:  #410 (line in Coconut source)
            _coconut_match_set_name_field = _coconut_match_temp_71[0]  #410 (line in Coconut source)
            _coconut_case_match_check_2 = True  #410 (line in Coconut source)
    if _coconut_case_match_check_2:  #410 (line in Coconut source)
        field = _coconut_match_set_name_field  #410 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #410 (line in Coconut source)
        if TYPE_CHECKING:  #410 (line in Coconut source)
            assert _coconut.isinstance(definition.entityId, Just)  #410 (line in Coconut source)
        contents = ",".join([_key_sql(field), *([rows,] if rows else [])])  #410 (line in Coconut source)
    else:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #411 (line in Coconut source)
            assert not _coconut.isinstance(definition.entityId, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #411 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #411 (line in Coconut source)
            _coconut_match_temp_72 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #411 (line in Coconut source)
            if _coconut_match_temp_72 is not None:  #411 (line in Coconut source)
                _coconut_case_match_check_2 = True  #411 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                assert _coconut.isinstance(definition.entityId, Nothing)  #411 (line in Coconut source)
            contents = f"{rows},PRIMARY KEY ({_names((key.fieldDB for key in definition.entityPrimary))})"  #411 (line in Coconut source)
        else:  #409 (line in Coconut source)
            if TYPE_CHECKING:  #409 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #409 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #409 (line in Coconut source)
                    _coconut.match_already_handled()  #409 (line in Coconut source)
                else:  #409 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #409 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #409 (line in Coconut source)

            if _coconut_case_match_check_2 is False:  #409 (line in Coconut source)
                raise _coconut_MatchError('contents = match definition.entityId:', _coconut_case_match_to_2)  #409 (line in Coconut source)

    return [  #412 (line in Coconut source)
        # (whose capitals runMigration goes by)
        (False, f"CREATe TABLE {escape(table)}({contents})"),  #414 (line in Coconut source)
        *(_add_unique(table, name, names) for name, names in _uniques(definition)),  #415 (line in Coconut source)
        *(step for column in columns for step in _add_reference(table, column))]  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(creation)  #401 (line in Coconut source)


def _key_sql(field: FieldDef) -> str:  #420 (line in Coconut source)
    # (whose values are from a sequence, if there's no other default)

    serial = (  #422 (line in Coconut source)
        (isinstance)(field.fieldSqlType, SqlInt64) and  #423 (line in Coconut source)
        (isinstance)(field.fieldDefault, Nothing))  #424 (line in Coconut source)
    tp = "SERIAL8" if serial else showSqlType(field.fieldSqlType)  #426 (line in Coconut source)
    return f"{escape(field.fieldDB)} {tp} PRIMARY KEY{_default(field.fieldDefault)}"  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_sql)  #420 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def migration(conn: Connection, definition: EntityDef) -> IO[CautiousMigration]:  #430 (line in Coconut source)
    """
    -- (Haskell's migrateStructured) what makes a table be as its definition says
    """  #433 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #434 (line in Coconut source)
        lambda: _changes(  #435 (line in Coconut source)
            definition,  #436 (line in Coconut source)
            _columns(conn, definition.entityDB),  #437 (line in Coconut source)
            _existing_uniques(conn, definition.entityDB))  #438 (line in Coconut source)
        if _exists(conn, definition.entityDB)  #440 (line in Coconut source)
        else creation(definition))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(migration)  #430 (line in Coconut source)


def _exists(conn: Connection, table: str) -> bool:  #445 (line in Coconut source)
    return bool(unIO(query(  #446 (line in Coconut source)
        str,  #447 (line in Coconut source)
        conn,  #448 (line in Coconut source)
        "SELECT tablename::text FROM pg_catalog.pg_tables WHERE schemaname=current_schema() AND tablename=?",  #449 (line in Coconut source)
        [table,])))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #445 (line in Coconut source)


if TYPE_CHECKING:  #454 (line in Coconut source)
    _ColumnRow = _coconut.TypeAliasType("_ColumnRow", '(_coconut.typing.Tuple[str, bool, str, _coconut.typing.Optional[str], _coconut.typing.Optional[int], _coconut.typing.Optional[int], _coconut.typing.Optional[int]])')  # type: _coconut.typing.TypeAlias  #454 (line in Coconut source)
else:  #454 (line in Coconut source)
    _ColumnRow = _coconut_type_alias('_ColumnRow', '(_coconut.typing.Tuple[str, bool, str, _coconut.typing.Optional[str], _coconut.typing.Optional[int], _coconut.typing.Optional[int], _coconut.typing.Optional[int]])', _coconut.globals())  #454 (line in Coconut source)



def _columns(conn: Connection, table: str) -> T.List[Column]:  #457 (line in Coconut source)
    """The columns that a table has, with their foreign keys."""  #458 (line in Coconut source)
    _coconut_where_references_0 = _references(conn, table)  #476 (line in Coconut source)


    return [  #459 (line in Coconut source)
        Column(  #460 (line in Coconut source)
            name,  #461 (line in Coconut source)
            null,  #462 (line in Coconut source)
            _type_name(tp, length, precision, scale),  #463 (line in Coconut source)
            nothing if default is None else Just(_without_casts(default)),  #464 (line in Coconut source)
            _coconut_where_references_0.get(name, nothing))  #465 (line in Coconut source)
        for name, null, tp, default, length, precision, scale in unIO(query(  #467 (line in Coconut source)
            _ColumnRow,  #468 (line in Coconut source)
            conn,  #469 (line in Coconut source)
            "SELECT column_name::text, is_nullable = 'YES', COALESCE(domain_name, udt_name)::text, column_default::text, "  #470 (line in Coconut source)
            + "character_maximum_length::int, numeric_precision::int, numeric_scale::int FROM information_schema.columns "  #471 (line in Coconut source)
            + "WHERE table_schema=current_schema() AND table_name=? ORDER BY ordinal_position",  #472 (line in Coconut source)
            [table,]))]  #473 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_columns)  #457 (line in Coconut source)


def _type_name(tp: str, length: _coconut.typing.Optional[int], precision: _coconut.typing.Optional[int], scale: _coconut.typing.Optional[int]) -> str:  #479 (line in Coconut source)
    return (f"{tp}({length})" if length is not None else  #480 (line in Coconut source)
        f"numeric({precision},{scale})" if tp == "numeric" and precision is not None else  #481 (line in Coconut source)
        tp[1:] + "[]" if tp.startswith("_") else tp)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_name)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def _without_casts(default: str) -> str:  #486 (line in Coconut source)
    """A default as it was given, more or less: 'a' is 'a'::character varying."""  #487 (line in Coconut source)
    return _coconut_tail_call_of(default.removesuffix("::character varying").removesuffix)("::text")  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_casts)  #486 (line in Coconut source)


if TYPE_CHECKING:  #491 (line in Coconut source)
    _ReferenceRow = _coconut.TypeAliasType("_ReferenceRow", '(_coconut.typing.Tuple[str, str, str, str, str, str])')  # type: _coconut.typing.TypeAlias  #491 (line in Coconut source)
else:  #491 (line in Coconut source)
    _ReferenceRow = _coconut_type_alias('_ReferenceRow', '(_coconut.typing.Tuple[str, str, str, str, str, str])', _coconut.globals())  #491 (line in Coconut source)



def _references(conn: Connection, table: str) -> T.Mapping[str, Maybe[ColumnReference]]:  #494 (line in Coconut source)
    """The foreign keys that a migration made, by their columns."""  #495 (line in Coconut source)
    return {  #496 (line in Coconut source)
        column: Just(ColumnReference(referred, name, escape(key), on_delete, on_update))  #497 (line in Coconut source)
        for column, name, referred, key, on_delete, on_update in unIO(query(  #498 (line in Coconut source)
            _ReferenceRow,  #499 (line in Coconut source)
            conn,  #500 (line in Coconut source)
            "SELECT a.attname::text, c.conname::text, t.relname::text, k.attname::text, c.confdeltype::text, c.confupdtype::text "  #501 (line in Coconut source)
            + "FROM pg_constraint c JOIN pg_class s ON s.oid = c.conrelid JOIN pg_class t ON t.oid = c.confrelid "  #502 (line in Coconut source)
            + "JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = c.conkey[1] "  #503 (line in Coconut source)
            + "JOIN pg_attribute k ON k.attrelid = c.confrelid AND k.attnum = c.confkey[1] "  #504 (line in Coconut source)
            + "JOIN pg_namespace n ON n.oid = s.relnamespace "  #505 (line in Coconut source)
            + "WHERE c.contype = 'f' AND array_length(c.conkey, 1) = 1 AND n.nspname = current_schema() AND s.relname = ?",  #506 (line in Coconut source)
            [table,]))  #507 (line in Coconut source)
        if name == refName(table, column)}  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_references)  #494 (line in Coconut source)


if TYPE_CHECKING:  #513 (line in Coconut source)
    _UniqueRow = _coconut.TypeAliasType("_UniqueRow", '(_coconut.typing.Tuple[str, str])')  # type: _coconut.typing.TypeAlias  #513 (line in Coconut source)
else:  #513 (line in Coconut source)
    _UniqueRow = _coconut_type_alias('_UniqueRow', '(_coconut.typing.Tuple[str, str])', _coconut.globals())  #513 (line in Coconut source)



def _existing_uniques(conn: Connection, table: str) -> T.Mapping[str, T.List[str]]:  #516 (line in Coconut source)
    return (collectby)(_coconut.operator.itemgetter((0)), unIO(query(  #517 (line in Coconut source)
        _UniqueRow,  #518 (line in Coconut source)
        conn,  #519 (line in Coconut source)
        "SELECT c.conname::text, a.attname::text FROM pg_constraint c JOIN pg_class s ON s.oid = c.conrelid "  #520 (line in Coconut source)
        + "JOIN pg_namespace n ON n.oid = s.relnamespace "  #521 (line in Coconut source)
        + "JOIN pg_attribute a ON a.attrelid = c.conrelid AND a.attnum = ANY (c.conkey) "  #522 (line in Coconut source)
        + "WHERE c.contype = 'u' AND n.nspname = current_schema() AND s.relname = ?",  #523 (line in Coconut source)
        [table,]))  #524 (line in Coconut source)
        , value_func=_coconut.operator.itemgetter((1)))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_existing_uniques)  #516 (line in Coconut source)


def _changes(  #528 (line in Coconut source)
    definition: EntityDef,  #529 (line in Coconut source)
    old: T.List[Column],  #530 (line in Coconut source)
    old_uniques: T.Mapping[str, T.List[str]]  #531 (line in Coconut source)
    ) -> CautiousMigration:  #532 (line in Coconut source)
    table = definition.entityDB  #533 (line in Coconut source)
    before = {column.cName: column for column in old}  #534 (line in Coconut source)
    keys = [_wanted_column(definition, field) for field in definition.entityId]  #535 (line in Coconut source)
    wanted = [_wanted_column(definition, field) for field in definition.entityFields]  #536 (line in Coconut source)
    names = {column.cName for column in keys + wanted}  #537 (line in Coconut source)
    uniques = dict(_uniques(definition))  #538 (line in Coconut source)
    return [*(  #539 (line in Coconut source)
            step  #541 (line in Coconut source)
            for key in keys  #542 (line in Coconut source)
            if key.cName in before  #543 (line in Coconut source)
            for step in _alterations(table, key, before[key.cName])), *(  #544 (line in Coconut source)
            step  #547 (line in Coconut source)
            for column in wanted  #548 (line in Coconut source)
            for step in (  #549 (line in Coconut source)
                _alterations(table, column, before[column.cName])  #550 (line in Coconut source)
                if column.cName in before  #551 (line in Coconut source)
                else [  #552 (line in Coconut source)
                    (False, f"{_alter(table)} ADD COLUMN {_column_sql(column)}"),  #553 (line in Coconut source)
                    *_add_reference(table, column)])), *((  #554 (line in Coconut source)
                name not in definition.entitySafeToRemove,  #560 (line in Coconut source)
                f"{_alter(table)} DROP COLUMN {escape(name)}")  #561 (line in Coconut source)
            for name in before  #563 (line in Coconut source)
            if name not in names), *(  #564 (line in Coconut source)
            # (as in Haskell, one whose name says so is somebody's own)
            (False, f"{_alter(table)} DROP CONSTRAINT {escape(name)}")  #568 (line in Coconut source)
            for name, columns in old_uniques.items()  #569 (line in Coconut source)
            if not name.startswith("__manual_") and sorted(  #570 (line in Coconut source)
                uniques.get(name, [])  #571 (line in Coconut source)
            ) != sorted(columns)  #572 (line in Coconut source)
            # (which goes with its column)
            and (name in uniques or all((column in names for column in columns)))), *(  #574 (line in Coconut source)
            _add_unique(table, name, columns)  #577 (line in Coconut source)
            for name, columns in uniques.items()  #578 (line in Coconut source)
            if sorted(old_uniques.get(name, [])) != sorted(columns))]  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changes)  #528 (line in Coconut source)


def _alterations(table: str, new: Column, old: Column) -> CautiousMigration:  #584 (line in Coconut source)
    """What makes a column be as it should."""  #585 (line in Coconut source)
    same_reference = new.cReference == old.cReference  #586 (line in Coconut source)
    _coconut_where_column_0 = f"{_alter(table)} ALTER COLUMN {escape(new.cName)}"  #600 (line in Coconut source)


    return [*(  #587 (line in Coconut source)
            (False, f"{_alter(table)} DROP CONSTRAINT {escape(found.crConstraintName)}")  #589 (line in Coconut source)
            for found in old.cReference  #590 (line in Coconut source)
            if not same_reference),  #591 (line in Coconut source)
        *((False, step) for step in (  #593 (line in Coconut source)
            *_default_changes(_coconut_where_column_0, new, old),  #594 (line in Coconut source)
            *_null_changes(table, _coconut_where_column_0, new, old),  #595 (line in Coconut source)
            *_type_changes(_coconut_where_column_0, new, old))),  #596 (line in Coconut source)
        *([] if same_reference else _add_reference(table, new))]  #598 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alterations)  #584 (line in Coconut source)


def _default_changes(column: str, new: Column, old: Column) -> T.List[str]:  #603 (line in Coconut source)
    _coconut_case_match_to_3 = (new.cDefault, old.cDefault)  #604 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #605 (line in Coconut source)
    if not TYPE_CHECKING:  #605 (line in Coconut source)
        _coconut_case_fact_2 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #605 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #605 (line in Coconut source)
        if TYPE_CHECKING:  #605 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #605 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #605 (line in Coconut source)
            _coconut_match_set_name_default = _coconut.unmatched  #605 (line in Coconut source)
            default = _coconut.unmatched  #605 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #605 (line in Coconut source)
            _coconut_match_temp_73 = _coconut_case_match_to_3[1]  #605 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_73, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #605 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_fields(_coconut_match_temp_73, Just, 'Just', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
                if _coconut_match_temp_74 is not None:  #605 (line in Coconut source)
                    _coconut_match_set_name_default = _coconut_match_temp_74[0]  #605 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #605 (line in Coconut source)
        if _coconut_case_match_check_3:  #605 (line in Coconut source)
            default = _coconut_match_set_name_default  #605 (line in Coconut source)
        if _coconut_case_match_check_3 and not (default.startswith("nextval")):  #605 (line in Coconut source)
            _coconut_case_match_check_3 = False  #605 (line in Coconut source)
            if not TYPE_CHECKING:  #605 (line in Coconut source)
                _coconut_case_fact_2 = _coconut.len(_coconut_case_match_to_3) if (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0)) else -1  #605 (line in Coconut source)

        if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #605 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(default))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #605 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #605 (line in Coconut source)
        if TYPE_CHECKING:  #605 (line in Coconut source)
            assert default.startswith("nextval")  #605 (line in Coconut source)
        return []  #605 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #606 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #606 (line in Coconut source)
            if not TYPE_CHECKING:  #606 (line in Coconut source)
                try:  #606 (line in Coconut source)
                    _coconut_match_temp_75 = wanted  #606 (line in Coconut source)
                except _coconut.NameError:  #606 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_sentinel  #606 (line in Coconut source)
            if TYPE_CHECKING:  #606 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #606 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #606 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut.unmatched  #606 (line in Coconut source)
                wanted = _coconut.unmatched  #606 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #606 (line in Coconut source)
                _coconut_match_set_name_wanted = _coconut_case_match_to_3[0]  #606 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #606 (line in Coconut source)
                if _coconut_case_match_to_3[1] == wanted:  #606 (line in Coconut source)
                    _coconut_case_match_check_3 = True  #606 (line in Coconut source)
            if not _coconut_case_match_check_3 and not TYPE_CHECKING:  #606 (line in Coconut source)
                wanted = _coconut_match_temp_75  #606 (line in Coconut source)
                if _coconut_match_temp_75 is _coconut_sentinel:  #606 (line in Coconut source)
                    del wanted  #606 (line in Coconut source)
            if _coconut_case_match_check_3:  #606 (line in Coconut source)
                wanted = _coconut_match_set_name_wanted  #606 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #606 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (wanted, ==wanted)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #606 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #606 (line in Coconut source)
            return []  #606 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #607 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #607 (line in Coconut source)
            if TYPE_CHECKING:  #607 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #607 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #607 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #607 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_case_match_to_3[0]  #607 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #607 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #607 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #607 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #607 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #607 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #607 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #607 (line in Coconut source)
            return [f"{column} DROP DEFAULT",]  #607 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #608 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_2 == 2:  #608 (line in Coconut source)
            if TYPE_CHECKING:  #608 (line in Coconut source)
                _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #608 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_3[0], _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #608 (line in Coconut source)
                _coconut_case_match_to_3 = (_coconut_case_match_to_3[0], _coconut_case_match_to_3[1])  #608 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_3,)))  #608 (line in Coconut source)
                _coconut_match_set_name_default = _coconut.unmatched  #608 (line in Coconut source)
                default = _coconut.unmatched  #608 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_3) == 2):  #608 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_case_match_to_3[0]  #608 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #608 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, Just, 'Just', 1)  # type: _coconut_matched_fields  #608 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #608 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_79[0]  #608 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #608 (line in Coconut source)
            if _coconut_case_match_check_3:  #608 (line in Coconut source)
                default = _coconut_match_set_name_default  #608 (line in Coconut source)
            if _coconut_case_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_3, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_3, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_3, _coconut.str_like_types)):  #608 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(default), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #608 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #608 (line in Coconut source)
            return [f"{column} SET DEFAULT {default}",]  #608 (line in Coconut source)


    if TYPE_CHECKING:  #611 (line in Coconut source)
        default = _coconut_sentinel  #611 (line in Coconut source)
    raise _coconut_MatchError('match (new.cDefault, old.cDefault):', _coconut_case_match_to_3)  #604 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_default_changes)  #603 (line in Coconut source)


def _null_changes(table: str, column: str, new: Column, old: Column) -> T.List[str]:  #611 (line in Coconut source)
    _coconut_where_name_0 = escape(new.cName)  #621 (line in Coconut source)


    _coconut_case_match_to_4 = (new.cNull, old.cNull, new.cDefault)  #612 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #613 (line in Coconut source)
    if not TYPE_CHECKING:  #613 (line in Coconut source)
        _coconut_case_fact_3 = _coconut.len(_coconut_case_match_to_4) if (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0)) else -1  #613 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_3 == 3:  #613 (line in Coconut source)
        if TYPE_CHECKING:  #613 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #613 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #613 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is True) and (_coconut_case_match_to_4[1] is False):  #613 (line in Coconut source)
            _coconut_case_match_check_4 = True  #613 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #613 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #613 (line in Coconut source)
    if _coconut_case_match_check_4 is True:  #613 (line in Coconut source)
        return [f"{column} DROP NOT NULL",]  #613 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #614 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3 == 3:  #614 (line in Coconut source)
            if TYPE_CHECKING:  #614 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #614 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #614 (line in Coconut source)
                _coconut_match_set_name_default = _coconut.unmatched  #614 (line in Coconut source)
                default = _coconut.unmatched  #614 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is False) and (_coconut_case_match_to_4[1] is True):  #614 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_case_match_to_4[2]  #614 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #614 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, Just, 'Just', 1)  # type: _coconut_matched_fields  #614 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #614 (line in Coconut source)
                        _coconut_match_set_name_default = _coconut_match_temp_81[0]  #614 (line in Coconut source)
                        _coconut_case_match_check_4 = True  #614 (line in Coconut source)
            if _coconut_case_match_check_4:  #614 (line in Coconut source)
                default = _coconut_match_set_name_default  #614 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #614 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, Just(default))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #614 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #614 (line in Coconut source)
            return [f"UPDATE {escape(table)} SET {_coconut_where_name_0}={default} WHERE {_coconut_where_name_0} IS NULL",  #615 (line in Coconut source)
                f"{column} SET NOT NULL"]  #616 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #618 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_3 == 3:  #618 (line in Coconut source)
            if TYPE_CHECKING:  #618 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #618 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_4[2], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #618 (line in Coconut source)
                _coconut_case_match_to_4 = (_coconut_case_match_to_4[0], _coconut_case_match_to_4[1], _coconut_case_match_to_4[2])  #618 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #618 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 3) and (_coconut_case_match_to_4[0] is False) and (_coconut_case_match_to_4[1] is True):  #618 (line in Coconut source)
                _coconut_case_match_check_4 = True  #618 (line in Coconut source)
            if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #618 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #618 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #618 (line in Coconut source)
            return [f"{column} SET NOT NULL",]  #618 (line in Coconut source)
    return []  #619 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_null_changes)  #611 (line in Coconut source)


def _type_changes(column: str, new: Column, old: Column) -> T.List[str]:  #624 (line in Coconut source)
    _coconut_case_match_to_5 = (_normal_type(new.cSqlType), _normal_type(old.cSqlType))  #625 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #626 (line in Coconut source)
    if not TYPE_CHECKING:  #626 (line in Coconut source)
        _coconut_case_fact_4 = _coconut.len(_coconut_case_match_to_5) if (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0)) else -1  #626 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_4 == 2:  #626 (line in Coconut source)
        if not TYPE_CHECKING:  #626 (line in Coconut source)
            try:  #626 (line in Coconut source)
                _coconut_match_temp_82 = tp  #626 (line in Coconut source)
            except _coconut.NameError:  #626 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_sentinel  #626 (line in Coconut source)
        if TYPE_CHECKING:  #626 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #626 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #626 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut.unmatched  #626 (line in Coconut source)
            tp = _coconut.unmatched  #626 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #626 (line in Coconut source)
            _coconut_match_set_name_tp = _coconut_case_match_to_5[0]  #626 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #626 (line in Coconut source)
            if _coconut_case_match_to_5[1] == tp:  #626 (line in Coconut source)
                _coconut_case_match_check_5 = True  #626 (line in Coconut source)
        if not _coconut_case_match_check_5 and not TYPE_CHECKING:  #626 (line in Coconut source)
            tp = _coconut_match_temp_82  #626 (line in Coconut source)
            if _coconut_match_temp_82 is _coconut_sentinel:  #626 (line in Coconut source)
                del tp  #626 (line in Coconut source)
        if _coconut_case_match_check_5:  #626 (line in Coconut source)
            tp = _coconut_match_set_name_tp  #626 (line in Coconut source)
        if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types)):  #626 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (tp, ==tp)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #626 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #626 (line in Coconut source)
        return []  #626 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #627 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_4 == 2:  #627 (line in Coconut source)
            if TYPE_CHECKING:  #627 (line in Coconut source)
                _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #627 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_5,)))  #627 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_5, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_5) == 2):  #627 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_case_match_to_5[0]  #627 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_case_match_to_5[1]  #627 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_83, _coconut.list) or _coconut.isinstance(_coconut_match_temp_83, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_83, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_83) == 3) and (_coconut_match_temp_83[0] == "timestamptz") and ((_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list) or _coconut.isinstance(_coconut_match_temp_84, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_84, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_84) == 3) and (_coconut_match_temp_84[0] == "timestamp"):  #627 (line in Coconut source)
                    _coconut_case_match_check_5 = True  #627 (line in Coconut source)
            if _coconut_case_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_5, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_5, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_5, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_83, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_83, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_83, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_84, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_84, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_84, _coconut.str_like_types)):  #627 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (("timestamptz", _, _), ("timestamp", _, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #627 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #627 (line in Coconut source)
            return [f"{column} TYPE {new.cSqlType} USING {escape(new.cName)} AT TIME ZONE 'UTC'",]  #628 (line in Coconut source)
    return [f"{column} TYPE {new.cSqlType}",]  #630 (line in Coconut source)


# (and a VARCHAR without a length is TEXT)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_changes)  #624 (line in Coconut source)


_SAME_TYPES: dict[str, str] = {  #634 (line in Coconut source)
    "text": "varchar",  #635 (line in Coconut source)
    "character varying": "varchar",  #636 (line in Coconut source)
    "character": "bpchar",  #637 (line in Coconut source)
    "char": "bpchar",  #638 (line in Coconut source)
    "smallint": "int2",  #639 (line in Coconut source)
    "integer": "int4",  #640 (line in Coconut source)
    "int": "int4",  #641 (line in Coconut source)
    "serial": "int4",  #642 (line in Coconut source)
    "bigint": "int8",  #643 (line in Coconut source)
    "bigserial": "int8",  #644 (line in Coconut source)
    "serial8": "int8",  #645 (line in Coconut source)
    "real": "float4",  #646 (line in Coconut source)
    "double precision": "float8",  #647 (line in Coconut source)
    "decimal": "numeric",  #648 (line in Coconut source)
    "boolean": "bool",  #649 (line in Coconut source)
    "time without time zone": "time",  #650 (line in Coconut source)
    "time with time zone": "timetz",  #651 (line in Coconut source)
    "timestamp without time zone": "timestamp",  #652 (line in Coconut source)
    "timestamp with time zone": "timestamptz"}  #653 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #634 (line in Coconut source)


_TYPE = _re.compile(r"(.*?)\s*(\([^)]*\))?\s*((?:\[\])?)")  #657 (line in Coconut source)


def _normal_type(name: str) -> (_coconut.typing.Tuple[str, str, str]):  #660 (line in Coconut source)
    """A type without what can be written in other ways: its name, size, and whether it's an array."""  #661 (line in Coconut source)
    _coconut_where_base_0, _coconut_where_size_0, _coconut_where_array_0 = T.cast(T.Any, _TYPE.fullmatch(name.lower())).groups()  #663 (line in Coconut source)


    return (str(_SAME_TYPES.get(_coconut_where_base_0, _coconut_where_base_0)), (("" if _coconut_where_size_0 is None else _coconut_where_size_0)).replace(" ", ""), _coconut_where_array_0)  #662 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_normal_type)  #660 (line in Coconut source)


__all__ = [  #666 (line in Coconut source)
    "toParameter",  #667 (line in Coconut source)
    "fromColumn",  #668 (line in Coconut source)
    "convertedRow",  #669 (line in Coconut source)
    "resultFields",  #670 (line in Coconut source)
    "PgInterval",  #671 (line in Coconut source)
    "PostgresArray",  #672 (line in Coconut source)
    "escape",  #673 (line in Coconut source)
    "showSqlType",  #674 (line in Coconut source)
    "ColumnReference",  #675 (line in Coconut source)
    "Column",  #676 (line in Coconut source)
    "maximumIdentifierLength",  #677 (line in Coconut source)
    "refName",  #678 (line in Coconut source)
    "creation",  #679 (line in Coconut source)
    "migration"]  #680 (line in Coconut source)
