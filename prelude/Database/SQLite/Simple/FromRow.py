#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaac505c1

# Compiled with Coconut version 3.4.0-post_dev31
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
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.util import field_types  #25 (line in Coconut source)
from prelude.util import type_parts  #25 (line in Coconut source)


if TYPE_CHECKING:  #28 (line in Coconut source)
    Row = _coconut.TypeAliasType("Row", 'T.Tuple[SQLData, ...]')  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    Row = _coconut_type_alias('Row', 'T.Tuple[SQLData, ...]', _coconut.globals())  #28 (line in Coconut source)



class ColumnOutOfBounds(Exception):  #31 (line in Coconut source)
    """
    newtype ColumnOutOfBounds = ColumnOutOfBounds { errorColumnIndex :: Int }
    """  #34 (line in Coconut source)
    @property  #35 (line in Coconut source)
    def errorColumnIndex(self) -> int:  #36 (line in Coconut source)
        return self.args[0]  #36 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #36 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #39 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #46 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #54 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #61 (line in Coconut source)
if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.Tuple['_coconut.typing.Callable[[Row, int], Result[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('run',)  #39 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[Row, int], Result[T.Any]]') -> 'RowParser[_coconut.typing.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Row, int], Result[T.Any]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_RowParser(_coconut.typing.NamedTuple("RowParser", [("run", '_coconut.typing.Callable[[Row, int], Result[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class RowParser(_coconut_data_fields_RowParser[_coconut_typevar_A_0], Monadic[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
    """
    newtype RowParser a
    -- a Monad and an Alternative that takes columns from the left of a row;
    --  run gives the result with the index of the next column
    """  #44 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('run',)  #39 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        run: _coconut.typing.Callable[[Row, int], Result[T.Any]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)

    @staticmethod  #45 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> RowParser[_coconut_typevar_B_0]:  #46 (line in Coconut source)
        return RowParser(lambda _, i: Ok((x, i)))  #46 (line in Coconut source)


    @staticmethod  #48 (line in Coconut source)
    def __fail__(msg: str) -> RowParser[T.Any]:  # type: ignore  #49 (line in Coconut source)
        return RowParser(lambda _, _i: Result.__fail__(msg))  # type: ignore  #49 (line in Coconut source)


    @staticmethod  #51 (line in Coconut source)
    def __empty__() -> RowParser[T.Any]:  #52 (line in Coconut source)
        return RowParser(lambda _, _i: Errors([]))  #52 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_1]) -> RowParser[_coconut_typevar_B_1]:  #54 (line in Coconut source)
        def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                try: i = _coconut_lambda_locals_0['i'] if 'i' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #55 (line in Coconut source)
                except _coconut.NameError: pass  #55 (line in Coconut source)
                try: row = _coconut_lambda_locals_0['row'] if 'row' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #55 (line in Coconut source)
                except _coconut.NameError: pass  #55 (line in Coconut source)
            if TYPE_CHECKING:  #55 (line in Coconut source)
                _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #55 (line in Coconut source)
            else:  #55 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #55 (line in Coconut source)
                def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #55 (line in Coconut source)
                    _coconut_match_check_0 = False  #55 (line in Coconut source)
                    if TYPE_CHECKING:  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #55 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #55 (line in Coconut source)
                        x = _coconut_sentinel  #55 (line in Coconut source)
                        j = _coconut_sentinel  #55 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #55 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #55 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #55 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #55 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #55 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_args[0]  #55 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #55 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_0[1]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_0 = True  #55 (line in Coconut source)
                    if _coconut_match_check_0:  #55 (line in Coconut source)
                        x = _coconut_match_set_name_x  #55 (line in Coconut source)
                        j = _coconut_match_set_name_j  #55 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)
                    if _coconut_match_check_0 is False:  #55 (line in Coconut source)
                        raise _coconut_FunctionMatchError('RowParser((row, i) => self.run(row, i).__fmap__(def ((x, j)) => (func(x), j)))', _coconut_match_args)  #55 (line in Coconut source)
                    return (func(x), j)  #55 (line in Coconut source)

            return _coconut_lambda_0  #55 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__fmap__(((lambda _coconut_lambda_arg_0: ([((func(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #55 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], RowParser[_coconut_typevar_B_2]]) -> RowParser[_coconut_typevar_B_2]:  #57 (line in Coconut source)
        def _coconut_lambda_builder_1(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #58 (line in Coconut source)
            else:  #57 (line in Coconut source)
                try: i = _coconut_lambda_locals_1['i'] if 'i' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #57 (line in Coconut source)
                except _coconut.NameError: pass  #57 (line in Coconut source)
                try: row = _coconut_lambda_locals_1['row'] if 'row' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[1]()  #57 (line in Coconut source)
                except _coconut.NameError: pass  #57 (line in Coconut source)
            if TYPE_CHECKING:  #57 (line in Coconut source)
                _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #58 (line in Coconut source)
            else:  #57 (line in Coconut source)
                @_coconut_tco  #57 (line in Coconut source)
                @_coconut_match_params('1 _coconut_match_arg_0')  #57 (line in Coconut source)
                def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #57 (line in Coconut source)
                    _coconut_match_check_1 = False  #57 (line in Coconut source)
                    if TYPE_CHECKING:  #57 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_sentinel  #57 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_sentinel  #57 (line in Coconut source)
                        x = _coconut_sentinel  #57 (line in Coconut source)
                        j = _coconut_sentinel  #57 (line in Coconut source)
                    _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #57 (line in Coconut source)
                    if _coconut_match_first_arg is not _coconut_sentinel:  #57 (line in Coconut source)
                        _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #57 (line in Coconut source)
                    _coconut_match_args_len = _coconut.len(_coconut_match_args)  #57 (line in Coconut source)
                    if _coconut_match_args_len == 1:  #57 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_args[0]  #57 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #57 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #57 (line in Coconut source)
                            _coconut_match_set_name_j = _coconut_match_temp_1[1]  #57 (line in Coconut source)
                            if not _coconut_match_kwargs:  #57 (line in Coconut source)
                                _coconut_match_check_1 = True  #57 (line in Coconut source)
                    if _coconut_match_check_1:  #57 (line in Coconut source)
                        x = _coconut_match_set_name_x  #57 (line in Coconut source)
                        j = _coconut_match_set_name_j  #57 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #57 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #57 (line in Coconut source)
                    if _coconut_match_check_1 is False:  #57 (line in Coconut source)
                        raise _coconut_FunctionMatchError('(row, i) => self.run(row, i).__bind__(def ((x, j)) => (func(x) `asTypeOf` self).run(row, j))', _coconut_match_args)  #57 (line in Coconut source)
                    return _coconut_tail_call_of(((asTypeOf)(func(x), self)).run)(row, j)  #58 (line in Coconut source)

            return _coconut_lambda_1  #57 (line in Coconut source)
        return RowParser(  #57 (line in Coconut source)
            lambda row, i: self.run(row, i).__bind__(((lambda _coconut_lambda_arg_0: ([(((asTypeOf)(func(x), self)).run(row, j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, ))))))  #58 (line in Coconut source)


    def __alt__(self, other: RowParser[_coconut_typevar_B_3]) -> RowParser[_coconut.typing.Union[_coconut_typevar_A_0, _coconut_typevar_B_3]]:  #61 (line in Coconut source)
        return RowParser(lambda row, i: self.run(row, i).__alt__(other.run(row, i)))  #62 (line in Coconut source)


    def __repr__(self) -> str:  #64 (line in Coconut source)
        return "<RowParser>"  #64 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #64 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #67 (line in Coconut source)

def fieldWith(parser: FieldParser[_coconut_typevar_A_1]) -> RowParser[_coconut_typevar_A_1]:  #67 (line in Coconut source)
    """
    fieldWith :: FieldParser a -> RowParser a
    -- the next column, converted with parser
    """  #71 (line in Coconut source)
    return RowParser(lambda row, i:  #72 (line in Coconut source)
        ((fmap)(lambda x: (x, i + 1), parser(Field(row[i], i))) if i < len(row) else Errors([ColumnOutOfBounds(i + 1),])))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fieldWith)  #67 (line in Coconut source)


if TYPE_CHECKING:  #77 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #77 (line in Coconut source)
    @_coconut.typing.overload  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def field(tp: type[_coconut_typevar_A_2]) -> RowParser[_coconut_typevar_A_2]:  #77 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
    @_coconut.typing.overload  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def field(tp: T.Any) -> RowParser[T.Any]:  #77 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    def field(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #77 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #77 (line in Coconut source)
else:  #77 (line in Coconut source)
    @_coconut_tco  #77 (line in Coconut source)
    @_coconut_match_params('0 tp')  #81 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
        """
    field :: FromField a => RowParser a
    -- the next column, as a tp
    """  #77 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #77 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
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

        if _coconut_match_check_2 is False:  #77 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]:', _coconut_match_args)  #77 (line in Coconut source)




numFieldsRemaining: RowParser[int] = RowParser(lambda row, i: Ok((len(row) - i, i)))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


if TYPE_CHECKING:  #91 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #91 (line in Coconut source)
    @_coconut.typing.overload  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def fromRow(tp: type[_coconut_typevar_A_3]) -> RowParser[_coconut_typevar_A_3]:  #91 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
    @_coconut.typing.overload  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def fromRow(tp: T.Any) -> RowParser[T.Any]:  #91 (line in Coconut source)
        """
    fromRow :: FromRow a => RowParser a
    -- overridden by a static __fromRow__(*args) method, where args are the
    --  type's arguments; a type that's one column is also a row of one, a
    --  Maybe of a row is Nothing if all of its columns are NULL (as in a
    --  LEFT JOIN), and T.Any is a tuple of whatever there is
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
    @_coconut_tco  #91 (line in Coconut source)
    def fromRow(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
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
        if not _coconut_match_check_3:  #101 (line in Coconut source)
            if TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #101 (line in Coconut source)
                tp = _coconut_sentinel  #101 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #101 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_3  #101 (line in Coconut source)
                if not _coconut_match_kwargs:  #101 (line in Coconut source)
                    _coconut_match_check_3 = True  #101 (line in Coconut source)
            if _coconut_match_check_3:  #101 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #101 (line in Coconut source)

                origin, args = type_parts(tp)  #102 (line in Coconut source)
                return _coconut_tail_call_of(_row_parser)(origin, args)  #103 (line in Coconut source)



        if _coconut_match_check_3 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromRow[A]:', _coconut_match_args)  #91 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def _row_parser(origin: T.Any, args: T.Tuple[T.Any, ...]) -> RowParser[T.Any]:  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'RowParser[T.Any]'})  #107 (line in Coconut source)
    def _row_parser(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_4:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #108 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #108 (line in Coconut source)
                origin = _coconut_sentinel  #108 (line in Coconut source)
                args = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #108 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #108 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_4  #108 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_5  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_4 = True  #108 (line in Coconut source)
            if _coconut_match_check_4:  #108 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #108 (line in Coconut source)
                args = _coconut_match_set_name_args  #108 (line in Coconut source)
                if (defines)(origin, "__fromRow__"):  #108 (line in Coconut source)

                    return _coconut_tail_call_of(method(origin, "__fromRow__"))(*args)  #108 (line in Coconut source)
                else:  #108 (line in Coconut source)
                    _coconut_match_check_4 = False  #108 (line in Coconut source)

        if not _coconut_match_check_4:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #109 (line in Coconut source)
                origin = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #109 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_4 = True  #109 (line in Coconut source)
            if _coconut_match_check_4:  #109 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #109 (line in Coconut source)
                if origin in (T.Any, object):  #109 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(T.Any, tuple)  #109 (line in Coconut source)
                else:  #109 (line in Coconut source)
                    _coconut_match_check_4 = False  #109 (line in Coconut source)

        if not _coconut_match_check_4:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #110 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_sentinel  #110 (line in Coconut source)
                args = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                if _coconut_match_args[0] == tuple:  #110 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #110 (line in Coconut source)
                    _coconut_match_set_name_args = _coconut_match_temp_6  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_4 = True  #110 (line in Coconut source)
            _coconut_match_temp_7 = False  #110 (line in Coconut source)
            _coconut_match_temp_8 = False  #110 (line in Coconut source)
            if _coconut_match_check_4:  #110 (line in Coconut source)
                _coconut_match_check_4 = False  #110 (line in Coconut source)
                if not _coconut_match_check_4:  #110 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 0):  #110 (line in Coconut source)
                        _coconut_match_check_4 = True  #110 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #110 (line in Coconut source)
                        _coconut_match_temp_7 = True  #110 (line in Coconut source)

                if not _coconut_match_check_4:  #110 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 2) and (_coconut_match_temp_6[1] == ...):  #110 (line in Coconut source)
                        _coconut_match_check_4 = True  #110 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #110 (line in Coconut source)
                        _coconut_match_temp_8 = True  #110 (line in Coconut source)


            if _coconut_match_check_4:  #110 (line in Coconut source)
                args = _coconut_match_set_name_args  #110 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (_coconut_match_temp_7 or _coconut_match_temp_8):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, tuple)  #110 (line in Coconut source)

        if not _coconut_match_check_4:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #111 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #111 (line in Coconut source)
                origin = _coconut_sentinel  #111 (line in Coconut source)
                args = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #111 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #111 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_9  #111 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_10  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_4 = True  #111 (line in Coconut source)
            if _coconut_match_check_4:  #111 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #111 (line in Coconut source)
                args = _coconut_match_set_name_args  #111 (line in Coconut source)
                if origin in (list, _abc.Sequence, _abc.Iterable):  #111 (line in Coconut source)

                    return _coconut_tail_call_of(_rest)(args[0] if args else T.Any, list)  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut_match_check_4 = False  #111 (line in Coconut source)

        if not _coconut_match_check_4:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #112 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #112 (line in Coconut source)
                origin = _coconut_sentinel  #112 (line in Coconut source)
                args = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #112 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #112 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_11  #112 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_12  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_4 = True  #112 (line in Coconut source)
            if _coconut_match_check_4:  #112 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #112 (line in Coconut source)
                args = _coconut_match_set_name_args  #112 (line in Coconut source)
                if _is_row(origin):  #112 (line in Coconut source)

                    return _coconut_tail_call_of(_sequence)(  #112 (line in Coconut source)
                        [fromRow(tp) for tp in _parts(origin, args)], tuple if origin is tuple else (lambda xs: origin(*xs)))  #113 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_4 = False  #112 (line in Coconut source)

        if not _coconut_match_check_4:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #115 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #115 (line in Coconut source)
                origin = _coconut_sentinel  #115 (line in Coconut source)
                tp = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #115 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #115 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #115 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #115 (line in Coconut source)
                    _coconut_match_set_name_tp = _coconut_match_temp_13[0]  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_4 = True  #115 (line in Coconut source)
            if _coconut_match_check_4:  #115 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #115 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #115 (line in Coconut source)
                if origin is Maybe and _is_row(type_parts(tp)[0]):  #115 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #115 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _row_parser:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                    return _coconut_tail_call_of(_unless_null)(_width(tp), fromRow(tp))  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    _coconut_match_check_4 = False  #115 (line in Coconut source)

        if not _coconut_match_check_4:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if TYPE_CHECKING:  #116 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_sentinel  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_sentinel  #116 (line in Coconut source)
                origin = _coconut_sentinel  #116 (line in Coconut source)
                args = _coconut_sentinel  #116 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #116 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #116 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_14  #116 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_15  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_4 = True  #116 (line in Coconut source)
            if _coconut_match_check_4:  #116 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #116 (line in Coconut source)
                args = _coconut_match_set_name_args  #116 (line in Coconut source)

                return _coconut_tail_call_of(fieldWith)(_field_parser(origin, args))  #116 (line in Coconut source)



        if _coconut_match_check_4 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _row_parser:', _coconut_match_args)  #106 (line in Coconut source)




def _is_row(origin: T.Any) -> bool:  #119 (line in Coconut source)
    """Whether a type has several columns, going by its fields."""  #120 (line in Coconut source)
    return origin is tuple or (  #121 (line in Coconut source)
        (hasattr)(origin, "_fields") and  #122 (line in Coconut source)
        not (defines)(origin, "__fromField__")  #123 (line in Coconut source)
        and origin not in (Just, UTCTime, Day)  #124 (line in Coconut source)
        and not (_is_subclass)(origin, Wrapper)  #125 (line in Coconut source)
        and not _is_enumeration(origin))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_row)  #119 (line in Coconut source)


def _parts(origin: T.Any, args: T.Tuple[T.Any, ...]) -> T.List[T.Any]:  #130 (line in Coconut source)
    return list(args) if origin is tuple else list(field_types(origin, args).values())  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parts)  #130 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def _width(tp: T.Any) -> int:  #134 (line in Coconut source)
    """How many columns a type has."""  #135 (line in Coconut source)
    while True:  #134 (line in Coconut source)
        origin, args = type_parts(tp)  #136 (line in Coconut source)
        if (  #137 (line in Coconut source)
            (defines)(origin, "__fromRow__")  #138 (line in Coconut source)
            or origin in (list, T.Any)  #139 (line in Coconut source)
            or (origin is tuple and (not args or args[-1] is ...))):  #140 (line in Coconut source)
            raise TypeError(f"no FromRow instance for Maybe[{_name_of(origin)}], whose columns can't be counted")  #142 (line in Coconut source)
        if origin is Maybe and args:  #143 (line in Coconut source)
            try:  #144 (line in Coconut source)
                _coconut_tre_check_0 = _width is _coconut_recursive_func_0  #144 (line in Coconut source)
            except _coconut.NameError:  #144 (line in Coconut source)
                _coconut_tre_check_0 = False  #144 (line in Coconut source)
            if _coconut_tre_check_0:  #144 (line in Coconut source)
                (tp,) = (args[0],)  #144 (line in Coconut source)
                continue  #144 (line in Coconut source)
            else:  #144 (line in Coconut source)
                return _coconut_tail_call_of(_width)(args[0])  #144 (line in Coconut source)

        return sum(map(_width, _parts(origin, args))) if _is_row(origin) else 1  #145 (line in Coconut source)
        return None  #134 (line in Coconut source)


_coconut_recursive_func_0 = _width  #134 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_width)  #134 (line in Coconut source)


def _sequence(parsers: T.List[RowParser[T.Any]], make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #148 (line in Coconut source)
    """Each of parsers in turn."""  #149 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_2, _coconut_lambda_refs_2):  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #150 (line in Coconut source)
        else:  #150 (line in Coconut source)
            try: i = _coconut_lambda_locals_2['i'] if 'i' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[0]()  #150 (line in Coconut source)
            except _coconut.NameError: pass  #150 (line in Coconut source)
            try: row = _coconut_lambda_locals_2['row'] if 'row' in _coconut_lambda_locals_2 else _coconut_lambda_refs_2()[1]()  #150 (line in Coconut source)
            except _coconut.NameError: pass  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #150 (line in Coconut source)
        else:  #150 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #150 (line in Coconut source)
            def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
                _coconut_match_check_5 = False  #150 (line in Coconut source)
                if TYPE_CHECKING:  #150 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_sentinel  #150 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #150 (line in Coconut source)
                    xs = _coconut_sentinel  #150 (line in Coconut source)
                    j = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #150 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
                if _coconut_match_args_len == 1:  #150 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[0]  #150 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list) or _coconut.isinstance(_coconut_match_temp_16, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_16) == 2):  #150 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_16[0]  #150 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_16[1]  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_5 = True  #150 (line in Coconut source)
                if _coconut_match_check_5:  #150 (line in Coconut source)
                    xs = _coconut_match_set_name_xs  #150 (line in Coconut source)
                    j = _coconut_match_set_name_j  #150 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_16, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_16, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_16, _coconut.str_like_types)):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
                if _coconut_match_check_5 is False:  #150 (line in Coconut source)
                    raise _coconut_FunctionMatchError('RowParser((row, i) => _in_turn(parsers, row, i, ()) |> fmap$(def ((xs, j)) => (make(xs), j)))', _coconut_match_args)  #150 (line in Coconut source)
                return (make(xs), j)  #150 (line in Coconut source)

        return _coconut_lambda_2  #150 (line in Coconut source)
    return RowParser(lambda row, i: (fmap)(((lambda _coconut_lambda_arg_0: ([((make(xs), j)) for [xs, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), _in_turn(parsers, row, i, ())))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sequence)  #148 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _in_turn(  #153 (line in Coconut source)
    parsers: T.List[RowParser[T.Any]], row: Row, i: int, done: T.Tuple[T.Any, ...],  #154 (line in Coconut source)
    ) -> Result[T.Any]:  #155 (line in Coconut source)
    while True:  #153 (line in Coconut source)
        if len(done) == len(parsers):  #156 (line in Coconut source)
            return _coconut_tail_call_of(Ok)((done, i))  #157 (line in Coconut source)
        _coconut_case_match_to_0 = parsers[len(done)].run(row, i)  #158 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #159 (line in Coconut source)
        if TYPE_CHECKING:  #159 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #159 (line in Coconut source)
            _coconut_match_set_name_j = _coconut_sentinel  #159 (line in Coconut source)
            x = _coconut_sentinel  #159 (line in Coconut source)
            j = _coconut_sentinel  #159 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ok):  #159 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, Ok, 'Ok', 1)  # type: _coconut.matched_fields  #159 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #159 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_temp_17[0]  #159 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_18) == 2):  #159 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_18[0]  #159 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_match_temp_18[1]  #159 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #159 (line in Coconut source)
        if _coconut_case_match_check_0:  #159 (line in Coconut source)
            x = _coconut_match_set_name_x  #159 (line in Coconut source)
            j = _coconut_match_set_name_j  #159 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #159 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, j)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
            try:  #160 (line in Coconut source)
                _coconut_tre_check_0 = _in_turn is _coconut_recursive_func_1  #160 (line in Coconut source)
            except _coconut.NameError:  #160 (line in Coconut source)
                _coconut_tre_check_0 = False  #160 (line in Coconut source)
            if _coconut_tre_check_0:  #160 (line in Coconut source)
                (parsers, row, i, done,) = (parsers, row, j, (*done, x),)  #160 (line in Coconut source)
                continue  #160 (line in Coconut source)
            else:  #160 (line in Coconut source)
                return _coconut_tail_call_of(_in_turn)(parsers, row, j, (*done, x))  #160 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
            errors = _coconut_case_match_to_0  #161 (line in Coconut source)
            return errors  #162 (line in Coconut source)
        return None  #153 (line in Coconut source)

_coconut_recursive_func_1 = _in_turn  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_turn)  #153 (line in Coconut source)


def _rest(tp: T.Any, make: _coconut.typing.Callable[[T.Any], T.Any]) -> RowParser[T.Any]:  #165 (line in Coconut source)
    """The columns that are left, all as a tp."""  #166 (line in Coconut source)
    one = field(tp)  #167 (line in Coconut source)
    return RowParser(lambda row, i: _sequence([one,] * (len(row) - i), make).run(row, i))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rest)  #165 (line in Coconut source)


def _unless_null(width: int, parser: RowParser[T.Any]) -> RowParser[T.Any]:  #171 (line in Coconut source)
    def _coconut_lambda_builder_3(_coconut_lambda_locals_3, _coconut_lambda_refs_3):  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            i = row = _coconut.typing.cast(_coconut.typing.Any, None)  #172 (line in Coconut source)
        else:  #172 (line in Coconut source)
            try: i = _coconut_lambda_locals_3['i'] if 'i' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[0]()  #172 (line in Coconut source)
            except _coconut.NameError: pass  #172 (line in Coconut source)
            try: row = _coconut_lambda_locals_3['row'] if 'row' in _coconut_lambda_locals_3 else _coconut_lambda_refs_3()[1]()  #172 (line in Coconut source)
            except _coconut.NameError: pass  #172 (line in Coconut source)
        if TYPE_CHECKING:  #172 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #174 (line in Coconut source)
        else:  #172 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #172 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
                _coconut_match_check_6 = False  #172 (line in Coconut source)
                if TYPE_CHECKING:  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #172 (line in Coconut source)
                    _coconut_match_set_name_j = _coconut_sentinel  #172 (line in Coconut source)
                    x = _coconut_sentinel  #172 (line in Coconut source)
                    j = _coconut_sentinel  #172 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
                if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[0]  #172 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_19) == 2):  #172 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19[0]  #172 (line in Coconut source)
                        _coconut_match_set_name_j = _coconut_match_temp_19[1]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_6 = True  #172 (line in Coconut source)
                if _coconut_match_check_6:  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  #172 (line in Coconut source)
                    j = _coconut_match_set_name_j  #172 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #172 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
                if _coconut_match_check_6 is False:  #172 (line in Coconut source)
                    raise _coconut_FunctionMatchError('else parser.run(row, i) |> fmap$(def ((x, j)) => (Just(x), j))', _coconut_match_args)  #172 (line in Coconut source)
                return (Just(x), j)  #174 (line in Coconut source)

        return _coconut_lambda_3  #172 (line in Coconut source)
    return RowParser(lambda row, i: (  #172 (line in Coconut source)
        Ok((nothing, i + width)) if all(((isinstance)(x, SQLNull) for x in row[i:i + width])) and i + width <= len(row)  #173 (line in Coconut source)
        else (fmap)(((lambda _coconut_lambda_arg_0: ([((Just(x), j)) for [x, j] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_3(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: i, lambda: row, )))), parser.run(row, i))))  #174 (line in Coconut source)


# Running a parser:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless_null)  #171 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _mismatch(row: Row, slots: int) -> ConversionFailed:  #181 (line in Coconut source)
    return _coconut_tail_call_of(ConversionFailed)(  #182 (line in Coconut source)
        f"{len(row)} values: {[(_type_name_of(x), _shortened(repr(x))) for x in row]}",  #183 (line in Coconut source)
        f"at least {slots} slots in target type",  #184 (line in Coconut source)
        "mismatch between number of columns to convert and number in target type")  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mismatch)  #181 (line in Coconut source)


def _shortened(text: str) -> str:  #189 (line in Coconut source)
    return text if len(text) <= 20 else text[:15] + "[...]"  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shortened)  #189 (line in Coconut source)


def _convert(parser: RowParser[T.Any], row: Row) -> T.Any:  #192 (line in Coconut source)
    """What parser makes of a whole row, or an exception."""  #193 (line in Coconut source)
    _coconut_case_match_to_1 = parser.run(row, 0)  #194 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #195 (line in Coconut source)
    if TYPE_CHECKING:  #195 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #195 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #195 (line in Coconut source)
        _coconut_match_set_name_used = _coconut_sentinel  #195 (line in Coconut source)
        x = _coconut_sentinel  #195 (line in Coconut source)
        used = _coconut_sentinel  #195 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Ok):  #195 (line in Coconut source)
        _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_1, Ok, 'Ok', 1)  # type: _coconut.matched_fields  #195 (line in Coconut source)
        if _coconut_match_temp_20 is not None:  #195 (line in Coconut source)
            _coconut_match_temp_21 = _coconut_match_temp_20[0]  #195 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 2):  #195 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_21[0]  #195 (line in Coconut source)
                _coconut_match_set_name_used = _coconut_match_temp_21[1]  #195 (line in Coconut source)
                _coconut_case_match_check_1 = True  #195 (line in Coconut source)
    if _coconut_case_match_check_1:  #195 (line in Coconut source)
        x = _coconut_match_set_name_x  #195 (line in Coconut source)
        used = _coconut_match_set_name_used  #195 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #195 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Ok((x, used)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #195 (line in Coconut source)
        if used != len(row):  #196 (line in Coconut source)
            raise _mismatch(row, used)  #197 (line in Coconut source)
        return x  #198 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #199 (line in Coconut source)
        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #199 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #199 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut.matched_fields  #199 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #199 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_temp_22[0]  #199 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list) or _coconut.isinstance(_coconut_match_temp_23, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_23) == 0):  #199 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #199 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_23, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_23, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_23, _coconut.str_like_types)):  #199 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #199 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #199 (line in Coconut source)
            raise ConversionFailed("", "", "unknown error")  #200 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #201 (line in Coconut source)
        if not TYPE_CHECKING:  #201 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Errors)  #201 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #201 (line in Coconut source)
            if TYPE_CHECKING:  #201 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #201 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #201 (line in Coconut source)
                exc = _coconut_sentinel  #201 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #201 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut.matched_fields  #201 (line in Coconut source)
                if _coconut_match_temp_24 is not None:  #201 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24[0]  #201 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 1):  #201 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_25[0]  #201 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #201 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, ColumnOutOfBounds):  #201 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, ColumnOutOfBounds, 'ColumnOutOfBounds', 0)  # type: _coconut.matched_fields  #201 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #201 (line in Coconut source)
                                _coconut_case_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_case_match_check_1:  #201 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #201 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #201 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([ColumnOutOfBounds() as exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #201 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #201 (line in Coconut source)
            raise _mismatch(row, exc.errorColumnIndex)  #202 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #203 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #203 (line in Coconut source)
            if TYPE_CHECKING:  #203 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #203 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #203 (line in Coconut source)
                exc = _coconut_sentinel  #203 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #203 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut.matched_fields  #203 (line in Coconut source)
                if _coconut_match_temp_28 is not None:  #203 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_temp_28[0]  #203 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 1):  #203 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_29[0]  #203 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_case_match_check_1:  #203 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #203 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #203 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Errors([exc]):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #203 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #203 (line in Coconut source)
            raise exc  #204 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #205 (line in Coconut source)
                _coconut_match_set_name_errors = _coconut_sentinel  #205 (line in Coconut source)
                errors = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Errors):  #205 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_1, Errors, 'Errors', 1)  # type: _coconut.matched_fields  #205 (line in Coconut source)
                if _coconut_match_temp_30 is not None:  #205 (line in Coconut source)
                    _coconut_match_set_name_errors = _coconut_match_temp_30[0]  #205 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_case_match_check_1:  #205 (line in Coconut source)
                errors = _coconut_match_set_name_errors  #205 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #205 (line in Coconut source)
            raise ManyErrors(errors)  #206 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #194 (line in Coconut source)
        if TYPE_CHECKING:  #194 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #194 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Errors, 1)[0] or Errors):  #194 (line in Coconut source)
                _coconut.match_already_handled()  #194 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Ok, 1)[0] or Ok):  #194 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #194 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.fields_of(Ok)(_coconut_case_match_to_1)[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #194 (line in Coconut source)
                    _coconut.match_already_handled()  #194 (line in Coconut source)
                else:  #194 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #194 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #194 (line in Coconut source)
            else:  #194 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #194 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #192 (line in Coconut source)


__all__ = [  #209 (line in Coconut source)
    "ColumnOutOfBounds",  #210 (line in Coconut source)
    "RowParser",  #211 (line in Coconut source)
    "fieldWith",  #212 (line in Coconut source)
    "field",  #213 (line in Coconut source)
    "numFieldsRemaining",  #214 (line in Coconut source)
    "fromRow"]  #215 (line in Coconut source)
