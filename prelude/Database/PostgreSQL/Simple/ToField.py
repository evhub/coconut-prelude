#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x12ec53f4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/ToField.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.ToField: what a value is as a parameter of a
query.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from decimal import Decimal as _Decimal  #7 (line in Coconut source)

from prelude.base.classes import noInstance  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.newtype import Wrapper  #11 (line in Coconut source)
from prelude.base.rows import Dialect  #12 (line in Coconut source)
from prelude.base.rows import to_row  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.Data.Aeson import Value  #14 (line in Coconut source)
from prelude.Data.Aeson import encode  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #15 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #16 (line in Coconut source)
from prelude.Data.Time import Day  #17 (line in Coconut source)
from prelude.Data.Time import LocalTime  #17 (line in Coconut source)
from prelude.Data.Time import NominalDiffTime  #17 (line in Coconut source)
from prelude.Data.Time import TimeOfDay  #17 (line in Coconut source)
from prelude.Data.Time import UTCTime  #17 (line in Coconut source)
from prelude.Data.Time import ZonedTime  #17 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #20 (line in Coconut source)
from prelude.Data.UUID import UUID  #21 (line in Coconut source)
from prelude.Data.UUID import toASCIIBytes  #21 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Action  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Escape  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import EscapeByteA  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import EscapeIdentifier  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Many  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Plain  #22 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import Unbounded  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import calendarDiffTimeToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import dayToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import localTimeToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import nominalDiffTimeToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import timeOfDayToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import unboundedToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import utcTimeToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Time import zonedTimeToBuilder  #25 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Binary  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Default  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Identifier  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import In  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Null  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Oid  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import PGArray  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import QualifiedIdentifier  #36 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Values  #36 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    def toField(x: T.Any) -> Action:  #41 (line in Coconut source)
        """
    toField :: ToField a => a -> Action
    -- overridden by the __toPGField__ method; a Maybe or an Optional can be
    --  NULL, bytes are a bytea, a list is an array, one of Aeson's Values is
    --  JSON, a newtype is what's in it, and a constructor without fields is
    --  its name
    """  #41 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, CI, 'CI', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Identifier, 'Identifier', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, QualifiedIdentifier, 'QualifiedIdentifier', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, QualifiedIdentifier, 'QualifiedIdentifier', 2)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, In, 'In', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, PGArray, 'PGArray', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
        _coconut_case_x_0 = x  #50 (line in Coconut source)
        if (defines)(_coconut_case_x_0, "__toPGField__"):  #50 (line in Coconut source)
            return method(_coconut_case_x_0, "__toPGField__")()  #50 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Action, _coconut.typing.cast(Action, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #51 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #51 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #51 (line in Coconut source)
            return _coconut_case_x_1  #51 (line in Coconut source)
        if _coconut.isinstance(x, bool):  #52 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #52 (line in Coconut source)
            return Plain(b"true" if _coconut_case_x_2 else b"false")  #52 (line in Coconut source)
        if _coconut.isinstance(x, int):  #53 (line in Coconut source)
            _coconut_case_x_3 = _coconut_sentinel  #53 (line in Coconut source)
            return Plain(_number(str(int(_coconut_case_x_3))))  #53 (line in Coconut source)
        if _coconut.isinstance(x, float):  #54 (line in Coconut source)
            _coconut_case_x_4 = _coconut_sentinel  #54 (line in Coconut source)
            return Plain(_float(_coconut_case_x_4))  #54 (line in Coconut source)
        if _coconut.isinstance(x, str):  #55 (line in Coconut source)
            _coconut_case_x_5 = _coconut_sentinel  #55 (line in Coconut source)
            return Escape(str(_coconut_case_x_5).encode())  #55 (line in Coconut source)
        _coconut_case_item_0 = x  #56 (line in Coconut source)
        if _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_x_6 = _coconut_sentinel  #56 (line in Coconut source)
            return EscapeByteA(bytes(_coconut_case_x_6))  #56 (line in Coconut source)
        _coconut_case_x_7 = _coconut_sentinel  #57 (line in Coconut source)
        if _coconut_case_x_7 is None or (isinstance)(_coconut_case_x_7, (Nothing, Null)):  #57 (line in Coconut source)
            return Plain(b"null")  #57 (line in Coconut source)
        if _coconut.isinstance(x, Just):  #58 (line in Coconut source)
            _coconut_case_x_8 = _coconut_sentinel  #58 (line in Coconut source)
            return toField(_coconut_case_x_8)  #58 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_TIMES, _coconut.typing.cast(_TIMES, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #59 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #59 (line in Coconut source)
            _coconut_case_x_9 = _coconut_sentinel  #59 (line in Coconut source)
            return Plain(_quoted(_time(_coconut_case_x_9)))  #59 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Default, _coconut.typing.cast(Default, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #60 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_2):  #60 (line in Coconut source)
            _coconut_case_x_10 = _coconut_sentinel  #60 (line in Coconut source)
            return Plain(b"default")  #60 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(Value, _coconut.typing.cast(Value, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #61 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_3):  #61 (line in Coconut source)
            _coconut_case_x_11 = _coconut_sentinel  #61 (line in Coconut source)
            return Escape(encode(_coconut_case_x_11))  #61 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(UUID, _coconut.typing.cast(UUID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #62 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_4):  #62 (line in Coconut source)
            _coconut_case_x_12 = _coconut_sentinel  #62 (line in Coconut source)
            return Plain(_quoted(toASCIIBytes(_coconut_case_x_12)))  #62 (line in Coconut source)
        _coconut_case_item_1 = x  #63 (line in Coconut source)
        if _coconut.bool():  #63 (line in Coconut source)
            _coconut_case_x_13 = _coconut_sentinel  #63 (line in Coconut source)
            return Escape(str(_coconut_case_x_13).encode())  #63 (line in Coconut source)
        if _coconut.isinstance(x, CI):  #64 (line in Coconut source)
            original = _coconut_sentinel  #64 (line in Coconut source)
            return toField(original)  #64 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(Oid, _coconut.typing.cast(Oid, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #65 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #65 (line in Coconut source)
            _coconut_case_x_14 = _coconut_sentinel  #65 (line in Coconut source)
            return Plain(b"%d" % _coconut_case_x_14.unwrap())  #65 (line in Coconut source)
        if _coconut.isinstance(x, Binary):  #66 (line in Coconut source)
            data_ = _coconut_sentinel  #66 (line in Coconut source)
            return EscapeByteA(bytes(data_))  #66 (line in Coconut source)
        if _coconut.isinstance(x, Identifier):  #67 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #67 (line in Coconut source)
            return EscapeIdentifier(_coconut_case_name_0.encode())  #67 (line in Coconut source)
        if _coconut.isinstance(x, QualifiedIdentifier) and _coconut.bool():  #68 (line in Coconut source)
            schema = _coconut_case_name_1 = _coconut_sentinel  #68 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(QualifiedIdentifier)(x))[0]  #68 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Just)  #68 (line in Coconut source)
            return Many([  #69 (line in Coconut source)
                    EscapeIdentifier(schema.encode()),  #71 (line in Coconut source)
                    Plain(b"."),  #72 (line in Coconut source)
                    EscapeIdentifier(_coconut_case_name_1.encode())])  #73 (line in Coconut source)
        if _coconut.isinstance(x, QualifiedIdentifier):  #76 (line in Coconut source)
            _coconut_case_name_2 = _coconut_sentinel  #76 (line in Coconut source)
            return EscapeIdentifier(_coconut_case_name_2.encode())  #76 (line in Coconut source)
        if _coconut.isinstance(x, In):  #78 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_sentinel  #77 (line in Coconut source)
            return Many(  #79 (line in Coconut source)
                [Plain(b"("), *_with_commas([toField(y) for y in _coconut_case_xs_0]), Plain(b")")]  #80 (line in Coconut source)
                ) if _coconut_case_xs_0 else (  #81 (line in Coconut source)
                Plain(b"(null)"))  #82 (line in Coconut source)
        if _coconut.isinstance(x, PGArray):  #84 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #84 (line in Coconut source)
            return _array(_coconut_case_xs_1)  #84 (line in Coconut source)
        if _coconut.isinstance(x, list):  #85 (line in Coconut source)
            _coconut_case_x_15 = _coconut_sentinel  #85 (line in Coconut source)
            return _array(_coconut_case_x_15)  #85 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(Values, _coconut.typing.cast(Values, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #86 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_6):  #86 (line in Coconut source)
            _coconut_case_x_16 = _coconut_sentinel  #86 (line in Coconut source)
            return _values(_coconut_case_x_16)  #86 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(Wrapper, _coconut.typing.cast(Wrapper, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #87 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_7):  #87 (line in Coconut source)
            _coconut_case_x_17 = _coconut_sentinel  #87 (line in Coconut source)
            return toField(_coconut_case_x_17.unwrap())  #87 (line in Coconut source)
        _coconut_case_x_18 = _coconut_sentinel  #88 (line in Coconut source)
        if getattr(_coconut_case_x_18, "_fields", None) == ():  #88 (line in Coconut source)
            return Escape(type(_coconut_case_x_18).__name__.encode())  #88 (line in Coconut source)
        _coconut_case_x_19 = _coconut_sentinel  #89 (line in Coconut source)
        return noInstance("ToField", _coconut_case_x_19)  #89 (line in Coconut source)


