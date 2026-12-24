#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1913831c

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../../../prelude-source/Database/SQLite/Simple/FromRow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.SQLite.Simple.FromRow: values of a type from rows. A data type or a
tuple has a column for each of its fields, and any fields that are rows
themselves have several. For a type of your own that's different, give it a
__fromRow__ method:

    data User(name: str, age: int):
        @staticmethod
        def __fromRow__() -> RowParser[User] = liftA2(User, field(str), field(int))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
from collections import abc as _abc  #13 (line in Coconut source)

from prelude.base.classes import Monadic  #15 (line in Coconut source)
from prelude.base.classes import asTypeOf  #15 (line in Coconut source)
from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.newtype import Wrapper  #17 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import ConversionFailed  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import Field  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import FieldParser  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import _field_parser  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import _is_enumeration  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import _is_subclass  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import _name_of  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.FromField import fromField  #19 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Errors  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import ManyErrors  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Result  #29 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #30 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #30 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _type_name_of  #30 (line in Coconut source)
from prelude.Data.Time import Day  #31 (line in Coconut source)
from prelude.Data.Time import UTCTime  #31 (line in Coconut source)
from prelude.typevars import TypeForm  #32 (line in Coconut source)
from prelude.util import field_types  #33 (line in Coconut source)
from prelude.util import type_parts  #33 (line in Coconut source)


if TYPE_CHECKING:  #36 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Tuple[SQLData, ...]')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Tuple[SQLData, ...]', _coconut.globals())  #36 (line in Coconut source)



