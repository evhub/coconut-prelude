#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x130ced1d

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.Database.SQLite.Simple.Ok import Errors  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import ManyErrors  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Ok  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Ok import Result  #22 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLData  #23 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import SQLNull  #23 (line in Coconut source)
from prelude.Database.SQLite.Simple.Types import _type_name_of  #23 (line in Coconut source)
from prelude.Data.Time import Day  #24 (line in Coconut source)
from prelude.Data.Time import UTCTime  #24 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)
from prelude.util import field_types  #26 (line in Coconut source)
from prelude.util import type_parts  #26 (line in Coconut source)


if TYPE_CHECKING:  #29 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Tuple[SQLData, ...]')  # type: _coconut.typing.TypeAlias  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Tuple[SQLData, ...]', _coconut.globals())  #29 (line in Coconut source)



class ColumnOutOfBounds(Exception):  #32 (line in Coconut source)
    """
    newtype ColumnOutOfBounds = ColumnOutOfBounds { errorColumnIndex :: Int }
    """  #35 (line in Coconut source)
    @property  #36 (line in Coconut source)
    def errorColumnIndex(self) -> int:  #37 (line in Coconut source)
        return self.args[0]  #37 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #37 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #40 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #47 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #55 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #62 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.Tuple['_coconut.typing.Callable[[Row, int], Result[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __match_args__ = ('run',)  #40 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Row, int], Result[T.Any]]') -> 'RowParser[_coconut.typing.Any]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Row, int], Result[T.Any]]':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.NamedTuple("RowParser", [("run", '_coconut.typing.Callable[[Row, int], Result[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class RowParser(_coconut_data_fields_RowParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #40 (line in Coconut source)
    """
    newtype RowParser a
    -- a Monad and an Alternative that takes columns from the left of a row;
    --  run gives the result with the index of the next column
    """  #45 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('run',)  #40 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        run: _coconut.typing.Callable[[Row, int], Result[T.Any]]  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    @staticmethod  #46 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RowParser[_coconut_typevar_B_0]:  #47 (line in Coconut source)
        return RowParser(lambda _, i: Ok((x, i)))  #47 (line in Coconut source)


    @staticmethod  #49 (line in Coconut source)
    def __fail__(msg: str) -> RowParser[T.Any]:  # type: ignore  #50 (line in Coconut source)
        return RowParser(lambda _, _i: Result.__fail__(msg))  # type: ignore  #50 (line in Coconut source)


    @staticmethod  #52 (line in Coconut source)
    def __empty__() -> RowParser[T.Any]:  #53 (line in Coconut source)
        return RowParser(lambda _, _i: Errors([]))  #53 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RowParser[_coconut_typevar_B_1]:  #55 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                try: i = _coconut_lambda_locals_0['i'] if 'i' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #56 (line in Coconut source)
                except _coconut.NameError: pass  #56 (line in Coconut source)
                try: row = _coconut_lambda_locals_0['row'] if 'row' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #56 (line in Coconut source)
                except _coconut.NameError: pass  #56 (line in Coconut source)
            if TYPE_CHECKING:  #56 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #56 (line in Coconut source)
            else:  #56 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #56 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #56 (line in Coconut source)
                    _coconut_match_check_0 = False  #56 (line in Coconut source)
                    if TYPE_CHECKING:  #56 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #56 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #56 (line in Coconut source)
                        x = _coconut_sentinel  #56 (line in Coconut source)
                        j = _coconut_sentinel  #56 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #56 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #56 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #56 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #56 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #56 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #56 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #56 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                    if _coconut_match_check_0:  #56 (line in Coconut source)
                        x = _coconut_match_set_name_x  #56 (line in Coconut source)
                        j = _coconut_match_set_name_j  #56 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #56 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #56 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #56 (line in Coconut source)
                        raise _coconut_FunctionMatchError('RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))', _coconut_match_args, _coconut_match_kwargs)  #56 (line in Coconut source)
                    return (func(x), j)  #56 (line in Coconut source)

            return _coconut_lambda_0  #56 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #56 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RowParser[_coconut_typevar_B_2]]) -> RowParser[_coconut_typevar_B_2]:  #58 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #59 (line in Coconut source)
            else:  #58 (line in Coconut source)
                try: i = _coconut_lambda_locals_1['i'] if 'i' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #58 (line in Coconut source)
                except _coconut.NameError: pass  #58 (line in Coconut source)
                try: row = _coconut_lambda_locals_1['row'] if 'row' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #58 (line in Coconut source)
                except _coconut.NameError: pass  #58 (line in Coconut source)
            if TYPE_CHECKING:  #58 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #59 (line in Coconut source)
            else:  #58 (line in Coconut source)
                @_coconut_tco  #58 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #58 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #58 (line in Coconut source)
                    _coconut_match_check_1 = False  #58 (line in Coconut source)
                    if TYPE_CHECKING:  #58 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #58 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #58 (line in Coconut source)
                        x = _coconut_sentinel  #58 (line in Coconut source)
                        j = _coconut_sentinel  #58 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #58 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #58 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #58 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #58 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #58 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #58 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #58 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #58 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_1 = True  #58 (line in Coconut source)
                    if _coconut_match_check_1:  #58 (line in Coconut source)
                        x = _coconut_match_set_name_x  #58 (line in Coconut source)
                        j = _coconut_match_set_name_j  #58 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #58 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #58 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #58 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))', _coconut_match_args, _coconut_match_kwargs)  #58 (line in Coconut source)
                    return _coconut_tail_call_of(((asTypeOf)(func(x), self)).run)(row, j)  #59 (line in Coconut source)

            return _coconut_lambda_1  #58 (line in Coconut source)
        return RowParser(  #58 (line in Coconut source)
            lambda row, i: self.run(row, i).__bind__(((lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #59 (line in Coconut source)


    def __alt__(self, other: RowParser[_coconut_typevar_B_3]) -> RowParser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #62 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__alt__(other.run(row, i)))  #63 (line in Coconut source)


    def __repr__(self) -> str:  #65 (line in Coconut source)
        return "<RowParser>"  #65 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #65 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #68 (line in Coconut source)

def fieldWith(parser: FieldParser[_coconut_typevar_A_1]) -> RowParser[_coconut_typevar_A_1]:  #68 (line in Coconut source)
    """
    fieldWith :: FieldParser a -> RowParser a
    -- the next column, converted with parser
    """  #72 (line in Coconut source)
    return RowParser(lambda row, i:  #73 (line in Coconut source)
        ((fmap)(lambda x: (x, i + 1), parser(Field(row[i], i))) if i < len(row) else Errors([ColumnOutOfBounds(i + 1),])))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldWith)  #68 (line in Coconut source)


if TYPE_CHECKING:  #78 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    def field(tp: TypeForm[_coconut_typevar_A_2]) -> RowParser[_coconut_typevar_A_2]:  #78 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #78 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #78 (line in Coconut source)
else:  #78 (line in Coconut source)
    @_coconut_tco  #78 (line in Coconut source)
    @_coconut_match_params('0 tp')  #82 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #78 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #78 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
        if not _coconut_match_check_2:  #84 (line in Coconut source)
            if TYPE_CHECKING:  #84 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #84 (line in Coconut source)
                tp = _coconut_sentinel  #84 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #84 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_2  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_2 = True  #84 (line in Coconut source)
            if _coconut_match_check_2:  #84 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #84 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(fromField(tp))  #84 (line in Coconut source)


#: numFieldsRemaining :: RowParser Int

        if _coconut_match_check_2 is False:  #78 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]:', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)




numFieldsRemaining: RowParser[int] = RowParser(lambda row, i: Ok((len(row) - i, i)))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def fromRow(tp: TypeForm[_coconut_typevar_A_3]) -> RowParser[_coconut_typevar_A_3]:  #91 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    @_coconut_match_params('0 tp')  #98 (line in Coconut source)
    def fromRow(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #91 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        if not _coconut_match_check_3:  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #100 (line in Coconut source)
                tp = _coconut_sentinel  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #100 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_3 = True  #100 (line in Coconut source)
            if _coconut_match_check_3:  #100 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #100 (line in Coconut source)

                origin, args = type_parts(tp)  #101 (line in Coconut source)
                return _coconut_tail_call_of(_row_parser)(origin, args)  #102 (line in Coconut source)



        if _coconut_match_check_3 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRow[A]:', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




if TYPE_CHECKING:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    def _row_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #105 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    @_coconut_tco  #105 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'RowParser[T.Any]'})  #106 (line in Coconut source)
    def _row_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #105 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #105 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #105 (line in Coconut source)

        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #105 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #105 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #105 (line in Coconut source)
        if not _coconut_match_check_4:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if TYPE_CHECKING:  #107 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #107 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #107 (line in Coconut source)
                origin = _coconut_sentinel  #107 (line in Coconut source)
                args = _coconut_sentinel  #107 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #107 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #107 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_4  #107 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_5  #107 (line in Coconut source)
                if not _coconut_match_kwargs:  #107 (line in Coconut source)
                    _coconut_match_check_4 = True  #107 (line in Coconut source)
            if _coconut_match_check_4:  #107 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #107 (line in Coconut source)
                args = _coconut_match_set_name_args  #107 (line in Coconut source)
                if (defines)(origin, "__fromRow__"):  #107 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRow__"))(*args)  #107 (line in Coconut source)
                else:  #107 (line in Coconut source)
                    _coconut_match_check_4 = False  #107 (line in Coconut source)

        if not _coconut_match_check_4:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #108 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #108 (line in Coconut source)
                origin = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #108 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_4 = True  #108 (line in Coconut source)
            if _coconut_match_check_4:  #108 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #108 (line in Coconut source)
                if origin in (T.Any, object):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(T.Any, tuple)  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_4 = False  #108 (line in Coconut source)

        if not _coconut_match_check_4:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #109 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_sentinel  #109 (line in Coconut source)
                args = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #109 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #109 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_4 = True  #109 (line in Coconut source)
            _coconut_match_temp_7 = False  #109 (line in Coconut source)
            _coconut_match_temp_8 = False  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                _coconut_match_check_4 = False  #109 (line in Coconut source)
                if not _coconut_match_check_4:  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #109 (line in Coconut source)
                        _coconut_match_check_4 = True  #109 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #109 (line in Coconut source)
                        _coconut_match_temp_7 = True  #109 (line in Coconut source)

                if not _coconut_match_check_4:  #109 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_6  #109 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 2) and (_coconut_match_temp_9[1] == ...):  #109 (line in Coconut source)
                        _coconut_match_check_4 = True  #109 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #109 (line in Coconut source)
                        _coconut_match_temp_8 = True  #109 (line in Coconut source)


            if _coconut_match_check_4:  #109 (line in Coconut source)
                args = _coconut_match_set_name_args  #109 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (_coconut_match_temp_7 or _coconut_match_temp_8):  #109 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #109 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, tuple)  #109 (line in Coconut source)

        if not _coconut_match_check_4:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #110 (line in Coconut source)
                origin = _coconut_sentinel  #110 (line in Coconut source)
                args = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #110 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #110 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_10  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_11  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_4 = True  #110 (line in Coconut source)
            if _coconut_match_check_4:  #110 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #110 (line in Coconut source)
                args = _coconut_match_set_name_args  #110 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, list)  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_4 = False  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #111 (line in Coconut source)
                origin = _coconut_sentinel  #111 (line in Coconut source)
                args = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #111 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #111 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_12  #111 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_13  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #111 (line in Coconut source)
                args = _coconut_match_set_name_args  #111 (line in Coconut source)
                if _is_row(origin):  #111 (line in Coconut source)

                    return _coconut_tail_call_of(_sequence)(  #111 (line in Coconut source)
                        [fromRow(tp) for tp in _parts(origin, args)], tuple if origin is tuple else (lambda xs: origin(*xs)))  #112 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_4 = False  #111 (line in Coconut source)

        if not _coconut_match_check_4:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #114 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #114 (line in Coconut source)
                origin = _coconut_sentinel  #114 (line in Coconut source)
                tp = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #114 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #114 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #114 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_14) == 1):  #114 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_14[0]  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_4 = True  #114 (line in Coconut source)
            if _coconut_match_check_4:  #114 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #114 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #114 (line in Coconut source)
                if origin is Maybe and _is_row(type_parts(tp)[0]):  #114 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #114 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                    return _coconut_tail_call_of(_unless_null)(_width(tp), fromRow(tp))  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_4 = False  #114 (line in Coconut source)

        if not _coconut_match_check_4:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #115 (line in Coconut source)
                origin = _coconut_sentinel  #115 (line in Coconut source)
                args = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #115 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_15  #115 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_16  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_4 = True  #115 (line in Coconut source)
            if _coconut_match_check_4:  #115 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                args = _coconut_match_set_name_args  #115 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(_field_parser(origin, args))  #115 (line in Coconut source)



        if _coconut_match_check_4 is False:  #105 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_parser:', _coconut_match_args, _coconut_match_kwargs)  #105 (line in Coconut source)




def _is_row(origin: T.Any) -> bool:  #118 (line in Coconut source)
    """Whether a type has several columns, going by its fields."""  #119 (line in Coconut source)
    return origin is tuple or (  #120 (line in Coconut source)
        (hasattr)(origin, "_fields") and  #121 (line in Coconut source)
        not (defines)(origin, "__fromField__")  #122 (line in Coconut source)
        and origin not in (Just, UTCTime, Day)  #123 (line in Coconut source)
        and not (_is_subclass)(origin, Wrapper)  #124 (line in Coconut source)
        and not _is_enumeration(origin))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #118 (line in Coconut source)


def _parts(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #129 (line in Coconut source)
    return list(args) if origin is tuple else list(field_types(origin, args).values())  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #129 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _width(tp: T.Any) -> int:  #133 (line in Coconut source)
    """How many columns a type has."""  #134 (line in Coconut source)
    while True:  #133 (line in Coconut source)
        origin, args = type_parts(tp)  #135 (line in Coconut source)
        if (  #136 (line in Coconut source)
            (defines)(origin, "__fromRow__")  #137 (line in Coconut source)
            or origin in (list, T.Any)  #138 (line in Coconut source)
            or (origin is tuple and (not args or args[-1] is ...))):  #139 (line in Coconut source)
            raise TypeError(f"no FromRow instance for Maybe[{_name_of(origin)}], whose columns can't be counted")  #141 (line in Coconut source)
        if origin is Maybe and args:  #142 (line in Coconut source)
            try:  #143 (line in Coconut source)
                _coconut_tre_check_0 = _width is _coconut_recursive_func_0  #143 (line in Coconut source)
            except _coconut.NameError:  #143 (line in Coconut source)
                _coconut_tre_check_0 = False  #143 (line in Coconut source)
            if _coconut_tre_check_0:  #143 (line in Coconut source)
                (tp,) = (args[0],)  #143 (line in Coconut source)
                continue  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                return _coconut_tail_call_of(_width)(args[0])  #143 (line in Coconut source)

        return sum(map(_width, _parts(origin, args))) if _is_row(origin) else 1  #144 (line in Coconut source)
        return None  #133 (line in Coconut source)


_coconut_recursive_func_0 = _width  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #133 (line in Coconut source)


def _sequence(parsers: T.List[RowParser[T.Any]], make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #147 (line in Coconut source)
    """Each of parsers in turn."""  #148 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #149 (line in Coconut source)
        else:  #149 (line in Coconut source)
            try: i = _coconut_lambda_locals_2['i'] if 'i' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #149 (line in Coconut source)
            except _coconut.NameError: pass  #149 (line in Coconut source)
            try: row = _coconut_lambda_locals_2['row'] if 'row' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #149 (line in Coconut source)
            except _coconut.NameError: pass  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #149 (line in Coconut source)
        else:  #149 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #149 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
                _coconut_match_check_5 = False  #149 (line in Coconut source)
                if TYPE_CHECKING:  #149 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #149 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #149 (line in Coconut source)
                    xs = _coconut_sentinel  #149 (line in Coconut source)
                    j = _coconut_sentinel  #149 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
                if _coconut_match_args_len == 1:  #149 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[0]  #149 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 2):  #149 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_17[0]  #149 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_17[1]  #149 (line in Coconut source)
                        if not _coconut_match_kwargs:  #149 (line in Coconut source)
                            _coconut_match_check_5 = True  #149 (line in Coconut source)
                if _coconut_match_check_5:  #149 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #149 (line in Coconut source)
                    j = _coconut_match_set_name_j  #149 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #149 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
                if _coconut_match_check_5 is False:  #149 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)
                return (make(xs), j)  #149 (line in Coconut source)

        return _coconut_lambda_2  #149 (line in Coconut source)
    return RowParser(lambda row, i: (fmap)(((lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), _in_turn(parsers, row, i, ())))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #147 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _in_turn(  #152 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]], row: Row, i: int, done: T.Tuple[T.Any, ...],  #153 (line in Coconut source)
    ) -> Result[T.Any]:  #154 (line in Coconut source)
    while True:  #152 (line in Coconut source)
        if len(done) == len(parsers):  #155 (line in Coconut source)
            return _coconut_tail_call_of(Ok)((done, i))  #156 (line in Coconut source)
        _coconut_case_match_to_0 = parsers[len(done)].run(row, i)  #157 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #158 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #158 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #158 (line in Coconut source)
            x = _coconut_sentinel  #158 (line in Coconut source)
            j = _coconut_sentinel  #158 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ok):  #158 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #158 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #158 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_temp_18[0]  #158 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #158 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_19[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_19[1]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0:  #158 (line in Coconut source)
            x = _coconut_match_set_name_x  #158 (line in Coconut source)
            j = _coconut_match_set_name_j  #158 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #158 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, j)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            try:  #159 (line in Coconut source)
                _coconut_tre_check_0 = _in_turn is _coconut_recursive_func_1  #159 (line in Coconut source)
            except _coconut.NameError:  #159 (line in Coconut source)
                _coconut_tre_check_0 = False  #159 (line in Coconut source)
            if _coconut_tre_check_0:  #159 (line in Coconut source)
                (parsers, row, i, done,) = (parsers, row, j, (*done, x),)  #159 (line in Coconut source)
                continue  #159 (line in Coconut source)
            else:  #159 (line in Coconut source)
                return _coconut_tail_call_of(_in_turn)(parsers, row, j, (*done, x))  #159 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
            errors = _coconut_case_match_to_0  #160 (line in Coconut source)
            return errors  #161 (line in Coconut source)
        return None  #152 (line in Coconut source)

_coconut_recursive_func_1 = _in_turn  #152 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #152 (line in Coconut source)


def _rest(tp: T.Any, make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #164 (line in Coconut source)
    """The columns that are left, all as a tp."""  #165 (line in Coconut source)
    one = field(tp)  #166 (line in Coconut source)
    return RowParser(lambda row, i: _sequence([one,] * (len(row) - i), make).run(row, i))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #164 (line in Coconut source)


def _unless_null(width: int, parser: RowParser[T.Any]) -> RowParser[T.Any]:  #170 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            try: i = _coconut_lambda_locals_3['i'] if 'i' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
            try: row = _coconut_lambda_locals_3['row'] if 'row' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #171 (line in Coconut source)
            except _coconut.NameError: pass  #171 (line in Coconut source)
        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #173 (line in Coconut source)
        else:  #171 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #171 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
                _coconut_match_check_6 = False  #171 (line in Coconut source)
                if TYPE_CHECKING:  #171 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #171 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #171 (line in Coconut source)
                    x = _coconut_sentinel  #171 (line in Coconut source)
                    j = _coconut_sentinel  #171 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #173 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
                if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_args[0]  #171 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list) or _coconut.isinstance(_coconut_match_temp_20, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_20) == 2):  #171 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_20[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_20[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_6 = True  #171 (line in Coconut source)
                if _coconut_match_check_6:  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  #171 (line in Coconut source)
                    j = _coconut_match_set_name_j  #171 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_20, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_20, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_20, _coconut.str_like_types)):  #171 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
                if _coconut_match_check_6 is False:  #171 (line in Coconut source)
                    raise _coconut_FunctionMatchError('else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)
                return (Just(x), j)  #173 (line in Coconut source)

        return _coconut_lambda_3  #171 (line in Coconut source)
    return RowParser(lambda row, i: (  #171 (line in Coconut source)
        Ok((nothing, i + width)) if all(((isinstance)(x, SQLNull) for x in row[i:i + width])) and i + width <= len(row)  #172 (line in Coconut source)
        else (fmap)(((lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), parser.run(row, i))))  #173 (line in Coconut source)


# Running a parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #170 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _mismatch(row: Row, slots: int) -> ConversionFailed:  #180 (line in Coconut source)
    return _coconut_tail_call_of(ConversionFailed)(  #181 (line in Coconut source)
        f"{len(row)} values: {[(_type_name_of(x), _shortened(repr(x))) for x in row]}",  #182 (line in Coconut source)
        f"at least {slots} slots in target type",  #183 (line in Coconut source)
        "mismatch between number of columns to convert and number in target type")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #180 (line in Coconut source)


def _shortened(text: str) -> str:  #188 (line in Coconut source)
    return text if len(text) <= 20 else text[:15] + "[...]"  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortened)  #188 (line in Coconut source)


def _convert(parser: RowParser[T.Any], row: Row) -> T.Any:  #191 (line in Coconut source)
    """What parser makes of a whole row, or an exception."""  #192 (line in Coconut source)
    _coconut_case_match_to_1 = parser.run(row, 0)  #193 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #194 (line in Coconut source)
    if TYPE_CHECKING:  #194 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #194 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #194 (line in Coconut source)
        _coconut_match_set_name_used = _coconut_sentinel  #194 (line in Coconut source)
        x = _coconut_sentinel  #194 (line in Coconut source)
        used = _coconut_sentinel  #194 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Ok):  #194 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_1, Ok, 'Ok', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #194 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_temp_21[0]  #194 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list) or _coconut.isinstance(_coconut_match_temp_22, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_22) == 2):  #194 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_22[0]  #194 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_22[1]  #194 (line in Coconut source)
                _coconut_case_match_check_1 = True  #194 (line in Coconut source)
    if _coconut_case_match_check_1:  #194 (line in Coconut source)
        x = _coconut_match_set_name_x  #194 (line in Coconut source)
        used = _coconut_match_set_name_used  #194 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_22, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_22, _coconut.str_like_types)):  #194 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, used)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #194 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #194 (line in Coconut source)
        if used != len(row):  #195 (line in Coconut source)
            raise _mismatch(row, used)  #196 (line in Coconut source)
        return x  #197 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #198 (line in Coconut source)
        if TYPE_CHECKING:  #198 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #198 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #198 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #198 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_temp_23[0]  #198 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 0):  #198 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #198 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #198 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
            raise ConversionFailed("", "", "unknown error")  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
        if not TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Errors)  #200 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #200 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #200 (line in Coconut source)
                exc = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #200 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                if _coconut_match_temp_25 is not None:  #200 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25[0]  #200 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 1):  #200 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_26[0]  #200 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_26[0]  #200 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_27, ColumnOutOfBounds):  #200 (line in Coconut source)
                            _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, ColumnOutOfBounds, 'ColumnOutOfBounds', 0)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                            if _coconut_match_temp_28 is not None:  #200 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #200 (line in Coconut source)
            if _coconut_case_match_check_1:  #200 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #200 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #200 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([ColumnOutOfBounds() as exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #200 (line in Coconut source)
            raise _mismatch(row, exc.errorColumnIndex)  #201 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #202 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #202 (line in Coconut source)
            if TYPE_CHECKING:  #202 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #202 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #202 (line in Coconut source)
                exc = _coconut_sentinel  #202 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #202 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #202 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_29[0]  #202 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list) or _coconut.isinstance(_coconut_match_temp_30, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_30) == 1):  #202 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_30[0]  #202 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #202 (line in Coconut source)
            if _coconut_case_match_check_1:  #202 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #202 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_30, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_30, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_30, _coconut.str_like_types)):  #202 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #202 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #202 (line in Coconut source)
            raise exc  #203 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #204 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #204 (line in Coconut source)
            if TYPE_CHECKING:  #204 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #204 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #204 (line in Coconut source)
                errors = _coconut_sentinel  #204 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #204 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                if _coconut_match_temp_31 is not None:  #204 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_31[0]  #204 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_case_match_check_1:  #204 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #204 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #204 (line in Coconut source)
            raise ManyErrors(errors)  #205 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #193 (line in Coconut source)
        if TYPE_CHECKING:  #193 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #193 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #193 (line in Coconut source)
                _coconut.match_already_handled()  #193 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Ok, 1)[0] or Ok):  #193 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #193 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Ok)(_coconut_case_match_to_1)[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #193 (line in Coconut source)
                    _coconut.match_already_handled()  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #193 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #193 (line in Coconut source)
            else:  #193 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #193 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #191 (line in Coconut source)


__all__ = [  #208 (line in Coconut source)
    "ColumnOutOfBounds",  #209 (line in Coconut source)
    "RowParser",  #210 (line in Coconut source)
    "fieldWith",  #211 (line in Coconut source)
    "field",  #212 (line in Coconut source)
    "numFieldsRemaining",  #213 (line in Coconut source)
    "fromRow"]  #214 (line in Coconut source)