else:  #41 (line in Coconut source)
    @_coconut_tco  #41 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'Action'})  #41 (line in Coconut source)
    def toField(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #41 (line in Coconut source)
        """
    toField :: ToField a => a -> Action
    -- overridden by the __toPGField__ method; a Maybe or an Optional can be
    --  NULL, bytes are a bytea, a list is an array, one of Aeson's Values is
    --  JSON, a newtype is what's in it, and a constructor without fields is
    --  its name
    """  #41 (line in Coconut source)
        while True:  #41 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #41 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #41 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #41 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #41 (line in Coconut source)
            if not TYPE_CHECKING:  #41 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #41 (line in Coconut source)
            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #50 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #50 (line in Coconut source)
                    if not _coconut_match_kwargs:  #50 (line in Coconut source)
                        _coconut_match_check_0 = True  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    x = _coconut_match_set_name_x  #50 (line in Coconut source)
                    if (defines)(x, "__toPGField__"):  #50 (line in Coconut source)

                        return _coconut_tail_call_of(method(x, "__toPGField__"))()  #50 (line in Coconut source)
                    else:  #50 (line in Coconut source)
                        _coconut_match_check_0 = False  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #51 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_2, Action):  #51 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    x = _coconut_match_set_name_x  #51 (line in Coconut source)

                    return x  #51 (line in Coconut source)

            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #52 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_3, bool):  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_3  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_0 = True  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    x = _coconut_match_set_name_x  #52 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(b"true" if x else b"false")  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #53 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_4, int):  #53 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_0 = True  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    x = _coconut_match_set_name_x  #53 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(_number(str(int(x))))  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #54 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_5, float):  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5  #54 (line in Coconut source)
                        if not _coconut_match_kwargs:  #54 (line in Coconut source)
                            _coconut_match_check_0 = True  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(_float(x))  #54 (line in Coconut source)

            if not _coconut_match_check_0:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #55 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_6, str):  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6  #55 (line in Coconut source)
                        if not _coconut_match_kwargs:  #55 (line in Coconut source)
                            _coconut_match_check_0 = True  #55 (line in Coconut source)
                if _coconut_match_check_0:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)

                    return _coconut_tail_call_of(Escape)(str(x).encode())  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #56 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_7, (bytes, bytearray, memoryview)):  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_7  #56 (line in Coconut source)
                        if not _coconut_match_kwargs:  #56 (line in Coconut source)
                            _coconut_match_check_0 = True  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    x = _coconut_match_set_name_x  #56 (line in Coconut source)

                    return _coconut_tail_call_of(EscapeByteA)(bytes(x))  #56 (line in Coconut source)

            if not _coconut_match_check_0:  #57 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #57 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #57 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #57 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #57 (line in Coconut source)
                    if not _coconut_match_kwargs:  #57 (line in Coconut source)
                        _coconut_match_check_0 = True  #57 (line in Coconut source)
                if _coconut_match_check_0:  #57 (line in Coconut source)
                    x = _coconut_match_set_name_x  #57 (line in Coconut source)
                    if x is None or (isinstance)(x, (Nothing, Null)):  #57 (line in Coconut source)

                        return _coconut_tail_call_of(Plain)(b"null")  #57 (line in Coconut source)
                    else:  #57 (line in Coconut source)
                        _coconut_match_check_0 = False  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[0]  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #58 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                        if _coconut_match_temp_10 is not None:  #58 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[0]  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #58 (line in Coconut source)
                            _coconut_match_check_0 = None  #58 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)

                    try:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #58 (line in Coconut source)
                    except _coconut.NameError:  #58 (line in Coconut source)
                        _coconut_tre_check_0 = False  #58 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #58 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x,), {}  #58 (line in Coconut source)
                        continue  #58 (line in Coconut source)
                    else:  #58 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x)  #58 (line in Coconut source)


            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_11, _TIMES):  #59 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_11  #59 (line in Coconut source)
                        if not _coconut_match_kwargs:  #59 (line in Coconut source)
                            _coconut_match_check_0 = True  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(_quoted(_time(x)))  #59 (line in Coconut source)

            if not _coconut_match_check_0:  #60 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #60 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #60 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #60 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_12, Default):  #60 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_12  #60 (line in Coconut source)
                        if not _coconut_match_kwargs:  #60 (line in Coconut source)
                            _coconut_match_check_0 = True  #60 (line in Coconut source)
                if _coconut_match_check_0:  #60 (line in Coconut source)
                    x = _coconut_match_set_name_x  #60 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(b"default")  #60 (line in Coconut source)

            if not _coconut_match_check_0:  #61 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #61 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #61 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #61 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_13, Value):  #61 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13  #61 (line in Coconut source)
                        if not _coconut_match_kwargs:  #61 (line in Coconut source)
                            _coconut_match_check_0 = True  #61 (line in Coconut source)
                if _coconut_match_check_0:  #61 (line in Coconut source)
                    x = _coconut_match_set_name_x  #61 (line in Coconut source)

                    return _coconut_tail_call_of(Escape)(encode(x))  #61 (line in Coconut source)

            if not _coconut_match_check_0:  #62 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #62 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #62 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #62 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, UUID):  #62 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14  #62 (line in Coconut source)
                        if not _coconut_match_kwargs:  #62 (line in Coconut source)
                            _coconut_match_check_0 = True  #62 (line in Coconut source)
                if _coconut_match_check_0:  #62 (line in Coconut source)
                    x = _coconut_match_set_name_x  #62 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(_quoted(toASCIIBytes(x)))  #62 (line in Coconut source)

            if not _coconut_match_check_0:  #63 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #63 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #63 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #63 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_15, (Scientific, _Decimal)):  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_15  #63 (line in Coconut source)
                        if not _coconut_match_kwargs:  #63 (line in Coconut source)
                            _coconut_match_check_0 = True  #63 (line in Coconut source)
                if _coconut_match_check_0:  #63 (line in Coconut source)
                    x = _coconut_match_set_name_x  #63 (line in Coconut source)

                    return _coconut_tail_call_of(Escape)(str(x).encode())  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if _coconut_match_args_len == 1:  #64 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #64 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, CI if TYPE_CHECKING or _coconut_type(CI) is _coconut_type else _coconut_checkable(CI)):  #64 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, CI, 'CI', 2)  # type: _coconut_matched_fields  #64 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #64 (line in Coconut source)
                            _coconut_match_set_name_original = _coconut_match_temp_17[0]  #64 (line in Coconut source)
                            if not _coconut_match_kwargs:  #64 (line in Coconut source)
                                _coconut_match_check_0 = True  #64 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #64 (line in Coconut source)
                            _coconut_match_check_0 = None  #64 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_16, CI, 'CI', 2, ())  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    original = _coconut_match_set_name_original  #64 (line in Coconut source)

                    try:  #64 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #64 (line in Coconut source)
                    except _coconut.NameError:  #64 (line in Coconut source)
                        _coconut_tre_check_0 = False  #64 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #64 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (original,), {}  #64 (line in Coconut source)
                        continue  #64 (line in Coconut source)
                    else:  #64 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(original)  #64 (line in Coconut source)


            if not _coconut_match_check_0:  #65 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #65 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #65 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #65 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_18, Oid):  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18  #65 (line in Coconut source)
                        if not _coconut_match_kwargs:  #65 (line in Coconut source)
                            _coconut_match_check_0 = True  #65 (line in Coconut source)
                if _coconut_match_check_0:  #65 (line in Coconut source)
                    x = _coconut_match_set_name_x  #65 (line in Coconut source)

                    return _coconut_tail_call_of(Plain)(b"%d" % x.unwrap())  #65 (line in Coconut source)

            if not _coconut_match_check_0:  #66 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #66 (line in Coconut source)
                if _coconut_match_args_len == 1:  #66 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #66 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_19, Binary if TYPE_CHECKING or _coconut_type(Binary) is _coconut_type else _coconut_checkable(Binary)):  #66 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, Binary, 'Binary', 1)  # type: _coconut_matched_fields  #66 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #66 (line in Coconut source)
                            _coconut_match_set_name_data_ = _coconut_match_temp_20[0]  #66 (line in Coconut source)
                            if not _coconut_match_kwargs:  #66 (line in Coconut source)
                                _coconut_match_check_0 = True  #66 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #66 (line in Coconut source)
                            _coconut_match_check_0 = None  #66 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_19, Binary, 'Binary', 1, ())  #66 (line in Coconut source)
                if _coconut_match_check_0:  #66 (line in Coconut source)
                    data_ = _coconut_match_set_name_data_  #66 (line in Coconut source)

                    return _coconut_tail_call_of(EscapeByteA)(bytes(data_))  #66 (line in Coconut source)

            if not _coconut_match_check_0:  #67 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #67 (line in Coconut source)
                if _coconut_match_args_len == 1:  #67 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #67 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, Identifier if TYPE_CHECKING or _coconut_type(Identifier) is _coconut_type else _coconut_checkable(Identifier)):  #67 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, Identifier, 'Identifier', 1)  # type: _coconut_matched_fields  #67 (line in Coconut source)
                        if _coconut_match_temp_22 is not None:  #67 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_22[0]  #67 (line in Coconut source)
                            if not _coconut_match_kwargs:  #67 (line in Coconut source)
                                _coconut_match_check_0 = True  #67 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #67 (line in Coconut source)
                            _coconut_match_check_0 = None  #67 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, Identifier, 'Identifier', 1, ())  #67 (line in Coconut source)
                if _coconut_match_check_0:  #67 (line in Coconut source)
                    name = _coconut_match_set_name_name  #67 (line in Coconut source)

                    return _coconut_tail_call_of(EscapeIdentifier)(name.encode())  #67 (line in Coconut source)

            if not _coconut_match_check_0:  #68 (line in Coconut source)
                if not TYPE_CHECKING:  #68 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], QualifiedIdentifier if TYPE_CHECKING or _coconut_type(QualifiedIdentifier) is _coconut_type else _coconut_checkable(QualifiedIdentifier))) if _coconut_match_args_len == 1 else False  #68 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #68 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #68 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #68 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_args[0]  #68 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_23, QualifiedIdentifier if TYPE_CHECKING or _coconut_type(QualifiedIdentifier) is _coconut_type else _coconut_checkable(QualifiedIdentifier))):  #68 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_23, QualifiedIdentifier, 'QualifiedIdentifier', 2)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                            if _coconut_match_temp_0 is not None:  #68 (line in Coconut source)
                                _coconut_match_temp_24 = _coconut_match_temp_0[0]  #68 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_0[1]  #68 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #68 (line in Coconut source)
                                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #68 (line in Coconut source)
                                    if _coconut_match_temp_25 is not None:  #68 (line in Coconut source)
                                        _coconut_match_set_name_schema = _coconut_match_temp_25[0]  #68 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #68 (line in Coconut source)
                                            _coconut_match_check_0 = True  #68 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #68 (line in Coconut source)
                                        _coconut_match_check_0 = None  #68 (line in Coconut source)
                                        _coconut_match_left_out_0 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #68 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #68 (line in Coconut source)
                                _coconut_match_check_0 = None  #68 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_23, QualifiedIdentifier, 'QualifiedIdentifier', 2, ())  #68 (line in Coconut source)
                    if _coconut_match_check_0:  #68 (line in Coconut source)
                        schema = _coconut_match_set_name_schema  #68 (line in Coconut source)
                        name = _coconut_match_set_name_name  #68 (line in Coconut source)

                        return _coconut_tail_call_of(Many)([  #69 (line in Coconut source)
                                EscapeIdentifier(schema.encode()),  #71 (line in Coconut source)
                                Plain(b"."),  #72 (line in Coconut source)
                                EscapeIdentifier(name.encode())])  #73 (line in Coconut source)

            if not _coconut_match_check_0:  #76 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #76 (line in Coconut source)
                    _coconut_match_kwargs = _coconut_match_kwargs_store  #76 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #76 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_args[0]  #76 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, QualifiedIdentifier if TYPE_CHECKING or _coconut_type(QualifiedIdentifier) is _coconut_type else _coconut_checkable(QualifiedIdentifier))):  #76 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, QualifiedIdentifier, 'QualifiedIdentifier', 2) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_26 else _coconut_match_temp_26  # type: _coconut_matched_fields  #76 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #76 (line in Coconut source)
                                _coconut_match_set_name_name = _coconut_match_temp_27[1]  #76 (line in Coconut source)
                                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                                    _coconut_match_check_0 = True  #76 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #76 (line in Coconut source)
                                _coconut_match_check_0 = None  #76 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_26, QualifiedIdentifier, 'QualifiedIdentifier', 2, ())  #76 (line in Coconut source)
                    if _coconut_match_check_0:  #76 (line in Coconut source)
                        name = _coconut_match_set_name_name  #76 (line in Coconut source)

                        return _coconut_tail_call_of(EscapeIdentifier)(name.encode())  #76 (line in Coconut source)

            if not _coconut_match_check_0:  #77 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #77 (line in Coconut source)
                if _coconut_match_args_len == 1:  #77 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[0]  #77 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_28, In if TYPE_CHECKING or _coconut_type(  #77 (line in Coconut source)
                        In) is _coconut_type else _coconut_checkable(In)):  #78 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, In, 'In', 1)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #77 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_29[0]  #77 (line in Coconut source)
                            if not _coconut_match_kwargs:  #77 (line in Coconut source)
                                _coconut_match_check_0 = True  #77 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #77 (line in Coconut source)
                            _coconut_match_check_0 = None  #77 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_28, In, 'In', 1, ())  #77 (line in Coconut source)
                if _coconut_match_check_0:  #77 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #77 (line in Coconut source)

                    if xs:  #81 (line in Coconut source)
                        return _coconut_tail_call_of(Many)(  #79 (line in Coconut source)
                            [Plain(b"("), *_with_commas([toField(y) for y in xs]), Plain(b")")])  #80 (line in Coconut source)
                    return _coconut_tail_call_of(Plain)(b"(null)")  #82 (line in Coconut source)

            if not _coconut_match_check_0:  #84 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
                if _coconut_match_args_len == 1:  #84 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #84 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, PGArray if TYPE_CHECKING or _coconut_type(PGArray) is _coconut_type else _coconut_checkable(PGArray)):  #84 (line in Coconut source)
                        _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, PGArray, 'PGArray', 1)  # type: _coconut_matched_fields  #84 (line in Coconut source)
                        if _coconut_match_temp_31 is not None:  #84 (line in Coconut source)
                            _coconut_match_set_name_xs = _coconut_match_temp_31[0]  #84 (line in Coconut source)
                            if not _coconut_match_kwargs:  #84 (line in Coconut source)
                                _coconut_match_check_0 = True  #84 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #84 (line in Coconut source)
                            _coconut_match_check_0 = None  #84 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, PGArray, 'PGArray', 1, ())  #84 (line in Coconut source)
                if _coconut_match_check_0:  #84 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #84 (line in Coconut source)

                    return _coconut_tail_call_of(_array)(xs)  #84 (line in Coconut source)

            if not _coconut_match_check_0:  #85 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #85 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #85 (line in Coconut source)
                    _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #85 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_32, list):  #85 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_32  #85 (line in Coconut source)
                        if not _coconut_match_kwargs:  #85 (line in Coconut source)
                            _coconut_match_check_0 = True  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    x = _coconut_match_set_name_x  #85 (line in Coconut source)

                    return _coconut_tail_call_of(_array)(x)  #85 (line in Coconut source)

            if not _coconut_match_check_0:  #86 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #86 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #86 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #86 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_33, Values):  #86 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_33  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_0 = True  #86 (line in Coconut source)
                if _coconut_match_check_0:  #86 (line in Coconut source)
                    x = _coconut_match_set_name_x  #86 (line in Coconut source)

                    return _coconut_tail_call_of(_values)(x)  #86 (line in Coconut source)

            if not _coconut_match_check_0:  #87 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #87 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #87 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #87 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_34, Wrapper):  #87 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_0 = True  #87 (line in Coconut source)
                if _coconut_match_check_0:  #87 (line in Coconut source)
                    x = _coconut_match_set_name_x  #87 (line in Coconut source)

                    try:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = toField is _coconut_recursive_func_0  #87 (line in Coconut source)
                    except _coconut.NameError:  #87 (line in Coconut source)
                        _coconut_tre_check_0 = False  #87 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #87 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (x.unwrap(),), {}  #87 (line in Coconut source)
                        continue  #87 (line in Coconut source)
                    else:  #87 (line in Coconut source)
                        return _coconut_tail_call_of(toField)(x.unwrap())  #87 (line in Coconut source)


            if not _coconut_match_check_0:  #88 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #88 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #88 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_35  #88 (line in Coconut source)
                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)
                    x = _coconut_match_set_name_x  #88 (line in Coconut source)
                    if getattr(x, "_fields", None) == ():  #88 (line in Coconut source)

                        return _coconut_tail_call_of(Escape)(type(x).__name__.encode())  #88 (line in Coconut source)
                    else:  #88 (line in Coconut source)
                        _coconut_match_check_0 = False  #88 (line in Coconut source)

            if not _coconut_match_check_0:  #89 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #89 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  #89 (line in Coconut source)
                    if not _coconut_match_kwargs:  #89 (line in Coconut source)
                        _coconut_match_check_0 = True  #89 (line in Coconut source)
                if _coconut_match_check_0:  #89 (line in Coconut source)
                    x = _coconut_match_set_name_x  #89 (line in Coconut source)

                    return _coconut_tail_call_of(noInstance)("ToField", x)  #89 (line in Coconut source)



            if not _coconut_match_check_0:  #41 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def toField', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #41 (line in Coconut source)
            return None  #41 (line in Coconut source)

    _coconut_recursive_func_0 = toField  #41 (line in Coconut source)