class ColumnOutOfBounds(Exception):  #39 (line in Coconut source)
    """
    newtype ColumnOutOfBounds = ColumnOutOfBounds { errorColumnIndex :: Int }
    """  #42 (line in Coconut source)
    @property  #43 (line in Coconut source)
    def errorColumnIndex(self) -> int:  #44 (line in Coconut source)
        return self.args[0]  #44 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #44 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #44 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #62 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #69 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.Tuple['_coconut.typing.Callable[[Row, int], Result[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __match_args__ = ('run',)  #47 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Row, int], Result[T.Any]]') -> 'RowParser[_coconut.typing.Any]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
        @_coconut.property  #47 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Row, int], Result[T.Any]]':  #47 (line in Coconut source)
            raise _coconut.NotImplementedError()  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.NamedTuple("RowParser", [("run", '_coconut.typing.Callable[[Row, int], Result[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
        __slots__ = ()  #47 (line in Coconut source)
class RowParser(_coconut_data_fields_RowParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #47 (line in Coconut source)
    """
    newtype RowParser a
    -- a Monad and an Alternative that takes columns from the left of a row;
    --  run gives the result with the index of the next column
    """  #52 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('run',)  #47 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        run: _coconut.typing.Callable[[Row, int], Result[T.Any]]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

    @staticmethod  #53 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RowParser[_coconut_typevar_B_0]:  #54 (line in Coconut source)
        return RowParser(lambda _, i: Ok((x, i)))  #54 (line in Coconut source)


    @staticmethod  #56 (line in Coconut source)
    def __fail__(msg: str) -> RowParser[T.Any]:  # type: ignore  #57 (line in Coconut source)
        return RowParser(lambda _, _i: Result.__fail__(msg))  # type: ignore  #57 (line in Coconut source)


    @staticmethod  #59 (line in Coconut source)
    def __empty__() -> RowParser[T.Any]:  #60 (line in Coconut source)
        return RowParser(lambda _, _i: Errors([]))  #60 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RowParser[_coconut_typevar_B_1]:  #62 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                try: i = _coconut_lambda_locals_0['i'] if 'i' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #63 (line in Coconut source)
                except _coconut.NameError: pass  #63 (line in Coconut source)
                try: row = _coconut_lambda_locals_0['row'] if 'row' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #63 (line in Coconut source)
                except _coconut.NameError: pass  #63 (line in Coconut source)
            if TYPE_CHECKING:  #63 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #63 (line in Coconut source)
            else:  #63 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #63 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #63 (line in Coconut source)
                    _coconut_match_check_0 = False  #63 (line in Coconut source)
                    if TYPE_CHECKING:  #63 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #63 (line in Coconut source)
                        x = _coconut_sentinel  #63 (line in Coconut source)
                        j = _coconut_sentinel  #63 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #63 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #63 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #63 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #63 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #63 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #63 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #63 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #63 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #63 (line in Coconut source)
                            if not _coconut_match_kwargs:  #63 (line in Coconut source)
                                _coconut_match_check_0 = True  #63 (line in Coconut source)
                    if _coconut_match_check_0:  #63 (line in Coconut source)
                        x = _coconut_match_set_name_x  #63 (line in Coconut source)
                        j = _coconut_match_set_name_j  #63 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #63 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #63 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #63 (line in Coconut source)
                        raise _coconut_FunctionMatchError('RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))', _coconut_match_args, _coconut_match_kwargs)  #63 (line in Coconut source)
                    return (func(x), j)  #63 (line in Coconut source)

            return _coconut_lambda_0  #63 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #63 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RowParser[_coconut_typevar_B_2]]) -> RowParser[_coconut_typevar_B_2]:  #65 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #66 (line in Coconut source)
            else:  #65 (line in Coconut source)
                try: i = _coconut_lambda_locals_1['i'] if 'i' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #65 (line in Coconut source)
                except _coconut.NameError: pass  #65 (line in Coconut source)
                try: row = _coconut_lambda_locals_1['row'] if 'row' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #65 (line in Coconut source)
                except _coconut.NameError: pass  #65 (line in Coconut source)
            if TYPE_CHECKING:  #65 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #66 (line in Coconut source)
            else:  #65 (line in Coconut source)
                @_coconut_tco  #65 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #65 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
                    _coconut_match_check_1 = False  #65 (line in Coconut source)
                    if TYPE_CHECKING:  #65 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #65 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #65 (line in Coconut source)
                        x = _coconut_sentinel  #65 (line in Coconut source)
                        j = _coconut_sentinel  #65 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #65 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #65 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #65 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #65 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #65 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #65 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #65 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #65 (line in Coconut source)
                            if not _coconut_match_kwargs:  #65 (line in Coconut source)
                                _coconut_match_check_1 = True  #65 (line in Coconut source)
                    if _coconut_match_check_1:  #65 (line in Coconut source)
                        x = _coconut_match_set_name_x  #65 (line in Coconut source)
                        j = _coconut_match_set_name_j  #65 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #65 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #65 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))', _coconut_match_args, _coconut_match_kwargs)  #65 (line in Coconut source)
                    return _coconut_tail_call_of(((asTypeOf)(func(x), self)).run)(row, j)  #66 (line in Coconut source)

            return _coconut_lambda_1  #65 (line in Coconut source)
        return RowParser(  #65 (line in Coconut source)
            lambda row, i: self.run(row, i).__bind__(((lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #66 (line in Coconut source)


    def __alt__(self, other: RowParser[_coconut_typevar_B_3]) -> RowParser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #69 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__alt__(other.run(row, i)))  #70 (line in Coconut source)


    def __repr__(self) -> str:  #72 (line in Coconut source)
        return "<RowParser>"  #72 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #72 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #75 (line in Coconut source)

def fieldWith(parser: FieldParser[_coconut_typevar_A_1]) -> RowParser[_coconut_typevar_A_1]:  #75 (line in Coconut source)
    """
    fieldWith :: FieldParser a -> RowParser a
    -- the next column, converted with parser
    """  #79 (line in Coconut source)
    return RowParser(lambda row, i:  #80 (line in Coconut source)
        ((fmap)(lambda x: (x, i + 1), parser(Field(row[i], i)))  #81 (line in Coconut source)
        if i < len(row)  #82 (line in Coconut source)
        else Errors([ColumnOutOfBounds(i + 1),])))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldWith)  #75 (line in Coconut source)


if TYPE_CHECKING:  #87 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def field(tp: TypeForm[_coconut_typevar_A_2]) -> RowParser[_coconut_typevar_A_2]:  #87 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #87 (line in Coconut source)

        return fieldWith(fromField(tp))  #93 (line in Coconut source)


#: numFieldsRemaining :: RowParser Int
else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 tp')  #91 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #87 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #93 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_2 = True  #93 (line in Coconut source)
            if _coconut_match_check_2:  #93 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #93 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(fromField(tp))  #93 (line in Coconut source)




        if _coconut_match_check_2 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]:', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




numFieldsRemaining: RowParser[int] = RowParser(lambda row, i: Ok((len(row) - i, i)))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


if TYPE_CHECKING:  #100 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    def fromRow(tp: TypeForm[_coconut_typevar_A_3]) -> RowParser[_coconut_typevar_A_3]:  #100 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #100 (line in Coconut source)

        origin, args = type_parts(tp)  #110 (line in Coconut source)
        return _row_parser(origin, args)  #111 (line in Coconut source)


else:  #100 (line in Coconut source)
    @_coconut_tco  #100 (line in Coconut source)
    @_coconut_match_params('0 tp')  #107 (line in Coconut source)
    def fromRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #100 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #100 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
        if not _coconut_match_check_3:  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #109 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_3 = True  #109 (line in Coconut source)
            if _coconut_match_check_3:  #109 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #109 (line in Coconut source)

                origin, args = type_parts(tp)  #110 (line in Coconut source)
                return _coconut_tail_call_of(_row_parser)(origin, args)  #111 (line in Coconut source)



        if _coconut_match_check_3 is False:  #100 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRow[A]:', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def _row_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #114 (line in Coconut source)

        _coconut_case_origin_0 = origin  #116 (line in Coconut source)
        if (defines)(_coconut_case_origin_0, "__fromRow__"):  #118 (line in Coconut source)
            return method(_coconut_case_origin_0, "__fromRow__")(*args)  #119 (line in Coconut source)
        _coconut_case_origin_1 = _coconut_sentinel  #120 (line in Coconut source)
        if _coconut_case_origin_1 in (T.Any, object):  #120 (line in Coconut source)
            return _rest(T.Any, tuple)  #120 (line in Coconut source)
        _coconut_case_item_0 = origin  #121 (line in Coconut source)
        _coconut_case_item_1 = args  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            _coconut_case_args_0 = _coconut_sentinel  #121 (line in Coconut source)
            assert (_coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 0 or _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and _coconut.len(_coconut_case_item_1) == 2)  #121 (line in Coconut source)
            return _rest(_coconut_case_args_0[0] if _coconut_case_args_0 else T.Any, tuple)  #121 (line in Coconut source)
        _coconut_case_origin_2 = _coconut_sentinel  #122 (line in Coconut source)
        if _coconut_case_origin_2 in (list, _abc.Sequence, _abc.Iterable):  #124 (line in Coconut source)
            return _rest(args[0] if args else T.Any, list)  #125 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_sentinel  #126 (line in Coconut source)
        if _is_row(_coconut_case_origin_3):  #126 (line in Coconut source)
            return _sequence(  #126 (line in Coconut source)
                [fromRow(tp) for tp in _parts(_coconut_case_origin_3, args)],  #127 (line in Coconut source)
                tuple if _coconut_case_origin_3 is tuple else (lambda xs: _coconut_case_origin_3(*xs)))  #128 (line in Coconut source)
        _coconut_case_item_2 = args  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            _coconut_case_origin_4 = _coconut_sentinel  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence)  #130 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 1  #130 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            if _coconut_case_origin_4 is Maybe and _is_row(type_parts(_coconut_case_tp_0)[0]):  #132 (line in Coconut source)
                return _unless_null(_width(_coconut_case_tp_0), fromRow(_coconut_case_tp_0))  #133 (line in Coconut source)
        _coconut_case_origin_5 = _coconut_case_args_1 = _coconut_sentinel  #134 (line in Coconut source)
        return fieldWith(_field_parser(_coconut_case_origin_5, _coconut_case_args_1))  #134 (line in Coconut source)


else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'RowParser[T.Any]'})  #115 (line in Coconut source)
    def _row_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_4:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #116 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_4  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_5  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_4 = True  #116 (line in Coconut source)
            if _coconut_match_check_4:  #116 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #116 (line in Coconut source)
                args = _coconut_match_set_name_args  #116 (line in Coconut source)
                if (defines)(origin, "__fromRow__"):  #118 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRow__"))(*args)  #119 (line in Coconut source)
                else:  #118 (line in Coconut source)
                    _coconut_match_check_4 = False  #116 (line in Coconut source)

        if not _coconut_match_check_4:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #120 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_4 = True  #120 (line in Coconut source)
            if _coconut_match_check_4:  #120 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #120 (line in Coconut source)
                if origin in (T.Any, object):  #120 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(T.Any, tuple)  #120 (line in Coconut source)
                else:  #120 (line in Coconut source)
                    _coconut_match_check_4 = False  #120 (line in Coconut source)

        if not _coconut_match_check_4:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #121 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #121 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #121 (line in Coconut source)
                    if not _coconut_match_kwargs:  #121 (line in Coconut source)
                        _coconut_match_check_4 = True  #121 (line in Coconut source)
            _coconut_match_temp_7 = False  #121 (line in Coconut source)
            _coconut_match_temp_8 = False  #121 (line in Coconut source)
            if _coconut_match_check_4:  #121 (line in Coconut source)
                _coconut_match_check_4 = False  #121 (line in Coconut source)
                if not _coconut_match_check_4:  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #121 (line in Coconut source)
                        _coconut_match_check_4 = True  #121 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #121 (line in Coconut source)
                        _coconut_match_temp_7 = True  #121 (line in Coconut source)

                if not _coconut_match_check_4:  #121 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and (_coconut_match_temp_9[1] == ...):  #121 (line in Coconut source)
                        _coconut_match_check_4 = True  #121 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #121 (line in Coconut source)
                        _coconut_match_temp_8 = True  #121 (line in Coconut source)


            if _coconut_match_check_4:  #121 (line in Coconut source)
                args = _coconut_match_set_name_args  #121 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (_coconut_match_temp_7 or _coconut_match_temp_8):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, tuple)  #121 (line in Coconut source)

        if not _coconut_match_check_4:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #122 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #122 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_10  #122 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_11  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_4 = True  #122 (line in Coconut source)
            if _coconut_match_check_4:  #122 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #122 (line in Coconut source)
                args = _coconut_match_set_name_args  #122 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #124 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, list)  #125 (line in Coconut source)
                else:  #124 (line in Coconut source)
                    _coconut_match_check_4 = False  #122 (line in Coconut source)

        if not _coconut_match_check_4:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #126 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #126 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #126 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_4 = True  #126 (line in Coconut source)
            if _coconut_match_check_4:  #126 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #126 (line in Coconut source)
                args = _coconut_match_set_name_args  #126 (line in Coconut source)
                if _is_row(origin):  #126 (line in Coconut source)

                    return _coconut_tail_call_of(_sequence)(  #126 (line in Coconut source)
                        [fromRow(tp) for tp in _parts(origin, args)],  #127 (line in Coconut source)
                        tuple if origin is tuple else (lambda xs: origin(*xs)))  #128 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_4 = False  #126 (line in Coconut source)

        if not _coconut_match_check_4:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #130 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #130 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 1):  #130 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #130 (line in Coconut source)
                    if not _coconut_match_kwargs:  #130 (line in Coconut source)
                        _coconut_match_check_4 = True  #130 (line in Coconut source)
            if _coconut_match_check_4:  #130 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #130 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #130 (line in Coconut source)
                if origin is Maybe and _is_row(type_parts(tp)[0]):  #132 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #130 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                    return _coconut_tail_call_of(_unless_null)(_width(tp), fromRow(tp))  #133 (line in Coconut source)
                else:  #132 (line in Coconut source)
                    _coconut_match_check_4 = False  #130 (line in Coconut source)

        if not _coconut_match_check_4:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #134 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #134 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #134 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_4 = True  #134 (line in Coconut source)
            if _coconut_match_check_4:  #134 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #134 (line in Coconut source)
                args = _coconut_match_set_name_args  #134 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(_field_parser(origin, args))  #134 (line in Coconut source)



        if _coconut_match_check_4 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_parser:', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




def _is_row(origin: T.Any) -> bool:  #137 (line in Coconut source)
    """Whether a type has several columns, going by its fields."""  #138 (line in Coconut source)
    return origin is tuple or (  #139 (line in Coconut source)
        (hasattr)(origin, "_fields") and  #140 (line in Coconut source)
        not (defines)(origin, "__fromField__")  #141 (line in Coconut source)
        and origin not in (Just, UTCTime, Day)  #142 (line in Coconut source)
        and not (_is_subclass)(origin, Wrapper)  #143 (line in Coconut source)
        and not _is_enumeration(origin))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #137 (line in Coconut source)


def _parts(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #148 (line in Coconut source)
    return list(args) if origin is tuple else list(field_types(origin, args).values())  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #148 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _width(tp: T.Any) -> int:  #152 (line in Coconut source)
    """How many columns a type has."""  #153 (line in Coconut source)
    while True:  #152 (line in Coconut source)
        origin, args = type_parts(tp)  #154 (line in Coconut source)
        if (  #155 (line in Coconut source)
            (defines)(origin, "__fromRow__")  #156 (line in Coconut source)
            or origin in (list, T.Any)  #157 (line in Coconut source)
            or (origin is tuple and (not args or args[-1] is ...))):  #158 (line in Coconut source)
            raise TypeError(  #160 (line in Coconut source)
                f"no FromRow instance for Maybe[{_name_of(origin)}], whose columns can't be counted")  #161 (line in Coconut source)
        if origin is Maybe and args:  #163 (line in Coconut source)
            try:  #164 (line in Coconut source)
                _coconut_tre_check_0 = _width is _coconut_recursive_func_0  #164 (line in Coconut source)
            except _coconut.NameError:  #164 (line in Coconut source)
                _coconut_tre_check_0 = False  #164 (line in Coconut source)
            if _coconut_tre_check_0:  #164 (line in Coconut source)
                (tp,) = (args[0],)  #164 (line in Coconut source)
                continue  #164 (line in Coconut source)
            else:  #164 (line in Coconut source)
                return _coconut_tail_call_of(_width)(args[0])  #164 (line in Coconut source)

        return sum(map(_width, _parts(origin, args))) if _is_row(origin) else 1  #165 (line in Coconut source)
        return None  #152 (line in Coconut source)


_coconut_recursive_func_0 = _width  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #152 (line in Coconut source)


def _sequence(  #168 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #169 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any], T.Any]  #170 (line in Coconut source)
    ) -> RowParser[T.Any]:  #171 (line in Coconut source)
    """Each of parsers in turn."""  #172 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #173 (line in Coconut source)
        else:  #173 (line in Coconut source)
            try: i = _coconut_lambda_locals_2['i'] if 'i' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #173 (line in Coconut source)
            except _coconut.NameError: pass  #173 (line in Coconut source)
            try: row = _coconut_lambda_locals_2['row'] if 'row' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #173 (line in Coconut source)
            except _coconut.NameError: pass  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #173 (line in Coconut source)
        else:  #173 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #173 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #173 (line in Coconut source)
                _coconut_match_check_5 = False  #173 (line in Coconut source)
                if TYPE_CHECKING:  #173 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #173 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #173 (line in Coconut source)
                    xs = _coconut_sentinel  #173 (line in Coconut source)
                    j = _coconut_sentinel  #173 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #173 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_17[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_5 = True  #173 (line in Coconut source)
                if _coconut_match_check_5:  #173 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #173 (line in Coconut source)
                    j = _coconut_match_set_name_j  #173 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #173 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
                if _coconut_match_check_5 is False:  #173 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))', _coconut_match_args, _coconut_match_kwargs)  #173 (line in Coconut source)
                return (make(xs), j)  #173 (line in Coconut source)

        return _coconut_lambda_2  #173 (line in Coconut source)
    return RowParser(lambda row, i: (fmap)(((lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), _in_turn(parsers, row, i, ())))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _in_turn(  #176 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]],  #177 (line in Coconut source)
    row: Row,  #178 (line in Coconut source)
    i: int,  #179 (line in Coconut source)
    done: T.Tuple[T.Any, ...]  #180 (line in Coconut source)
    ) -> Result[T.Any]:  #181 (line in Coconut source)
    while True:  #176 (line in Coconut source)
        if len(done) == len(parsers):  #182 (line in Coconut source)
            return _coconut_tail_call_of(Ok)((done, i))  #183 (line in Coconut source)
        _coconut_case_match_to_0 = parsers[len(done)].run(row, i)  #184 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #185 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #185 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #185 (line in Coconut source)
            x = _coconut_sentinel  #185 (line in Coconut source)
            j = _coconut_sentinel  #185 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ok):  #185 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #185 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #185 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #185 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #185 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19[0]  #185 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_19[1]  #185 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_0:  #185 (line in Coconut source)
            x = _coconut_match_set_name_x  #185 (line in Coconut source)
            j = _coconut_match_set_name_j  #185 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #185 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, j)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
            try:  #186 (line in Coconut source)
                _coconut_tre_check_0 = _in_turn is _coconut_recursive_func_1  #186 (line in Coconut source)
            except _coconut.NameError:  #186 (line in Coconut source)
                _coconut_tre_check_0 = False  #186 (line in Coconut source)
            if _coconut_tre_check_0:  #186 (line in Coconut source)
                (parsers, row, i, done,) = (parsers, row, j, (*done, x),)  #186 (line in Coconut source)
                continue  #186 (line in Coconut source)
            else:  #186 (line in Coconut source)
                return _coconut_tail_call_of(_in_turn)(parsers, row, j, (*done, x))  #186 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #187 (line in Coconut source)
            errors = _coconut_case_match_to_0  #187 (line in Coconut source)
            return errors  #188 (line in Coconut source)
        return None  #176 (line in Coconut source)

_coconut_recursive_func_1 = _in_turn  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #176 (line in Coconut source)


def _rest(tp: T.Any, make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #191 (line in Coconut source)
    """The columns that are left, all as a tp."""  #192 (line in Coconut source)
    one = field(tp)  #193 (line in Coconut source)
    return RowParser(lambda row, i: _sequence([one,] * (len(row) - i), make).run(row, i))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #191 (line in Coconut source)


def _unless_null(width: int, parser: RowParser[T.Any]) -> RowParser[T.Any]:  #197 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #198 (line in Coconut source)
        else:  #198 (line in Coconut source)
            try: i = _coconut_lambda_locals_3['i'] if 'i' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #198 (line in Coconut source)
            except _coconut.NameError: pass  #198 (line in Coconut source)
            try: row = _coconut_lambda_locals_3['row'] if 'row' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #198 (line in Coconut source)
            except _coconut.NameError: pass  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #200 (line in Coconut source)
        else:  #198 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #198 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
                _coconut_match_check_6 = False  #198 (line in Coconut source)
                if TYPE_CHECKING:  #198 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #198 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #198 (line in Coconut source)
                    x = _coconut_sentinel  #198 (line in Coconut source)
                    j = _coconut_sentinel  #198 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #200 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
                if _coconut_match_args_len == 1:  #198 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #198 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #198 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #198 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_20[1]  #198 (line in Coconut source)
                        if not _coconut_match_kwargs:  #198 (line in Coconut source)
                            _coconut_match_check_6 = True  #198 (line in Coconut source)
                if _coconut_match_check_6:  #198 (line in Coconut source)
                    x = _coconut_match_set_name_x  #198 (line in Coconut source)
                    j = _coconut_match_set_name_j  #198 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #198 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
                if _coconut_match_check_6 is False:  #198 (line in Coconut source)
                    raise _coconut_FunctionMatchError('else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
                return (Just(x), j)  #200 (line in Coconut source)

        return _coconut_lambda_3  #198 (line in Coconut source)
    return RowParser(lambda row, i: (  #198 (line in Coconut source)
        Ok((nothing, i + width)) if all(((isinstance)(x, SQLNull) for x in row[i:i + width])) and i + width <= len(row)  #199 (line in Coconut source)
        else (fmap)(((lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), parser.run(row, i))))  #200 (line in Coconut source)


# Running a parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #197 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def _mismatch(row: Row, slots: int) -> ConversionFailed:  #207 (line in Coconut source)
    return _coconut_tail_call_of(ConversionFailed)(  #208 (line in Coconut source)
        f"{len(row)} values: {[(_type_name_of(x), _shortened(repr(x))) for x in row]}",  #209 (line in Coconut source)
        f"at least {slots} slots in target type",  #210 (line in Coconut source)
        "mismatch between number of columns to convert and number in target type")  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #207 (line in Coconut source)


def _shortened(text: str) -> str:  #215 (line in Coconut source)
    return text if len(text) <= 20 else text[:15] + "[...]"  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortened)  #215 (line in Coconut source)


def _convert(parser: RowParser[T.Any], row: Row) -> T.Any:  #218 (line in Coconut source)
    """What parser makes of a whole row, or an exception."""  #219 (line in Coconut source)
    _coconut_case_match_to_1 = parser.run(row, 0)  #220 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #221 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #221 (line in Coconut source)
        _coconut_match_set_name_used = _coconut_sentinel  #221 (line in Coconut source)
        x = _coconut_sentinel  #221 (line in Coconut source)
        used = _coconut_sentinel  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Ok):  #221 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #221 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #221 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #221 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22[0]  #221 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_22[1]  #221 (line in Coconut source)
                _coconut_case_match_check_1 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_1:  #221 (line in Coconut source)
        x = _coconut_match_set_name_x  #221 (line in Coconut source)
        used = _coconut_match_set_name_used  #221 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #221 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, used)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #221 (line in Coconut source)
        if used != len(row):  #222 (line in Coconut source)
            raise _mismatch(row, used)  #223 (line in Coconut source)
        return x  #224 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #225 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #225 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #225 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #225 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 0):  #225 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #225 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #225 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #225 (line in Coconut source)
            raise ConversionFailed("", "", "unknown error")  #226 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #227 (line in Coconut source)
        if not TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Errors)  #227 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #227 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #227 (line in Coconut source)
                exc = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #227 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #227 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25[0]  #227 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 1):  #227 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_26[0]  #227 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #227 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, ColumnOutOfBounds):  #227 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, ColumnOutOfBounds, 'ColumnOutOfBounds', 0)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #227 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_case_match_check_1:  #227 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #227 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #227 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([ColumnOutOfBounds() as exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #227 (line in Coconut source)
            raise _mismatch(row, exc.errorColumnIndex)  #228 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #229 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #229 (line in Coconut source)
                exc = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #229 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #229 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29[0]  #229 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 1):  #229 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_30[0]  #229 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_case_match_check_1:  #229 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #229 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #229 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #229 (line in Coconut source)
            raise exc  #230 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #231 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #231 (line in Coconut source)
            if TYPE_CHECKING:  #231 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #231 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #231 (line in Coconut source)
                errors = _coconut_sentinel  #231 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #231 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #231 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #231 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_31[0]  #231 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #231 (line in Coconut source)
            if _coconut_case_match_check_1:  #231 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #231 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #231 (line in Coconut source)
            raise ManyErrors(errors)  #232 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #220 (line in Coconut source)
                _coconut.match_already_handled()  #220 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Ok, 1)[0] or Ok):  #220 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #220 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Ok)(_coconut_case_match_to_1)[0]  #220 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #220 (line in Coconut source)
                    _coconut.match_already_handled()  #220 (line in Coconut source)
                else:  #220 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #220 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #220 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #218 (line in Coconut source)


__all__ = [  #235 (line in Coconut source)
    "ColumnOutOfBounds",  #236 (line in Coconut source)
    "RowParser",  #237 (line in Coconut source)
    "fieldWith",  #238 (line in Coconut source)
    "field",  #239 (line in Coconut source)
    "numFieldsRemaining",  #240 (line in Coconut source)
    "fromRow"]  #241 (line in Coconut source)