_TIMES = (  #92 (line in Coconut source)
    UTCTime,  #93 (line in Coconut source)
    ZonedTime,  #94 (line in Coconut source)
    LocalTime,  #95 (line in Coconut source)
    Day,  #96 (line in Coconut source)
    TimeOfDay,  #97 (line in Coconut source)
    NominalDiffTime,  #98 (line in Coconut source)
    CalendarDiffTime,  #99 (line in Coconut source)
    Unbounded)  #100 (line in Coconut source)


if TYPE_CHECKING:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    def _time(t: T.Any) -> bytes:  #104 (line in Coconut source)

        _coconut_case_instance_8 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #106 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_8):  #106 (line in Coconut source)
            _coconut_case_t_0 = t  #106 (line in Coconut source)
            return utcTimeToBuilder(_coconut_case_t_0)  #106 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(ZonedTime, _coconut.typing.cast(ZonedTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_9):  #107 (line in Coconut source)
            _coconut_case_t_1 = t  #107 (line in Coconut source)
            return zonedTimeToBuilder(_coconut_case_t_1)  #107 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #108 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_10):  #108 (line in Coconut source)
            _coconut_case_t_2 = t  #108 (line in Coconut source)
            return localTimeToBuilder(_coconut_case_t_2)  #108 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(Day, _coconut.typing.cast(Day, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #109 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_11):  #109 (line in Coconut source)
            _coconut_case_t_3 = t  #109 (line in Coconut source)
            return dayToBuilder(_coconut_case_t_3)  #109 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(TimeOfDay, _coconut.typing.cast(TimeOfDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_12):  #110 (line in Coconut source)
            _coconut_case_t_4 = t  #110 (line in Coconut source)
            return timeOfDayToBuilder(_coconut_case_t_4)  #110 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(NominalDiffTime, _coconut.typing.cast(NominalDiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #111 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_13):  #111 (line in Coconut source)
            _coconut_case_t_5 = t  #111 (line in Coconut source)
            return nominalDiffTimeToBuilder(_coconut_case_t_5)  #111 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(CalendarDiffTime, _coconut.typing.cast(CalendarDiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #112 (line in Coconut source)
        if _coconut.is_instance(t, _coconut_case_instance_14):  #112 (line in Coconut source)
            _coconut_case_t_6 = t  #112 (line in Coconut source)
            return calendarDiffTimeToBuilder(_coconut_case_t_6)  #112 (line in Coconut source)
        return unboundedToBuilder(_time, t)  #113 (line in Coconut source)


else:  #104 (line in Coconut source)
    @_coconut_tco  #104 (line in Coconut source)
    @_coconut_match_params('0 t', {"t": 'T.Any', "return": 'bytes'})  #104 (line in Coconut source)
    def _time(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #104 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #104 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #104 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #104 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #104 (line in Coconut source)
        if not _coconut_match_check_1:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #106 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_37, UTCTime):  #106 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_37  #106 (line in Coconut source)
                    if not _coconut_match_kwargs:  #106 (line in Coconut source)
                        _coconut_match_check_1 = True  #106 (line in Coconut source)
            if _coconut_match_check_1:  #106 (line in Coconut source)
                t = _coconut_match_set_name_t  #106 (line in Coconut source)

                return _coconut_tail_call_of(utcTimeToBuilder)(t)  #106 (line in Coconut source)

        if not _coconut_match_check_1:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #107 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_38, ZonedTime):  #107 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_38  #107 (line in Coconut source)
                    if not _coconut_match_kwargs:  #107 (line in Coconut source)
                        _coconut_match_check_1 = True  #107 (line in Coconut source)
            if _coconut_match_check_1:  #107 (line in Coconut source)
                t = _coconut_match_set_name_t  #107 (line in Coconut source)

                return _coconut_tail_call_of(zonedTimeToBuilder)(t)  #107 (line in Coconut source)

        if not _coconut_match_check_1:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #108 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_39, LocalTime):  #108 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_39  #108 (line in Coconut source)
                    if not _coconut_match_kwargs:  #108 (line in Coconut source)
                        _coconut_match_check_1 = True  #108 (line in Coconut source)
            if _coconut_match_check_1:  #108 (line in Coconut source)
                t = _coconut_match_set_name_t  #108 (line in Coconut source)

                return _coconut_tail_call_of(localTimeToBuilder)(t)  #108 (line in Coconut source)

        if not _coconut_match_check_1:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_40, Day):  #109 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_40  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_1 = True  #109 (line in Coconut source)
            if _coconut_match_check_1:  #109 (line in Coconut source)
                t = _coconut_match_set_name_t  #109 (line in Coconut source)

                return _coconut_tail_call_of(dayToBuilder)(t)  #109 (line in Coconut source)

        if not _coconut_match_check_1:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_41, TimeOfDay):  #110 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_41  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_1 = True  #110 (line in Coconut source)
            if _coconut_match_check_1:  #110 (line in Coconut source)
                t = _coconut_match_set_name_t  #110 (line in Coconut source)

                return _coconut_tail_call_of(timeOfDayToBuilder)(t)  #110 (line in Coconut source)

        if not _coconut_match_check_1:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #111 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_42, NominalDiffTime):  #111 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_42  #111 (line in Coconut source)
                    if not _coconut_match_kwargs:  #111 (line in Coconut source)
                        _coconut_match_check_1 = True  #111 (line in Coconut source)
            if _coconut_match_check_1:  #111 (line in Coconut source)
                t = _coconut_match_set_name_t  #111 (line in Coconut source)

                return _coconut_tail_call_of(nominalDiffTimeToBuilder)(t)  #111 (line in Coconut source)

        if not _coconut_match_check_1:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #112 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, CalendarDiffTime):  #112 (line in Coconut source)
                    _coconut_match_set_name_t = _coconut_match_temp_43  #112 (line in Coconut source)
                    if not _coconut_match_kwargs:  #112 (line in Coconut source)
                        _coconut_match_check_1 = True  #112 (line in Coconut source)
            if _coconut_match_check_1:  #112 (line in Coconut source)
                t = _coconut_match_set_name_t  #112 (line in Coconut source)

                return _coconut_tail_call_of(calendarDiffTimeToBuilder)(t)  #112 (line in Coconut source)

        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("t" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("t")  #113 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_match_temp_44  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                t = _coconut_match_set_name_t  #113 (line in Coconut source)

                return _coconut_tail_call_of(unboundedToBuilder)(_time, t)  #113 (line in Coconut source)



        if _coconut_match_check_1 is False:  #104 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _time', _coconut_match_args, _coconut_match_kwargs)  #104 (line in Coconut source)




def _quoted(text: bytes) -> bytes:  #116 (line in Coconut source)
    return b"'" + text + b"'"  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_quoted)  #116 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _number(shown: str) -> bytes:  #119 (line in Coconut source)
    """A number, after a space if it's negative: "- -1" isn't the start of a comment."""  #120 (line in Coconut source)
    return _coconut_tail_call_of((" " + shown if shown.startswith("-") else shown).encode)()  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #119 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def _float(x: float) -> bytes:  #124 (line in Coconut source)
    if abs(x) < float("inf"):  #125 (line in Coconut source)
        return _coconut_tail_call_of(_number)(repr(float(x)))  #125 (line in Coconut source)
    return (b"'NaN'" if x != x else b"'Infinity'" if x > 0 else b"'-Infinity'")  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_float)  #124 (line in Coconut source)


def _with_commas(actions: _coconut.typing.Sequence[Action]) -> T.List[Action]:  #130 (line in Coconut source)
    return [*flatten(((Plain(b","), action) for action in actions)),][1:]  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_commas)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _array(xs: _coconut.typing.Sequence[T.Any]) -> Action:  #134 (line in Coconut source)
    if xs:  #135 (line in Coconut source)
        return _coconut_tail_call_of(Many)([Plain(b"ARRAY["), *_with_commas([toField(x) for x in xs]), Plain(b"]")])  #135 (line in Coconut source)
    return _coconut_tail_call_of(Plain)(b"'{}'")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_array)  #134 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def toJSONField(x: T.Any) -> Action:  #140 (line in Coconut source)
    """
    toJSONField :: ToJSON a => a -> Action
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of(Escape)(encode(x))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toJSONField)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def inQuotes(text: bytes) -> bytes:  #147 (line in Coconut source)
    """
    inQuotes :: Builder -> Builder
    -- puts single quotes around text that has none in it
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(text)  #152 (line in Coconut source)


# Tables:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inQuotes)  #147 (line in Coconut source)


class _Parameters(Dialect):  #158 (line in Coconut source)
    """Which parameters a value is."""  #159 (line in Coconut source)
    from_field = "__fromPGField__"  #160 (line in Coconut source)
    from_row = "__fromPGRow__"  #161 (line in Coconut source)
    to_field = "__toPGField__"  #162 (line in Coconut source)
    to_row = "__toPGRow__"  #163 (line in Coconut source)
    has_arrays = True  #164 (line in Coconut source)
    scalars = (  #165 (line in Coconut source)
        *_TIMES,  #166 (line in Coconut source)
        Action,  #167 (line in Coconut source)
        Null,  #168 (line in Coconut source)
        Default,  #169 (line in Coconut source)
        Value,  #170 (line in Coconut source)
        UUID,  #171 (line in Coconut source)
        Scientific,  #172 (line in Coconut source)
        CI,  #173 (line in Coconut source)
        QualifiedIdentifier,  #174 (line in Coconut source)
        Values)  #175 (line in Coconut source)

    @_coconut_tco  #178 (line in Coconut source)
    def to_column(self, x: T.Any) -> Action:  #178 (line in Coconut source)
        return _coconut_tail_call_of(toField)(x)  #178 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #178 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #178 (line in Coconut source)

_parameters = _Parameters()  #181 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _qualified(tp: _coconut.typing.Union[str, QualifiedIdentifier]) -> Action:  #184 (line in Coconut source)
    return _coconut_tail_call_of(toField)(QualifiedIdentifier.__fromString__(tp) if (_coconut.isinstance)(tp, str) else tp)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_qualified)  #184 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def _table_row(cells: _coconut.typing.Sequence[_coconut.typing.Sequence[Action]]) -> Action:  #188 (line in Coconut source)
    return _coconut_tail_call_of(Many)([Plain(b"("), *_with_commas([*map(Many, cells),]), Plain(b")")])  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table_row)  #188 (line in Coconut source)


def _typed(cells: _coconut.typing.Sequence[Action], types: T.Any) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Action]]:  #192 (line in Coconut source)
    """The first row's cells say what the types are."""  #193 (line in Coconut source)
    if len(cells) != len(types):  #194 (line in Coconut source)
        raise ValueError(f"Values has {len(types)} types, but rows of {len(cells)}")  #195 (line in Coconut source)
    return [[cell, Plain(b"::"), _qualified(tp)] for cell, tp in zip(cells, types)]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #192 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def _values(table: Values[T.Any]) -> Action:  #199 (line in Coconut source)
    types, rows = table.types, [to_row(_parameters, row) for row in table.rows]  #200 (line in Coconut source)
    if not rows and not types:  #201 (line in Coconut source)
        raise ValueError("Values has neither types nor rows")  #202 (line in Coconut source)
    if not all(rows):  #203 (line in Coconut source)
        raise ValueError("each of Values' rows needs a column")  #204 (line in Coconut source)
    if not rows:  #205 (line in Coconut source)
        nulls = _table_row(_typed([Plain(b"null"),] * len(types), types))  #206 (line in Coconut source)
        return _coconut_tail_call_of(Many)([Plain(b"(VALUES "), nulls, Plain(b" LIMIT 0)")])  #207 (line in Coconut source)
    first, *others = rows  #208 (line in Coconut source)
    shown = [  #209 (line in Coconut source)
        _table_row(_typed(first, types) if types else [[cell,] for cell in first]),  #210 (line in Coconut source)
        *(_table_row([[cell,] for cell in row]) for row in others)]  #211 (line in Coconut source)
    return _coconut_tail_call_of(Many)([Plain(b"(VALUES "), *_with_commas(shown), Plain(b")")])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #199 (line in Coconut source)


__all__ = [  #216 (line in Coconut source)
    "Action",  #217 (line in Coconut source)
    "Plain",  #218 (line in Coconut source)
    "Escape",  #219 (line in Coconut source)
    "EscapeByteA",  #220 (line in Coconut source)
    "EscapeIdentifier",  #221 (line in Coconut source)
    "Many",  #222 (line in Coconut source)
    "toField",  #223 (line in Coconut source)
    "toJSONField",  #224 (line in Coconut source)
    "inQuotes"]  #225 (line in Coconut source)
