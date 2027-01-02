#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe957066f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Hasql/Decoders.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hasql.Decoders: how a statement's results are read.

A Result is made from a Row, by how many of them there should be, and a Row
from columns, in the order that the statement has them:

    data Person(name: str, age: Maybe[int])

    person: Row[Person] = liftA2(
        Person, column(nonNullable(text)), column(nullable(int4))
    )

    people: Result[Person[]] = rowList(person)

Their types have to be exactly those that the server says the columns have,
so that what's wrong shows at the first run, not at the first odd value.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import builtins as _builtins  #19 (line in Coconut source)
if TYPE_CHECKING:  #20 (line in Coconut source)
    import typing as T  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    try:  #20 (line in Coconut source)
        T = _coconut.typing  #20 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #20 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #20 (line in Coconut source)

from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import Unit  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.base.types import maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.Aeson.Types import Value as _JSON  #34 (line in Coconut source)
from prelude.Data.IP import AddrRange  #35 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #36 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #37 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #38 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #38 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #39 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #39 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #39 (line in Coconut source)
from prelude.Data.UUID import UUID  #40 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import CommandOk  #41 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Diagnostics  #41 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import EmptyQuery  #41 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import Result as _Answer  #41 (line in Coconut source)
from prelude.Database.PostgreSQL.LibPQ import TuplesOk  #41 (line in Coconut source)
from prelude.Hasql.Errors import CellError  #44 (line in Coconut source)
from prelude.Hasql.Errors import CellRowError  #44 (line in Coconut source)
from prelude.Hasql.Errors import DeserializationCellError  #44 (line in Coconut source)
from prelude.Hasql.Errors import RefinementRowError  #44 (line in Coconut source)
from prelude.Hasql.Errors import RowError  #44 (line in Coconut source)
from prelude.Hasql.Errors import RowStatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import ServerError  #44 (line in Coconut source)
from prelude.Hasql.Errors import ServerStatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import StatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedColumnCountStatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedColumnTypeStatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedNullCellError  #44 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedResultStatementError  #44 (line in Coconut source)
from prelude.Hasql.Errors import UnexpectedRowCountStatementError  #44 (line in Coconut source)
from prelude.Hasql.Internal import NonNullable  #60 (line in Coconut source)
from prelude.Hasql.Internal import Nullable  #60 (line in Coconut source)
from prelude.Hasql.Internal import NullableOrNot  #60 (line in Coconut source)
from prelude.Hasql.Internal import Resolver  #60 (line in Coconut source)
from prelude.Hasql.Internal import TYPES  #60 (line in Coconut source)
from prelude.Hasql.Internal import Typed  #60 (line in Coconut source)
from prelude.Hasql.Internal import TypeInfo  #60 (line in Coconut source)
from prelude.Hasql.Internal import TypeName  #60 (line in Coconut source)
from prelude.PostgreSQL.Binary import Decoding as _Binary  #63 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import AnyRange  #64 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Multirange  #64 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    _Names = _coconut.TypeAliasType("_Names", 'T.Tuple[TypeName, ...]')  # type: _coconut.typing.TypeAlias  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    _Names = _coconut_type_alias('_Names', 'T.Tuple[TypeName, ...]', _coconut.globals())  #67 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #81 (line in Coconut source)
if TYPE_CHECKING:  #70 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.typing.Tuple['Typed', '_Names', '_coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]]', 'T.Tuple[int, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
        __match_args__ = ('tp', 'needs', 'decoder', 'also')  #70 (line in Coconut source)
        def __new__(cls,  #70 (line in Coconut source)
            tp: 'Typed',  #71 (line in Coconut source)
            needs: '_Names',  #72 (line in Coconut source)
            decoder: '_coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]]',  #73 (line in Coconut source)
            also: 'T.Tuple[int, ...]'):  #74 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def tp(self) -> 'Typed':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def needs(self) -> '_Names':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def decoder(self) -> '_coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
        @_coconut.property  #70 (line in Coconut source)
        def also(self) -> 'T.Tuple[int, ...]':  #70 (line in Coconut source)
            raise _coconut.NotImplementedError()  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    class _coconut_data_fields_Value(_coconut.NamedTuple("Value", [("tp", 'Typed'), ("needs", '_Names'), ("decoder", '_coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]]'), ("also", 'T.Tuple[int, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
        __slots__ = ()  #70 (line in Coconut source)
class Value(_coconut_data_fields_Value[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #70 (line in Coconut source)
    """
    data Value a
    -- how values of one type are read
    """  #79 (line in Coconut source)

    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'decoder', 'also')  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        tp: Typed  #70 (line in Coconut source)
        needs: _Names  #70 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]]  #70 (line in Coconut source)
        also: T.Tuple[int, ...]  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, decoder, also,) = _coconut.data_field_getters(4)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    def __new__(cls,  #70 (line in Coconut source)
        tp: Typed,  #71 (line in Coconut source)
        needs: _Names,  #72 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Value[_coconut_typevar_A_0]],  #73 (line in Coconut source)
        also: T.Tuple[int, ...]=()):  #74 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tp, needs, decoder, also))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #70 (line in Coconut source)
        _field_defaults = {"also": __new__.__defaults__[0]}  #70 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> Value[_coconut_typevar_B_0]:  #81 (line in Coconut source)
        tp, needs, decoder, also = self  #82 (line in Coconut source)
        return Value(tp, needs, lambda resolve: decoder(resolve).__fmap__(func), also)  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'decoder', 'also'))  #83 (line in Coconut source)

def _primitive(name: str, value: _Binary.Value[T.Any]) -> Value[T.Any]:  #86 (line in Coconut source)
    return Value(Typed.known(name), (), const(value))  #87 (line in Coconut source)


#: nonNullable :: decoder a -> NullableOrNot decoder a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_primitive)  #86 (line in Coconut source)


nonNullable = NonNullable  #91 (line in Coconut source)

#: nullable :: decoder a -> NullableOrNot decoder (Maybe a)
nullable = Nullable  #94 (line in Coconut source)


# What goes wrong, which only leaves this module and Session as a value:


class StatementProblem(Exception):  #100 (line in Coconut source)
    """A statement's result isn't what its decoder expects."""  #101 (line in Coconut source)

    def __init__(self, err: StatementError) -> None:  #103 (line in Coconut source)
        super().__init__(err)  #104 (line in Coconut source)
        self.err = err  # NOQA (an exception's fields)  #105 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #105 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #105 (line in Coconut source)

class RowProblem(Exception):  #108 (line in Coconut source)
    """A row isn't what its decoder expects."""  #109 (line in Coconut source)

    def __init__(self, err: RowError) -> None:  #111 (line in Coconut source)
        super().__init__(err)  #112 (line in Coconut source)
        self.err = err  # NOQA (an exception's fields)  #113 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's fields)  #113 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's fields)  #113 (line in Coconut source)

def _wrong(err: StatementError) -> T.NoReturn:  #116 (line in Coconut source)
    raise StatementProblem(err)  #117 (line in Coconut source)


# Rows:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrong)  #116 (line in Coconut source)


class _Cell(_coconut.NamedTuple("_Cell", [("tp", 'Typed'), ("needs", '_Names'), ("decoder", '_coconut.typing.Callable[[Resolver], _Binary.Value[T.Any]]'), ("also", '_coconut.typing.Sequence[int]')])):  #123 (line in Coconut source)
    """One column."""  #129 (line in Coconut source)


    #: what reads a row's columns from one on: a function of the values, as they
    #: were sent, and where to start
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'decoder', 'also')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        tp: Typed  #123 (line in Coconut source)
        needs: _Names  #123 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Value[T.Any]]  #123 (line in Coconut source)
        also: _coconut.typing.Sequence[int]  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, decoder, also,) = _coconut.data_field_getters(4)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'decoder', 'also'))  #123 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #134 (line in Coconut source)
if TYPE_CHECKING:  #134 (line in Coconut source)
    _Reader = _coconut.TypeAliasType("_Reader", '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Optional[bytes]], int], _coconut_typevar_A_1]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    _Reader = _coconut_type_alias('_Reader', '_coconut.typing.Callable[[_coconut.typing.Sequence[_coconut.typing.Optional[bytes]], int], _coconut_typevar_A_1]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #134 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #137 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #148 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #159 (line in Coconut source)
if TYPE_CHECKING:  #137 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.typing.Tuple['T.Tuple[_Cell, ...]', '_coconut.typing.Callable[[Resolver, _coconut.typing.Sequence[int]], _Reader[_coconut_typevar_A_2]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_2]):  #137 (line in Coconut source)
        __match_args__ = ('cells', 'reader')  #137 (line in Coconut source)
        def __new__(cls, cells: 'T.Tuple[_Cell, ...]', reader: '_coconut.typing.Callable[[Resolver, _coconut.typing.Sequence[int]], _Reader[_coconut_typevar_A_2]]'):  #137 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def cells(self) -> 'T.Tuple[_Cell, ...]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
        @_coconut.property  #137 (line in Coconut source)
        def reader(self) -> '_coconut.typing.Callable[[Resolver, _coconut.typing.Sequence[int]], _Reader[_coconut_typevar_A_2]]':  #137 (line in Coconut source)
            raise _coconut.NotImplementedError()  #137 (line in Coconut source)
else:  #137 (line in Coconut source)
    class _coconut_data_fields_Row(_coconut.NamedTuple("Row", [("cells", 'T.Tuple[_Cell, ...]'), ("reader", '_coconut.typing.Callable[[Resolver, _coconut.typing.Sequence[int]], _Reader[_coconut_typevar_A_2]]')]), _coconut.typing.Generic[_coconut_typevar_A_2]):  #137 (line in Coconut source)
        __slots__ = ()  #137 (line in Coconut source)
class Row(_coconut_data_fields_Row[_coconut_typevar_A_2], _coconut.typing.Generic[_coconut_typevar_A_2]):  #137 (line in Coconut source)
    """
    data Row a
    -- how a row is read, an Applicative
    """  #141 (line in Coconut source)

    __slots__ = ()  #137 (line in Coconut source)
    _coconut_is_data = True  #137 (line in Coconut source)
    __match_args__ = ('cells', 'reader')  #137 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #137 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #137 (line in Coconut source)
    def __eq__(self, other):  #137 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #137 (line in Coconut source)
    def __hash__(self):  #137 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #137 (line in Coconut source)
    if not TYPE_CHECKING:  #137 (line in Coconut source)
        cells: T.Tuple[_Cell, ...]  #137 (line in Coconut source)
        reader: _coconut.typing.Callable[[Resolver, _coconut.typing.Sequence[int]], _Reader[_coconut_typevar_A_2]]  #137 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #137 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #137 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #137 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #137 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #137 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #137 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cells, reader,) = _coconut.data_field_getters(2)  #137 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #137 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_1]) -> Row[_coconut_typevar_B_1]:  #143 (line in Coconut source)
        cells, reader = self  #144 (line in Coconut source)
        return Row(cells, lambda resolve, oids: _coconut_base_compose(reader(resolve, oids), (func, 0, False)))  #145 (line in Coconut source)


    @staticmethod  #147 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_2) -> Row[_coconut_typevar_B_2]:  #148 (line in Coconut source)
        return Row((), lambda _resolve, _oids: lambda _values, _at: x)  #148 (line in Coconut source)


    def __ap__(self, other: Row[T.Any]) -> Row[T.Any]:  #150 (line in Coconut source)
        cells, reader = self  #151 (line in Coconut source)
        return Row(  #152 (line in Coconut source)
            (*cells, *other.cells),  #153 (line in Coconut source)
            lambda resolve, oids: _coconut_partial(_applied,  #154 (line in Coconut source)
                reader(resolve, oids), other.reader(resolve, oids), len(cells)))  #155 (line in Coconut source)


    def __mapMaybe__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Maybe[_coconut_typevar_B_3]]) -> Row[_coconut_typevar_B_3]:  #159 (line in Coconut source)
        cells, reader = self  #160 (line in Coconut source)
        return Row(cells, lambda resolve, oids: _coconut_base_compose(reader(resolve, oids), (func, 0, False), (_filtered, 0, False)))  #161 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cells', 'reader'))  #161 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def _applied(  #164 (line in Coconut source)
    func: _Reader[T.Any],  #165 (line in Coconut source)
    arg: _Reader[T.Any],  #166 (line in Coconut source)
    size: int,  #167 (line in Coconut source)
    values: _coconut.typing.Sequence[_coconut.typing.Optional[bytes]],  #168 (line in Coconut source)
    at: int  #169 (line in Coconut source)
    ) -> T.Any:  #170 (line in Coconut source)
    return _coconut_tail_call_of(func(values, at))(arg(values, at + size))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_applied)  #164 (line in Coconut source)


if TYPE_CHECKING:  #174 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #174 (line in Coconut source)
    def _filtered(found: Maybe[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #174 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #174 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #174 (line in Coconut source)
                pass  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(found)  #174 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #176 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #176 (line in Coconut source)
            return x  #176 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #177 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_0):  #177 (line in Coconut source)
            raise RowProblem(RefinementRowError("Filtration failed"))  #178 (line in Coconut source)


        raise _coconut.NotImplementedError  #174 (line in Coconut source)
else:  #174 (line in Coconut source)
    @_coconut_match_params('1 found')  #174 (line in Coconut source)
    def _filtered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #174 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #174 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #174 (line in Coconut source)
        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #176 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_1[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #176 (line in Coconut source)
                        _coconut_match_check_0 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  #176 (line in Coconut source)

                return x  #176 (line in Coconut source)

        if not _coconut_match_check_0:  #177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #177 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #177 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_0 = True  #177 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #177 (line in Coconut source)
                        _coconut_match_check_0 = None  #177 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #177 (line in Coconut source)
            if _coconut_match_check_0:  #177 (line in Coconut source)

                raise RowProblem(RefinementRowError("Filtration failed"))  #178 (line in Coconut source)



        if not _coconut_match_check_0:  #174 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _filtered[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #174 (line in Coconut source)




def _cell_problem(oids: _coconut.typing.Sequence[int], at: int, err: CellError) -> RowProblem:  #181 (line in Coconut source)
    return RowProblem(CellRowError(at, oids[at], err))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cell_problem)  #181 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #185 (line in Coconut source)
    @_coconut.typing.overload  #185 (line in Coconut source)
    def column(value: NonNullable[Value[_coconut_typevar_A_4]]) -> Row[_coconut_typevar_A_4]:  #185 (line in Coconut source)
        """
    column :: NullableOrNot Value a -> Row a
    """  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #185 (line in Coconut source)
                _coconut.match_unhandled(value)  #185 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Value):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #185 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #185 (line in Coconut source)
                _coconut.match_unhandled(value)  #185 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, Value):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_1)  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(value)  #185 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #191 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Value)  #191 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_0  #191 (line in Coconut source)
            return Row(  #191 (line in Coconut source)
                (_Cell(*_coconut_case_value_0),), _coconut_partial(_required, _coconut_case_value_0))  #192 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #194 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), Nullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Nullable, _coconut.typing.cast(Nullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #194 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)), Nullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Nullable, _coconut.typing.cast(Nullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #194 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #194 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Value)  #194 (line in Coconut source)
            _coconut_case_value_1 = _coconut_case_item_1  #194 (line in Coconut source)
            return Row((_Cell(*_coconut_case_value_1),), _coconut_partial(_optional, _coconut_case_value_1))  #194 (line in Coconut source)


        raise _coconut.NotImplementedError  #185 (line in Coconut source)
    @_coconut.typing.overload  #185 (line in Coconut source)
    def column(value: Nullable[Value[_coconut_typevar_A_4]]) -> Row[Maybe[_coconut_typevar_A_4]]:  #185 (line in Coconut source)
        """
    column :: NullableOrNot Value a -> Row a
    """  #185 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_0() -> None:  #185 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #185 (line in Coconut source)
                pass  #185 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #185 (line in Coconut source)
                _coconut.match_unhandled(value)  #185 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, Value):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_2)  #185 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #185 (line in Coconut source)
                _coconut.match_unhandled(value)  #185 (line in Coconut source)
                _coconut_exhaustiveness_field_3 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #185 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_3, Value):  #185 (line in Coconut source)
                    pass  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_3)  #185 (line in Coconut source)
            else:  #185 (line in Coconut source)
                _coconut.match_must_be_total(value)  #185 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #191 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_4]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), _coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_4]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #191 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #191 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Value)  #191 (line in Coconut source)
            _coconut_case_value_0 = _coconut_case_item_2  #191 (line in Coconut source)
            return Row(  #191 (line in Coconut source)
                (_Cell(*_coconut_case_value_0),), _coconut_partial(_required, _coconut_case_value_0))  #192 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #194 (line in Coconut source)
            raise _coconut.NotImplementedError  #194 (line in Coconut source)
        raise _coconut.NotImplementedError  #185 (line in Coconut source)
    def column(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    column :: NullableOrNot Value a -> Row a
    """  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
else:  #185 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #185 (line in Coconut source)
    def column(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
        """
    column :: NullableOrNot Value a -> Row a
    """  #185 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #185 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        if not _coconut_match_check_1:  #191 (line in Coconut source)
            if _coconut_match_args_len == 1:  #191 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #191 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #191 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #191 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #191 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_5[0]  #191 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_5[0]  #191 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_6, Value):  #191 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is Value and _coconut.len(_coconut_match_temp_6) == 4 else _coconut_match_data_fields(_coconut_match_temp_6, Value, 'Value', 4)  #191 (line in Coconut source)
                            if _coconut_match_temp_7 is not None:  #191 (line in Coconut source)
                                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                                    _coconut_match_check_1 = True  #191 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #191 (line in Coconut source)
                        _coconut_match_check_1 = None  #191 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, NonNullable, 'NonNullable', 1, ())  #191 (line in Coconut source)
            if _coconut_match_check_1:  #191 (line in Coconut source)
                value = _coconut_match_set_name_value  #191 (line in Coconut source)

                return Row(  #191 (line in Coconut source)
                    (_Cell(*value),), _coconut_partial(_required, value))  #192 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #194 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_value = _coconut_match_temp_9[0]  #194 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #194 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, Value):  #194 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Value and _coconut.len(_coconut_match_temp_10) == 4 else _coconut_match_data_fields(_coconut_match_temp_10, Value, 'Value', 4)  #194 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #194 (line in Coconut source)
                                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                                    _coconut_match_check_1 = True  #194 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #194 (line in Coconut source)
                        _coconut_match_check_1 = None  #194 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, Nullable, 'Nullable', 1, ())  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                value = _coconut_match_set_name_value  #194 (line in Coconut source)

                return Row((_Cell(*value),), _coconut_partial(_optional, value))  #194 (line in Coconut source)



        if not _coconut_match_check_1:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def column[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #185 (line in Coconut source)




_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #197 (line in Coconut source)

def _read(run: _coconut.typing.Callable[[bytes], _coconut_typevar_A_5], oids: _coconut.typing.Sequence[int], at: int, bs: bytes) -> _coconut_typevar_A_5:  #197 (line in Coconut source)
    try:  #198 (line in Coconut source)
        return run(bs)  #199 (line in Coconut source)
    except _Binary.DecodingError as err:  #200 (line in Coconut source)
        raise _cell_problem(oids, at, DeserializationCellError(str(err))) from err  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #197 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #204 (line in Coconut source)

def _required(value: Value[_coconut_typevar_A_6], resolve: Resolver, oids: _coconut.typing.Sequence[int]) -> _Reader[_coconut_typevar_A_6]:  #204 (line in Coconut source)
    run = value.decoder(resolve).run  #205 (line in Coconut source)

    @_coconut_tco  #207 (line in Coconut source)
    def read(values: _coconut.typing.Sequence[_coconut.typing.Optional[bytes]], at: int) -> _coconut_typevar_A_6:  #207 (line in Coconut source)
        bs = values[at]  #208 (line in Coconut source)
        if bs is None:  #209 (line in Coconut source)
            raise _cell_problem(oids, at, UnexpectedNullCellError())  #210 (line in Coconut source)
        return _coconut_tail_call_of(_read)(run, oids, at, bs)  #211 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "int": lambda: int, "_coconut_typevar_A_6": lambda: _coconut_typevar_A_6})  #207 (line in Coconut source)


    return read  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_required)  #204 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #216 (line in Coconut source)

def _optional(value: Value[_coconut_typevar_A_7], resolve: Resolver, oids: _coconut.typing.Sequence[int]) -> _Reader[Maybe[_coconut_typevar_A_7]]:  #216 (line in Coconut source)
    run = value.decoder(resolve).run  #217 (line in Coconut source)

    @_coconut_tco  #219 (line in Coconut source)
    def read(values: _coconut.typing.Sequence[_coconut.typing.Optional[bytes]], at: int) -> Maybe[_coconut_typevar_A_7]:  #219 (line in Coconut source)
        bs = values[at]  #220 (line in Coconut source)
        if bs is None:  #221 (line in Coconut source)
            return nothing  #221 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_read(run, oids, at, bs))  #221 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "int": lambda: int, "Maybe": lambda: Maybe, "_coconut_typevar_A_7": lambda: _coconut_typevar_A_7})  #219 (line in Coconut source)


    return read  #223 (line in Coconut source)


# Results:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #216 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #229 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #240 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #251 (line in Coconut source)
if TYPE_CHECKING:  #229 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.typing.Tuple['_Names', '_coconut.typing.Callable[[Resolver, _Answer], _coconut_typevar_A_8]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_8]):  #229 (line in Coconut source)
        __match_args__ = ('needs', 'run')  #229 (line in Coconut source)
        def __new__(cls, needs: '_Names', run: '_coconut.typing.Callable[[Resolver, _Answer], _coconut_typevar_A_8]'):  #229 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #229 (line in Coconut source)
        @_coconut.property  #229 (line in Coconut source)
        def needs(self) -> '_Names':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
        @_coconut.property  #229 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[Resolver, _Answer], _coconut_typevar_A_8]':  #229 (line in Coconut source)
            raise _coconut.NotImplementedError()  #229 (line in Coconut source)
else:  #229 (line in Coconut source)
    class _coconut_data_fields_Result(_coconut.NamedTuple("Result", [("needs", '_Names'), ("run", '_coconut.typing.Callable[[Resolver, _Answer], _coconut_typevar_A_8]')]), _coconut.typing.Generic[_coconut_typevar_A_8]):  #229 (line in Coconut source)
        __slots__ = ()  #229 (line in Coconut source)
class Result(_coconut_data_fields_Result[_coconut_typevar_A_8], _coconut.typing.Generic[_coconut_typevar_A_8]):  #229 (line in Coconut source)
    """
    data Result a
    -- how all of a statement's result is read
    """  #233 (line in Coconut source)

    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('needs', 'run')  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        needs: _Names  #229 (line in Coconut source)
        run: _coconut.typing.Callable[[Resolver, _Answer], _coconut_typevar_A_8]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (needs, run,) = _coconut.data_field_getters(2)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)

    def __fmap__(  #235 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_4]) -> Result[_coconut_typevar_B_4]:  #236 (line in Coconut source)
        return Result(  #235 (line in Coconut source)
            self.needs, _coconut_base_compose(self.run, (func, 0, False)))  #236 (line in Coconut source)


    @staticmethod  #239 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_5) -> Result[_coconut_typevar_B_5]:  #240 (line in Coconut source)
        return Result((), lambda _resolve, _answer: x)  #240 (line in Coconut source)


    def __ap__(self, other: Result[T.Any]) -> Result[T.Any]:  #242 (line in Coconut source)
        needs, run = self  #243 (line in Coconut source)
        return Result(  #244 (line in Coconut source)
            (*needs, *other.needs),  #245 (line in Coconut source)
            lambda resolve, answer: (  #246 (line in Coconut source)
                T.cast(T.Any, run(resolve, answer))(other.run(resolve, answer))))  #247 (line in Coconut source)


    @_coconut_tco  #251 (line in Coconut source)
    def __mapMaybe__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_8], Maybe[_coconut_typevar_B_6]]) -> Result[_coconut_typevar_B_6]:  #251 (line in Coconut source)
        return _coconut_tail_call_of(refineResult)(lambda x: _or_filtered(func(x)), self)  #252 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('needs', 'run'))  #252 (line in Coconut source)

if TYPE_CHECKING:  #255 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    def _or_filtered(found: Maybe[_coconut_typevar_A_9]) -> Either[str, _coconut_typevar_A_9]:  #255 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #255 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #255 (line in Coconut source)
                pass  #255 (line in Coconut source)
            else:  #255 (line in Coconut source)
                _coconut.match_must_be_total(found)  #255 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #257 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #257 (line in Coconut source)
            return Right(x)  #257 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #258 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #258 (line in Coconut source)
            return Left("Filtration failed")  #258 (line in Coconut source)


        raise _coconut.NotImplementedError  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    @_coconut_tco  #255 (line in Coconut source)
    @_coconut_match_params('1 found')  #255 (line in Coconut source)
    def _or_filtered(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #255 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #255 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #255 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #255 (line in Coconut source)
        if not _coconut_match_check_2:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #257 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_13[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_2 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #257 (line in Coconut source)
                        _coconut_match_check_2 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_12, Just, 'Just', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_2:  #257 (line in Coconut source)
                x = _coconut_match_set_name_x  #257 (line in Coconut source)

                return _coconut_tail_call_of(Right)(x)  #257 (line in Coconut source)

        if not _coconut_match_check_2:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #258 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_2 = True  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #258 (line in Coconut source)
                        _coconut_match_check_2 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, Nothing, 'Nothing', 0, ())  #258 (line in Coconut source)
            if _coconut_match_check_2:  #258 (line in Coconut source)

                return _coconut_tail_call_of(Left)("Filtration failed")  #258 (line in Coconut source)



        if not _coconut_match_check_2:  #255 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_filtered[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #255 (line in Coconut source)




@_coconut_tco  #261 (line in Coconut source)
def serverError(diagnostics: Diagnostics) -> ServerError:  #261 (line in Coconut source)
    """What the server said about an error."""  #262 (line in Coconut source)
    _coconut_where_part_0 = lambda code: diagnostics.get(code, b"").decode("utf-8", "replace")  #270 (line in Coconut source)
    _coconut_where_optional_0 = lambda code: Just(_coconut_where_part_0(code)) if code in diagnostics else nothing  #271 (line in Coconut source)


    return _coconut_tail_call_of(ServerError)(  #263 (line in Coconut source)
        _coconut_where_part_0(b"C"),  #264 (line in Coconut source)
        _coconut_where_part_0(b"M"),  #265 (line in Coconut source)
        _coconut_where_optional_0(b"D"),  #266 (line in Coconut source)
        _coconut_where_optional_0(b"H"),  #267 (line in Coconut source)
        fmap(int, _coconut_where_optional_0(b"P")))  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(serverError)  #261 (line in Coconut source)


def _check_status(answer: _Answer, *expected: T.Any) -> None:  #274 (line in Coconut source)
    """Fails unless the status is one of those expected, or there was nothing to do."""  #275 (line in Coconut source)
    if answer.failed:  #276 (line in Coconut source)
        _wrong(ServerStatementError(serverError(answer.diagnostics)))  #277 (line in Coconut source)
    if answer.status not in (*expected, EmptyQuery()):  #278 (line in Coconut source)
        _wrong(UnexpectedResultStatementError(  #279 (line in Coconut source)
            f"Unexpected result status: {answer.status!r}. "  #280 (line in Coconut source)
            + f"Expecting one of the following: {[*expected,]!r}"))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_status)  #274 (line in Coconut source)


def _nothing(_resolve: Resolver, answer: _Answer) -> Unit:  #285 (line in Coconut source)
    _check_status(answer, CommandOk(), TuplesOk())  #286 (line in Coconut source)
    return ()  #287 (line in Coconut source)


#: noResult :: Result ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing)  #285 (line in Coconut source)


noResult: Result[Unit] = Result((), _nothing)  #291 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #291 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _affected(_resolve: Resolver, answer: _Answer) -> int:  #294 (line in Coconut source)
    _check_status(answer, CommandOk())  #295 (line in Coconut source)
    *_, size = answer.commandTag.split(b" ")  #296 (line in Coconut source)
    if size.isdigit():  #297 (line in Coconut source)
        return int(size)  #297 (line in Coconut source)
    return _coconut_tail_call_of(_wrong)(  #297 (line in Coconut source)
        UnexpectedResultStatementError("Empty bytes"))  #298 (line in Coconut source)


#: rowsAffected :: Result Int64
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_affected)  #294 (line in Coconut source)


rowsAffected: Result[int] = Result((), _affected)  #303 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #303 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #306 (line in Coconut source)

def _rows(row: Row[_coconut_typevar_A_10], resolve: Resolver, answer: _Answer) -> _coconut.typing.Iterable[_coconut_typevar_A_10]:  #306 (line in Coconut source)
    """The rows, after checking their types."""  #307 (line in Coconut source)
    _check_status(answer, TuplesOk())  #308 (line in Coconut source)
    oids = [column.typeOid for column in answer.columns]  #309 (line in Coconut source)
    if len(oids) != len(row.cells):  #310 (line in Coconut source)
        _wrong(UnexpectedColumnCountStatementError(len(row.cells), len(oids)))  #311 (line in Coconut source)
    consume(starmap(  #312 (line in Coconut source)
        _coconut_partial(_check_type, resolve), zip(count(), row.cells, oids)))  #313 (line in Coconut source)
    read = row.reader(resolve, oids)  #315 (line in Coconut source)
    return starmap(_coconut_partial(_read_row, read), enumerate(answer.rows))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rows)  #306 (line in Coconut source)


def _check_type(resolve: Resolver, at: int, cell: _Cell, actual: int) -> None:  #319 (line in Coconut source)
    expected = cell.tp.oid(resolve)  #320 (line in Coconut source)
    if actual != expected and actual not in cell.also:  #321 (line in Coconut source)
        _wrong(UnexpectedColumnTypeStatementError(at, expected, actual))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_type)  #319 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #325 (line in Coconut source)

def _read_row(read: _Reader[_coconut_typevar_A_11], index: int, values: _coconut.typing.Sequence[_coconut.typing.Optional[bytes]]) -> _coconut_typevar_A_11:  #325 (line in Coconut source)
    try:  #326 (line in Coconut source)
        return read(values, 0)  #327 (line in Coconut source)
    except RowProblem as problem:  #328 (line in Coconut source)
        raise StatementProblem(RowStatementError(index, problem.err)) from problem  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_row)  #325 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #332 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #332 (line in Coconut source)

def _result(row: Row[_coconut_typevar_A_12], func: _coconut.typing.Callable[[int, _coconut.typing.Iterable[_coconut_typevar_A_12]], _coconut_typevar_B_7]) -> Result[_coconut_typevar_B_7]:  #332 (line in Coconut source)
    """A result from how many rows there are, and the rows."""  #333 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    # (the types are checked before there's a complaint about how many rows there are)
    def _coconut_lambda_0(resolve, answer):  #338 (line in Coconut source)
        rows = _rows(row, resolve, answer)  #338 (line in Coconut source)
        return _coconut_tail_call_of(func)(len(answer.rows), rows)  #338 (line in Coconut source)

    return Result(  #334 (line in Coconut source)
        (tuple)((name for cell in row.cells for name in cell.needs)), (_coconut_lambda_0))  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_result)  #332 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #342 (line in Coconut source)

@_coconut_tco  #346 (line in Coconut source)
def singleRow(row: Row[_coconut_typevar_A_13]) -> Result[_coconut_typevar_A_13]:  #342 (line in Coconut source)
    """
    singleRow :: Row a -> Result a
    -- exactly one row
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda size, rows: _only(size, 1, rows)[0])  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleRow)  #342 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #350 (line in Coconut source)

@_coconut_tco  #354 (line in Coconut source)
def rowMaybe(row: Row[_coconut_typevar_A_14]) -> Result[Maybe[_coconut_typevar_A_14]]:  #350 (line in Coconut source)
    """
    rowMaybe :: Row a -> Result (Maybe a)
    -- one row, or none
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda size, rows: [*map(Just, _only(size, 0, rows)), nothing][0])  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowMaybe)  #350 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #358 (line in Coconut source)

@_coconut_tco  #359 (line in Coconut source)
def _only(size: int, least: int, rows: _coconut.typing.Iterable[_coconut_typevar_A_15]) -> T.List[_coconut_typevar_A_15]:  #358 (line in Coconut source)
    if least <= size <= 1:  #359 (line in Coconut source)
        return [*rows,]  #359 (line in Coconut source)
    return _coconut_tail_call_of(_wrong)(UnexpectedRowCountStatementError(1, 1, size))  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_only)  #358 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #364 (line in Coconut source)

@_coconut_tco  #367 (line in Coconut source)
def rowList(row: Row[_coconut_typevar_A_16]) -> Result[_coconut.typing.Sequence[_coconut_typevar_A_16]]:  #364 (line in Coconut source)
    """
    rowList :: Row a -> Result [a]
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda _size, rows: list(rows))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowList)  #364 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #374 (line in Coconut source)
def rowVector(row: Row[_coconut_typevar_A_17]) -> Result[T.Tuple[_coconut_typevar_A_17, ...]]:  #371 (line in Coconut source)
    """
    rowVector :: Row a -> Result (Vector a)
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda _size, rows: tuple(rows))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rowVector)  #371 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #378 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #378 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def foldlRows(func: _coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_B_8], _coconut_typevar_A_18], init: _coconut_typevar_A_18, row: Row[_coconut_typevar_B_8]) -> Result[_coconut_typevar_A_18]:  #378 (line in Coconut source)
    """
    foldlRows :: (a -> b -> a) -> a -> Row b -> Result a
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda _size, rows: reduce(func, rows, init))  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlRows)  #378 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #385 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #385 (line in Coconut source)

@_coconut_tco  #388 (line in Coconut source)
def foldrRows(func: _coconut.typing.Callable[[_coconut_typevar_B_9, _coconut_typevar_A_19], _coconut_typevar_A_19], init: _coconut_typevar_A_19, row: Row[_coconut_typevar_B_9]) -> Result[_coconut_typevar_A_19]:  #385 (line in Coconut source)
    """
    foldrRows :: (b -> a -> a) -> a -> Row b -> Result a
    """  #388 (line in Coconut source)
    return _coconut_tail_call_of(_result)(row, lambda _size, rows: reduce(flip(func), reversed([*rows,]), init))  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrRows)  #385 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #392 (line in Coconut source)
_coconut_typevar_B_10 = _coconut.typing.TypeVar("_coconut_typevar_B_10", infer_variance=True)  #392 (line in Coconut source)

def refineResult(func: _coconut.typing.Callable[[_coconut_typevar_A_20], Either[str, _coconut_typevar_B_10]], result: Result[_coconut_typevar_A_20]) -> Result[_coconut_typevar_B_10]:  #392 (line in Coconut source)
    """
    refineResult :: (a -> Either Text b) -> Result a -> Result b
    """  #395 (line in Coconut source)
    return Result(  #396 (line in Coconut source)
        result.needs,  #397 (line in Coconut source)
        lambda resolve, answer: either(  #398 (line in Coconut source)
            lambda problem: _wrong(RowStatementError(0, RefinementRowError(problem))),  #399 (line in Coconut source)
            ident,  #400 (line in Coconut source)
            func(result.run(resolve, answer))))  #401 (line in Coconut source)


# Types:


#: bool :: Value Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(refineResult)  #392 (line in Coconut source)


bool: Value[_builtins.bool] = _primitive("bool", _Binary.bool)  #410 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #410 (line in Coconut source)
#: int2 :: Value Int16
int2: Value[int] = _primitive("int2", _Binary.int_)  #412 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)
#: int4 :: Value Int32
int4: Value[int] = _primitive("int4", _Binary.int_)  #414 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #414 (line in Coconut source)
#: int8 :: Value Int64
int8: Value[int] = _primitive("int8", _Binary.int_)  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #416 (line in Coconut source)
#: float4 :: Value Float
float4: Value[float] = _primitive("float4", _Binary.float4)  #418 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #418 (line in Coconut source)
#: float8 :: Value Double
float8: Value[float] = _primitive("float8", _Binary.float8)  #420 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #420 (line in Coconut source)
#: numeric :: Value Scientific
numeric: Value[Scientific] = _primitive("numeric", _Binary.numeric)  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)
#: char :: Value Char -- PostgreSQL's type "char", of one byte
char: Value[str] = _primitive("char", _Binary.char)  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)
#: text :: Value Text
text: Value[str] = _primitive("text", _Binary.text_strict)  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)
#: varchar :: Value Text
varchar: Value[str] = _primitive("varchar", _Binary.text_strict)  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)
#: bpchar :: Value Text -- what SQL calls char(n)
bpchar: Value[str] = _primitive("bpchar", _Binary.text_strict)  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #430 (line in Coconut source)
#: bytea :: Value ByteString
bytea: Value[bytes] = _primitive("bytea", _Binary.bytea_strict)  #432 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #432 (line in Coconut source)
#: date :: Value Day
date: Value[Day] = _primitive("date", _Binary.date)  #434 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #434 (line in Coconut source)
#: timestamp :: Value LocalTime
timestamp: Value[LocalTime] = _primitive("timestamp", _Binary.timestamp_int)  #436 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #436 (line in Coconut source)
#: timestamptz :: Value UTCTime
timestamptz: Value[UTCTime] = _primitive("timestamptz", _Binary.timestamptz_int)  #438 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #438 (line in Coconut source)
#: time :: Value TimeOfDay
time: Value[TimeOfDay] = _primitive("time", _Binary.time_int)  #440 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #440 (line in Coconut source)
#: timetz :: Value (TimeOfDay, TimeZone)
timetz: Value[(_coconut.typing.Tuple[TimeOfDay, TimeZone])] = _primitive("timetz", _Binary.timetz_int)  #442 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #442 (line in Coconut source)
#: interval :: Value DiffTime
interval: Value[DiffTime] = _primitive("interval", _Binary.interval_int)  #444 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #444 (line in Coconut source)
#: uuid :: Value UUID
uuid: Value[UUID] = _primitive("uuid", _Binary.uuid)  #446 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #446 (line in Coconut source)
#: inet :: Value IPRange
inet: Value[AddrRange[T.Any]] = _primitive("inet", _Binary.inet)  #448 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #448 (line in Coconut source)
#: macaddr :: Value (Word8, Word8, Word8, Word8, Word8, Word8)
macaddr: Value[T.Tuple[int, ...]] = _primitive("macaddr", _Binary.macaddr)  #450 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #450 (line in Coconut source)
#: json :: Value Aeson.Value
json: Value[_JSON] = _primitive("json", _Binary.json_ast)  #452 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #452 (line in Coconut source)
#: jsonb :: Value Aeson.Value
jsonb: Value[_JSON] = _primitive("jsonb", _Binary.jsonb_ast)  #454 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #454 (line in Coconut source)

#: int4range :: Value (Range Int32)
int4range: Value[AnyRange[int]] = _primitive("int4range", _Binary.int4range)  #457 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #457 (line in Coconut source)
#: int8range :: Value (Range Int64)
int8range: Value[AnyRange[int]] = _primitive("int8range", _Binary.int8range)  #459 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #459 (line in Coconut source)
#: numrange :: Value (Range Scientific)
numrange: Value[AnyRange[Scientific]] = _primitive("numrange", _Binary.numrange)  #461 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #461 (line in Coconut source)
#: tsrange :: Value (Range LocalTime)
tsrange: Value[AnyRange[LocalTime]] = _primitive("tsrange", _Binary.tsrange_int)  #463 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #463 (line in Coconut source)
#: tstzrange :: Value (Range UTCTime)
tstzrange: Value[AnyRange[UTCTime]] = _primitive("tstzrange", _Binary.tstzrange_int)  #465 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #465 (line in Coconut source)
#: daterange :: Value (Range Day)
daterange: Value[AnyRange[Day]] = _primitive("daterange", _Binary.daterange)  #467 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #467 (line in Coconut source)
#: int4multirange :: Value (Multirange Int32)
int4multirange: Value[Multirange[int]] = _primitive(  #469 (line in Coconut source)
    "int4multirange", _Binary.int4multirange)  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)
#: int8multirange :: Value (Multirange Int64)
int8multirange: Value[Multirange[int]] = _primitive(  #473 (line in Coconut source)
    "int8multirange", _Binary.int8multirange)  #474 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #473 (line in Coconut source)
#: nummultirange :: Value (Multirange Scientific)
nummultirange: Value[Multirange[Scientific]] = _primitive(  #477 (line in Coconut source)
    "nummultirange", _Binary.nummultirange)  #478 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #477 (line in Coconut source)
#: tsmultirange :: Value (Multirange LocalTime)
tsmultirange: Value[Multirange[LocalTime]] = _primitive(  #481 (line in Coconut source)
    "tsmultirange", _Binary.tsmultirange_int)  #482 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #481 (line in Coconut source)
#: tstzmultirange :: Value (Multirange UTCTime)
tstzmultirange: Value[Multirange[UTCTime]] = _primitive(  #485 (line in Coconut source)
    "tstzmultirange", _Binary.tstzmultirange_int)  #486 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #485 (line in Coconut source)
#: datemultirange :: Value (Multirange Day)
datemultirange: Value[Multirange[Day]] = _primitive(  #489 (line in Coconut source)
    "datemultirange", _Binary.datemultirange)  #490 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #489 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #494 (line in Coconut source)

@_coconut_tco  #498 (line in Coconut source)
def jsonBytes(func: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_21]]) -> Value[_coconut_typevar_A_21]:  #494 (line in Coconut source)
    """
    jsonBytes :: (ByteString -> Either Text a) -> Value a
    -- a JSON value, as its text, for a parser of your own
    """  #498 (line in Coconut source)
    return _coconut_tail_call_of(_primitive)("json", _Binary.json_bytes(func))  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonBytes)  #494 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #502 (line in Coconut source)

@_coconut_tco  #505 (line in Coconut source)
def jsonbBytes(func: _coconut.typing.Callable[[bytes], Either[str, _coconut_typevar_A_22]]) -> Value[_coconut_typevar_A_22]:  #502 (line in Coconut source)
    """
    jsonbBytes :: (ByteString -> Either Text a) -> Value a
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(_primitive)("jsonb", _Binary.jsonb_bytes(func))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonbBytes)  #502 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #509 (line in Coconut source)

def _named(schema: Maybe[str], name: str, value: _Binary.Value[_coconut_typevar_A_23]) -> Value[_coconut_typevar_A_23]:  #509 (line in Coconut source)
    _coconut_where_tp_0 = Typed(schema, name, None)  #511 (line in Coconut source)


    #: citext :: Value Text -- text without regard to case, of that extension
    return Value(_coconut_where_tp_0, _coconut_where_tp_0.needs, const(value))  #510 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_named)  #509 (line in Coconut source)


citext: Value[str] = _named(nothing, "citext", _Binary.text_strict)  #515 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #515 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #518 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def enum(schema: Maybe[str], name: str, mapping: _coconut.typing.Callable[[str], Maybe[_coconut_typevar_A_24]]) -> Value[_coconut_typevar_A_24]:  #518 (line in Coconut source)
    """
    enum :: Maybe Text -> Text -> (Text -> Maybe a) -> Value a
    -- a type made with "create type ... as enum", by its schema (Nothing for
    --  the usual ones) and name, from its labels
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of(_named)(schema, name, _Binary.enum(mapping))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #518 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #527 (line in Coconut source)

@_coconut_tco  #531 (line in Coconut source)
def hstore(make: _coconut.typing.Callable[[_coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])]], _coconut_typevar_A_25]) -> Value[_coconut_typevar_A_25]:  #527 (line in Coconut source)
    """
    hstore :: (forall m. Monad m => Int -> m (Text, Maybe Text) -> m a) -> Value a
    -- make is what to make of the pairs: hstore(frozendict)
    """  #531 (line in Coconut source)
    return _coconut_tail_call_of(_named)(  #532 (line in Coconut source)
        nothing, "hstore", _Binary.hstore(make, _Binary.text_strict, _Binary.text_strict))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hstore)  #527 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #537 (line in Coconut source)

def custom(  #537 (line in Coconut source)
    schema: Maybe[str],  #538 (line in Coconut source)
    name: str,  #539 (line in Coconut source)
    oids: Maybe[TypeInfo],  #540 (line in Coconut source)
    required: _coconut.typing.Sequence[TypeName],  #541 (line in Coconut source)
    decode: _coconut.typing.Callable[[Resolver, bytes], Either[str, _coconut_typevar_A_26]]  #542 (line in Coconut source)
    ) -> Value[_coconut_typevar_A_26]:  #543 (line in Coconut source)
    """
    custom :: Maybe Text -> Text -> Maybe (Word32, Word32) -> [(Maybe Text, Text)]
        -> (((Maybe Text, Text) -> (Word32, Word32)) -> ByteString -> Either Text a) -> Value a
    -- a type by its name, its numbers if they're known (its own, and that of
    --  arrays of it), and the names of other types whose numbers decode asks for
    """  #549 (line in Coconut source)
    _coconut_where_tp_1 = Typed(schema, name, maybe(None, ident, oids))  #551 (line in Coconut source)


    return Value(_coconut_where_tp_1, (*required, *_coconut_where_tp_1.needs), lambda resolve: _Binary.fn(_coconut_partial(decode, resolve)))  #550 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(custom)  #537 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #554 (line in Coconut source)
_coconut_typevar_B_11 = _coconut.typing.TypeVar("_coconut_typevar_B_11", infer_variance=True)  #554 (line in Coconut source)

def refine(func: _coconut.typing.Callable[[_coconut_typevar_A_27], Either[str, _coconut_typevar_B_11]], value: Value[_coconut_typevar_A_27]) -> Value[_coconut_typevar_B_11]:  #554 (line in Coconut source)
    """
    refine :: (a -> Either Text b) -> Value a -> Value b
    """  #557 (line in Coconut source)
    tp, needs, decoder, also = value  #558 (line in Coconut source)
    return Value(tp, needs, lambda resolve: _Binary.refine(func, decoder(resolve)), also)  #559 (line in Coconut source)


# Arrays:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(refine)  #554 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #565 (line in Coconut source)
_coconut_typevar_B_12 = _coconut.typing.TypeVar("_coconut_typevar_B_12", infer_variance=True)  #576 (line in Coconut source)
if TYPE_CHECKING:  #565 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.typing.Tuple['Typed', '_Names', '_coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]]', 'T.Tuple[int, ...]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_28]):  #565 (line in Coconut source)
        __match_args__ = ('tp', 'needs', 'decoder', 'also')  #565 (line in Coconut source)
        def __new__(cls,  #565 (line in Coconut source)
            tp: 'Typed',  #566 (line in Coconut source)
            needs: '_Names',  #567 (line in Coconut source)
            decoder: '_coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]]',  #568 (line in Coconut source)
            also: 'T.Tuple[int, ...]'):  #569 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #565 (line in Coconut source)
        @_coconut.property  #565 (line in Coconut source)
        def tp(self) -> 'Typed':  #565 (line in Coconut source)
            raise _coconut.NotImplementedError()  #565 (line in Coconut source)
        @_coconut.property  #565 (line in Coconut source)
        def needs(self) -> '_Names':  #565 (line in Coconut source)
            raise _coconut.NotImplementedError()  #565 (line in Coconut source)
        @_coconut.property  #565 (line in Coconut source)
        def decoder(self) -> '_coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]]':  #565 (line in Coconut source)
            raise _coconut.NotImplementedError()  #565 (line in Coconut source)
        @_coconut.property  #565 (line in Coconut source)
        def also(self) -> 'T.Tuple[int, ...]':  #565 (line in Coconut source)
            raise _coconut.NotImplementedError()  #565 (line in Coconut source)
else:  #565 (line in Coconut source)
    class _coconut_data_fields_Array(_coconut.NamedTuple("Array", [("tp", 'Typed'), ("needs", '_Names'), ("decoder", '_coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]]'), ("also", 'T.Tuple[int, ...]')]), _coconut.typing.Generic[_coconut_typevar_A_28]):  #565 (line in Coconut source)
        __slots__ = ()  #565 (line in Coconut source)
class Array(_coconut_data_fields_Array[_coconut_typevar_A_28], _coconut.typing.Generic[_coconut_typevar_A_28]):  #565 (line in Coconut source)
    """
    data Array a
    -- how an array is read, made from an element by adding dimensions
    """  #574 (line in Coconut source)

    __slots__ = ()  #565 (line in Coconut source)
    _coconut_is_data = True  #565 (line in Coconut source)
    __match_args__ = ('tp', 'needs', 'decoder', 'also')  #565 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #565 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #565 (line in Coconut source)
    def __eq__(self, other):  #565 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #565 (line in Coconut source)
    def __hash__(self):  #565 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #565 (line in Coconut source)
    if not TYPE_CHECKING:  #565 (line in Coconut source)
        tp: Typed  #565 (line in Coconut source)
        needs: _Names  #565 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]]  #565 (line in Coconut source)
        also: T.Tuple[int, ...]  #565 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #565 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #565 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #565 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #565 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #565 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #565 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, needs, decoder, also,) = _coconut.data_field_getters(4)  #565 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #565 (line in Coconut source)
    def __new__(cls,  #565 (line in Coconut source)
        tp: Typed,  #566 (line in Coconut source)
        needs: _Names,  #567 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Array[_coconut_typevar_A_28]],  #568 (line in Coconut source)
        also: T.Tuple[int, ...]=()):  #569 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (tp, needs, decoder, also))  #565 (line in Coconut source)
    if not TYPE_CHECKING:  #565 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #565 (line in Coconut source)
        _field_defaults = {"also": __new__.__defaults__[0]}  #565 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_28], _coconut_typevar_B_12]) -> Array[_coconut_typevar_B_12]:  #576 (line in Coconut source)
        tp, needs, decoder, also = self  #577 (line in Coconut source)
        return Array(tp, needs, lambda resolve: decoder(resolve).__fmap__(func), also)  #578 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'needs', 'decoder', 'also'))  #578 (line in Coconut source)

if TYPE_CHECKING:  #581 (line in Coconut source)
    _coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #581 (line in Coconut source)
    @_coconut.typing.overload  #581 (line in Coconut source)
    def element(value: NonNullable[Value[_coconut_typevar_A_29]]) -> Array[_coconut_typevar_A_29]:  #581 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #581 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #581 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #581 (line in Coconut source)
                pass  #581 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #581 (line in Coconut source)
                _coconut.match_unhandled(value)  #581 (line in Coconut source)
                _coconut_exhaustiveness_field_4 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_4, Value):  #581 (line in Coconut source)
                    pass  #581 (line in Coconut source)
                else:  #581 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_4)  #581 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #581 (line in Coconut source)
                _coconut.match_unhandled(value)  #581 (line in Coconut source)
                _coconut_exhaustiveness_field_5 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_5, Value):  #581 (line in Coconut source)
                    pass  #581 (line in Coconut source)
                else:  #581 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_5)  #581 (line in Coconut source)
            else:  #581 (line in Coconut source)
                _coconut.match_must_be_total(value)  #581 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #587 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #590 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #587 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #587 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #587 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #587 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, Value)  #587 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_3.tp  #587 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_3.needs  #587 (line in Coconut source)
            _coconut_case_decoder_0 = _coconut_case_item_3.decoder  #587 (line in Coconut source)
            _coconut_case_also_0 = _coconut_case_item_3.also  #587 (line in Coconut source)
            return Array(  #587 (line in Coconut source)
                _coconut_case_tp_0, _coconut_case_needs_0, _coconut_base_compose(_coconut_case_decoder_0, (_Binary.valueArray, 0, False)), _arrays_of(_coconut_case_also_0))  #588 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #590 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)), Nullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Nullable, _coconut.typing.cast(Nullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #590 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)), Nullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(Nullable, _coconut.typing.cast(Nullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #590 (line in Coconut source)
            _coconut_case_item_4 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #590 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Value)  #590 (line in Coconut source)
            _coconut_case_tp_1 = _coconut_case_item_4.tp  #590 (line in Coconut source)
            _coconut_case_needs_1 = _coconut_case_item_4.needs  #590 (line in Coconut source)
            _coconut_case_decoder_1 = _coconut_case_item_4.decoder  #590 (line in Coconut source)
            _coconut_case_also_1 = _coconut_case_item_4.also  #590 (line in Coconut source)
            return Array(  #590 (line in Coconut source)
                _coconut_case_tp_1, _coconut_case_needs_1, _coconut_base_compose(_coconut_case_decoder_1, (_Binary.nullableValueArray, 0, False)), _arrays_of(_coconut_case_also_1))  #591 (line in Coconut source)


        raise _coconut.NotImplementedError  #581 (line in Coconut source)
    @_coconut.typing.overload  #581 (line in Coconut source)
    def element(value: Nullable[Value[_coconut_typevar_A_29]]) -> Array[Maybe[_coconut_typevar_A_29]]:  #581 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #581 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_1() -> None:  #581 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #581 (line in Coconut source)
                pass  #581 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #581 (line in Coconut source)
                _coconut.match_unhandled(value)  #581 (line in Coconut source)
                _coconut_exhaustiveness_field_6 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_6, Value):  #581 (line in Coconut source)
                    pass  #581 (line in Coconut source)
                else:  #581 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_6)  #581 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #581 (line in Coconut source)
                _coconut.match_unhandled(value)  #581 (line in Coconut source)
                _coconut_exhaustiveness_field_7 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_7, Value):  #581 (line in Coconut source)
                    pass  #581 (line in Coconut source)
                else:  #581 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_7)  #581 (line in Coconut source)
            else:  #581 (line in Coconut source)
                _coconut.match_must_be_total(value)  #581 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #587 (line in Coconut source)
            _coconut.match_must_fit(_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(Nullable[Value[_coconut_typevar_A_29]], None)))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #587 (line in Coconut source)
            _coconut.match_must_be_first((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)), NonNullable) or _coconut.value_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)), _coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #587 (line in Coconut source)
            _coconut.match_must_be_first(_coconut.maybe_fits((_coconut.class_fits(_coconut.exactly(_coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)), NonNullable) or _coconut.instance_fits(_coconut.exactly(_coconut.instance_of(NonNullable, _coconut.typing.cast(NonNullable, None))), _coconut.typing.cast(NonNullable[Value[_coconut_typevar_A_29]], None)))))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #587 (line in Coconut source)
            _coconut_case_item_5 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #587 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, Value)  #587 (line in Coconut source)
            _coconut_case_tp_0 = _coconut_case_item_5.tp  #587 (line in Coconut source)
            _coconut_case_needs_0 = _coconut_case_item_5.needs  #587 (line in Coconut source)
            _coconut_case_decoder_0 = _coconut_case_item_5.decoder  #587 (line in Coconut source)
            _coconut_case_also_0 = _coconut_case_item_5.also  #587 (line in Coconut source)
            return Array(  #587 (line in Coconut source)
                _coconut_case_tp_0, _coconut_case_needs_0, _coconut_base_compose(_coconut_case_decoder_0, (_Binary.valueArray, 0, False)), _arrays_of(_coconut_case_also_0))  #588 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #590 (line in Coconut source)
            raise _coconut.NotImplementedError  #590 (line in Coconut source)
        raise _coconut.NotImplementedError  #581 (line in Coconut source)
    def element(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #581 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #581 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #581 (line in Coconut source)
else:  #581 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #581 (line in Coconut source)
    def element(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #581 (line in Coconut source)
        """
    element :: NullableOrNot Value a -> Array a
    """  #581 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #581 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #581 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #581 (line in Coconut source)
        if not _coconut_match_check_3:  #587 (line in Coconut source)
            if _coconut_match_args_len == 1:  #587 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #587 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #587 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #587 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #587 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_18, Value):  #587 (line in Coconut source)
                            _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is Value and _coconut.len(_coconut_match_temp_18) == 4 else _coconut_match_data_fields(_coconut_match_temp_18, Value, 'Value', 4)  #587 (line in Coconut source)
                            if _coconut_match_temp_19 is not None:  #587 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #587 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_19[1]  #587 (line in Coconut source)
                                _coconut_match_set_name_decoder = _coconut_match_temp_19[2]  #587 (line in Coconut source)
                                _coconut_match_set_name_also = _coconut_match_temp_19[3]  #587 (line in Coconut source)
                                if not _coconut_match_kwargs:  #587 (line in Coconut source)
                                    _coconut_match_check_3 = True  #587 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #587 (line in Coconut source)
                        _coconut_match_check_3 = None  #587 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_16, NonNullable, 'NonNullable', 1, ())  #587 (line in Coconut source)
            if _coconut_match_check_3:  #587 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #587 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #587 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #587 (line in Coconut source)
                also = _coconut_match_set_name_also  #587 (line in Coconut source)

                return Array(  #587 (line in Coconut source)
                    tp, needs, _coconut_base_compose(decoder, (_Binary.valueArray, 0, False)), _arrays_of(also))  #588 (line in Coconut source)

        if not _coconut_match_check_3:  #590 (line in Coconut source)
            if _coconut_match_args_len == 1:  #590 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #590 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #590 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #590 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #590 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #590 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, Value):  #590 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Value and _coconut.len(_coconut_match_temp_22) == 4 else _coconut_match_data_fields(_coconut_match_temp_22, Value, 'Value', 4)  #590 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #590 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_23[0]  #590 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_23[1]  #590 (line in Coconut source)
                                _coconut_match_set_name_decoder = _coconut_match_temp_23[2]  #590 (line in Coconut source)
                                _coconut_match_set_name_also = _coconut_match_temp_23[3]  #590 (line in Coconut source)
                                if not _coconut_match_kwargs:  #590 (line in Coconut source)
                                    _coconut_match_check_3 = True  #590 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #590 (line in Coconut source)
                        _coconut_match_check_3 = None  #590 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_20, Nullable, 'Nullable', 1, ())  #590 (line in Coconut source)
            if _coconut_match_check_3:  #590 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #590 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #590 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #590 (line in Coconut source)
                also = _coconut_match_set_name_also  #590 (line in Coconut source)

                return Array(  #590 (line in Coconut source)
                    tp, needs, _coconut_base_compose(decoder, (_Binary.nullableValueArray, 0, False)), _arrays_of(also))  #591 (line in Coconut source)



        if not _coconut_match_check_3:  #581 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def element[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #581 (line in Coconut source)




def _arrays_of(oids: _coconut.typing.Sequence[int]) -> T.Tuple[int, ...]:  #595 (line in Coconut source)
    """The types of arrays of these."""  #596 (line in Coconut source)
    return tuple((array_oid for oid, array_oid in TYPES.values() if oid in oids))  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arrays_of)  #595 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #600 (line in Coconut source)
_coconut_typevar_B_13 = _coconut.typing.TypeVar("_coconut_typevar_B_13", infer_variance=True)  #600 (line in Coconut source)

def dimension(make: _coconut.typing.Callable[[_coconut.typing.Iterable[_coconut_typevar_A_30]], _coconut_typevar_B_13], inner: Array[_coconut_typevar_A_30]) -> Array[_coconut_typevar_B_13]:  #600 (line in Coconut source)
    """
    dimension :: (forall m. Monad m => Int -> m a -> m b) -> Array a -> Array b
    -- an array of those, which make makes a container of

        array(dimension(tuple, dimension(tuple, element(nonNullable(float8)))))
    """  #606 (line in Coconut source)
    tp, needs, decoder, also = inner  #607 (line in Coconut source)
    return Array(  #608 (line in Coconut source)
        tp._replace(dimensions=tp.dimensions + 1),  #609 (line in Coconut source)
        needs,  #610 (line in Coconut source)
        _coconut_base_compose(decoder, (_coconut_partial(_Binary.dimensionArray, make), 0, False)),  #611 (line in Coconut source)
        also)  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimension)  #600 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #616 (line in Coconut source)

def array(contents: Array[_coconut_typevar_A_31]) -> Value[_coconut_typevar_A_31]:  #616 (line in Coconut source)
    """
    array :: Array a -> Value a
    """  #619 (line in Coconut source)
    tp, needs, decoder, also = contents  #620 (line in Coconut source)
    return Value(tp, needs, _coconut_base_compose(decoder, (_Binary.array, 0, False)), also)  #621 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #616 (line in Coconut source)


@_coconut_tco  #624 (line in Coconut source)
def listArray(value: NullableOrNot[Value[T.Any]]) -> Value[_coconut.typing.Sequence[T.Any]]:  #624 (line in Coconut source)
    """
    listArray :: NullableOrNot Value element -> Value [element]
    -- an array of one dimension
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(array)(dimension(list, element(value)))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(listArray)  #624 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def vectorArray(value: NullableOrNot[Value[T.Any]]) -> Value[_coconut.typing.Sequence[T.Any]]:  #632 (line in Coconut source)
    """
    vectorArray :: NullableOrNot Value element -> Value (Vector element)
    """  #635 (line in Coconut source)
    return _coconut_tail_call_of(array)(dimension(tuple, element(value)))  #636 (line in Coconut source)


# Composite types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vectorArray)  #632 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #642 (line in Coconut source)
_coconut_typevar_B_14 = _coconut.typing.TypeVar("_coconut_typevar_B_14", infer_variance=True)  #648 (line in Coconut source)
_coconut_typevar_B_15 = _coconut.typing.TypeVar("_coconut_typevar_B_15", infer_variance=True)  #653 (line in Coconut source)
if TYPE_CHECKING:  #642 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.typing.Tuple['_Names', '_coconut.typing.Callable[[Resolver], _Binary.Composite[_coconut_typevar_A_32]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_32]):  #642 (line in Coconut source)
        __match_args__ = ('needs', 'decoder')  #642 (line in Coconut source)
        def __new__(cls, needs: '_Names', decoder: '_coconut.typing.Callable[[Resolver], _Binary.Composite[_coconut_typevar_A_32]]'):  #642 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #642 (line in Coconut source)
        @_coconut.property  #642 (line in Coconut source)
        def needs(self) -> '_Names':  #642 (line in Coconut source)
            raise _coconut.NotImplementedError()  #642 (line in Coconut source)
        @_coconut.property  #642 (line in Coconut source)
        def decoder(self) -> '_coconut.typing.Callable[[Resolver], _Binary.Composite[_coconut_typevar_A_32]]':  #642 (line in Coconut source)
            raise _coconut.NotImplementedError()  #642 (line in Coconut source)
else:  #642 (line in Coconut source)
    class _coconut_data_fields_Composite(_coconut.NamedTuple("Composite", [("needs", '_Names'), ("decoder", '_coconut.typing.Callable[[Resolver], _Binary.Composite[_coconut_typevar_A_32]]')]), _coconut.typing.Generic[_coconut_typevar_A_32]):  #642 (line in Coconut source)
        __slots__ = ()  #642 (line in Coconut source)
class Composite(_coconut_data_fields_Composite[_coconut_typevar_A_32], _coconut.typing.Generic[_coconut_typevar_A_32]):  #642 (line in Coconut source)
    """
    data Composite a
    -- how the fields of a composite type are read, an Applicative
    """  #646 (line in Coconut source)

    __slots__ = ()  #642 (line in Coconut source)
    _coconut_is_data = True  #642 (line in Coconut source)
    __match_args__ = ('needs', 'decoder')  #642 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #642 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #642 (line in Coconut source)
    def __eq__(self, other):  #642 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #642 (line in Coconut source)
    def __hash__(self):  #642 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #642 (line in Coconut source)
    if not TYPE_CHECKING:  #642 (line in Coconut source)
        needs: _Names  #642 (line in Coconut source)
        decoder: _coconut.typing.Callable[[Resolver], _Binary.Composite[_coconut_typevar_A_32]]  #642 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #642 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #642 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #642 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #642 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #642 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #642 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (needs, decoder,) = _coconut.data_field_getters(2)  #642 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #642 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_32], _coconut_typevar_B_14]) -> Composite[_coconut_typevar_B_14]:  #648 (line in Coconut source)
        needs, decoder = self  #649 (line in Coconut source)
        return Composite(needs, lambda resolve: decoder(resolve).__fmap__(func))  #650 (line in Coconut source)


    @staticmethod  #652 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_15) -> Composite[_coconut_typevar_B_15]:  #653 (line in Coconut source)
        return Composite(  #653 (line in Coconut source)
            (), const(_Binary.Composite.__pure__(x)))  #654 (line in Coconut source)


    def __ap__(self, other: Composite[T.Any]) -> Composite[T.Any]:  #657 (line in Coconut source)
        needs, decoder = self  #658 (line in Coconut source)
        return Composite(  #659 (line in Coconut source)
            (*needs, *other.needs),  #660 (line in Coconut source)
            lambda resolve: decoder(resolve).__ap__(other.decoder(resolve)))  #661 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('needs', 'decoder'))  #659 (line in Coconut source)

if TYPE_CHECKING:  #665 (line in Coconut source)
    _coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #665 (line in Coconut source)
    @_coconut.typing.overload  #665 (line in Coconut source)
    def field(value: NonNullable[Value[_coconut_typevar_A_33]]) -> Composite[_coconut_typevar_A_33]:  #665 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #665 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #665 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #665 (line in Coconut source)
                pass  #665 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #665 (line in Coconut source)
                _coconut.match_unhandled(value)  #665 (line in Coconut source)
                _coconut_exhaustiveness_field_8 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #665 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_8, Value):  #665 (line in Coconut source)
                    pass  #665 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_8)  #665 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #665 (line in Coconut source)
                _coconut.match_unhandled(value)  #665 (line in Coconut source)
                _coconut_exhaustiveness_field_9 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #665 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_9, Value):  #665 (line in Coconut source)
                    pass  #665 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_9)  #665 (line in Coconut source)
            else:  #665 (line in Coconut source)
                _coconut.match_must_be_total(value)  #665 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #671 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #677 (line in Coconut source)
        if _coconut.isinstance(value, NonNullable) and _coconut.bool():  #671 (line in Coconut source)
            raise _coconut.NotImplementedError  #671 (line in Coconut source)
        if _coconut.isinstance(value, Nullable) and _coconut.bool():  #677 (line in Coconut source)
            raise _coconut.NotImplementedError  #677 (line in Coconut source)
        raise _coconut.NotImplementedError  #665 (line in Coconut source)
    @_coconut.typing.overload  #665 (line in Coconut source)
    def field(value: Nullable[Value[_coconut_typevar_A_33]]) -> Composite[Maybe[_coconut_typevar_A_33]]:  #665 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #665 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_1_2() -> None:  #665 (line in Coconut source)
            if _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable) and _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #665 (line in Coconut source)
                pass  #665 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(NonNullable, 1)[0] or NonNullable):  #665 (line in Coconut source)
                _coconut.match_unhandled(value)  #665 (line in Coconut source)
                _coconut_exhaustiveness_field_10 = _coconut.data_fields_tuple(_coconut.fields_of(NonNullable)(value))[0]  #665 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_10, Value):  #665 (line in Coconut source)
                    pass  #665 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_10)  #665 (line in Coconut source)
            elif _coconut.isinstance(value, _coconut.unhandled_data_type(Nullable, 1)[0] or Nullable):  #665 (line in Coconut source)
                _coconut.match_unhandled(value)  #665 (line in Coconut source)
                _coconut_exhaustiveness_field_11 = _coconut.data_fields_tuple(_coconut.fields_of(Nullable)(value))[0]  #665 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_11, Value):  #665 (line in Coconut source)
                    pass  #665 (line in Coconut source)
                else:  #665 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_11)  #665 (line in Coconut source)
            else:  #665 (line in Coconut source)
                _coconut.match_must_be_total(value)  #665 (line in Coconut source)
        return _coconut.typing.cast(_coconut.typing.Any, ...)  #665 (line in Coconut source)
    def field(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #665 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #665 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #665 (line in Coconut source)
else:  #665 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #665 (line in Coconut source)
    def field(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #665 (line in Coconut source)
        """
    field :: NullableOrNot Value a -> Composite a
    """  #665 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #665 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #665 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #665 (line in Coconut source)
        if not _coconut_match_check_4:  #671 (line in Coconut source)
            if _coconut_match_args_len == 1:  #671 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #671 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, NonNullable if TYPE_CHECKING or _coconut_type(NonNullable) is _coconut_type else _coconut_checkable(NonNullable)):  #671 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, NonNullable, 'NonNullable', 1)  # type: _coconut_matched_fields  #671 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #671 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_temp_25[0]  #671 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_26, Value):  #671 (line in Coconut source)
                            _coconut_match_temp_27 = _coconut_match_temp_26 if _coconut_type(_coconut_match_temp_26) is Value and _coconut.len(_coconut_match_temp_26) == 4 else _coconut_match_data_fields(_coconut_match_temp_26, Value, 'Value', 4)  #671 (line in Coconut source)
                            if _coconut_match_temp_27 is not None:  #671 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_27[0]  #671 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_27[1]  #671 (line in Coconut source)
                                _coconut_match_set_name_decoder = _coconut_match_temp_27[2]  #671 (line in Coconut source)
                                _coconut_match_set_name_also = _coconut_match_temp_27[3]  #671 (line in Coconut source)
                                if not _coconut_match_kwargs:  #671 (line in Coconut source)
                                    _coconut_match_check_4 = True  #671 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #671 (line in Coconut source)
                        _coconut_match_check_4 = None  #671 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_24, NonNullable, 'NonNullable', 1, ())  #671 (line in Coconut source)
            if _coconut_match_check_4:  #671 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #671 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #671 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #671 (line in Coconut source)
                also = _coconut_match_set_name_also  #671 (line in Coconut source)

                return Composite(  #671 (line in Coconut source)
                    needs,  #672 (line in Coconut source)
                    lambda resolve: (  #673 (line in Coconut source)
                        _Binary.typedValueComposite(tp.oid(resolve), decoder(resolve), also)))  #674 (line in Coconut source)

        if not _coconut_match_check_4:  #677 (line in Coconut source)
            if _coconut_match_args_len == 1:  #677 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #677 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_28, Nullable if TYPE_CHECKING or _coconut_type(Nullable) is _coconut_type else _coconut_checkable(Nullable)):  #677 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, Nullable, 'Nullable', 1)  # type: _coconut_matched_fields  #677 (line in Coconut source)
                    if _coconut_match_temp_29 is not None:  #677 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_temp_29[0]  #677 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_30, Value):  #677 (line in Coconut source)
                            _coconut_match_temp_31 = _coconut_match_temp_30 if _coconut_type(_coconut_match_temp_30) is Value and _coconut.len(_coconut_match_temp_30) == 4 else _coconut_match_data_fields(_coconut_match_temp_30, Value, 'Value', 4)  #677 (line in Coconut source)
                            if _coconut_match_temp_31 is not None:  #677 (line in Coconut source)
                                _coconut_match_set_name_tp = _coconut_match_temp_31[0]  #677 (line in Coconut source)
                                _coconut_match_set_name_needs = _coconut_match_temp_31[1]  #677 (line in Coconut source)
                                _coconut_match_set_name_decoder = _coconut_match_temp_31[2]  #677 (line in Coconut source)
                                _coconut_match_set_name_also = _coconut_match_temp_31[3]  #677 (line in Coconut source)
                                if not _coconut_match_kwargs:  #677 (line in Coconut source)
                                    _coconut_match_check_4 = True  #677 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #677 (line in Coconut source)
                        _coconut_match_check_4 = None  #677 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_28, Nullable, 'Nullable', 1, ())  #677 (line in Coconut source)
            if _coconut_match_check_4:  #677 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #677 (line in Coconut source)
                needs = _coconut_match_set_name_needs  #677 (line in Coconut source)
                decoder = _coconut_match_set_name_decoder  #677 (line in Coconut source)
                also = _coconut_match_set_name_also  #677 (line in Coconut source)

                return Composite(  #677 (line in Coconut source)
                    needs,  #678 (line in Coconut source)
                    lambda resolve: (  #679 (line in Coconut source)
                        _Binary.typedNullableValueComposite(tp.oid(resolve), decoder(resolve), also)))  #680 (line in Coconut source)



        if not _coconut_match_check_4:  #665 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def field[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #665 (line in Coconut source)




_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #685 (line in Coconut source)

def composite(schema: Maybe[str], name: str, fields: Composite[_coconut_typevar_A_34]) -> Value[_coconut_typevar_A_34]:  #685 (line in Coconut source)
    """
    composite :: Maybe Text -> Text -> Composite a -> Value a
    -- a type made with "create type ... as (...)", or a table's rows
    """  #689 (line in Coconut source)
    _coconut_where_tp_2 = Typed(schema, name, None)  #691 (line in Coconut source)


    return Value(_coconut_where_tp_2, (*fields.needs, *_coconut_where_tp_2.needs), _coconut_base_compose(fields.decoder, (_Binary.composite, 0, False)))  #690 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(composite)  #685 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #694 (line in Coconut source)

def record(fields: Composite[_coconut_typevar_A_35]) -> Value[_coconut_typevar_A_35]:  #694 (line in Coconut source)
    """
    record :: Composite a -> Value a
    -- a row that has no type of its own, such as row(1, 'a')
    """  #698 (line in Coconut source)
    return Value(Typed.known("record"), fields.needs, _coconut_base_compose(fields.decoder, (_Binary.composite, 0, False)))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(record)  #694 (line in Coconut source)


__all__ = [  #702 (line in Coconut source)
    "array",  #703 (line in Coconut source)
    "Array",  #704 (line in Coconut source)
    "bool",  #705 (line in Coconut source)
    "bpchar",  #706 (line in Coconut source)
    "bytea",  #707 (line in Coconut source)
    "char",  #708 (line in Coconut source)
    "citext",  #709 (line in Coconut source)
    "column",  #710 (line in Coconut source)
    "Composite",  #711 (line in Coconut source)
    "composite",  #712 (line in Coconut source)
    "custom",  #713 (line in Coconut source)
    "date",  #714 (line in Coconut source)
    "datemultirange",  #715 (line in Coconut source)
    "daterange",  #716 (line in Coconut source)
    "dimension",  #717 (line in Coconut source)
    "element",  #718 (line in Coconut source)
    "enum",  #719 (line in Coconut source)
    "field",  #720 (line in Coconut source)
    "float4",  #721 (line in Coconut source)
    "float8",  #722 (line in Coconut source)
    "foldlRows",  #723 (line in Coconut source)
    "foldrRows",  #724 (line in Coconut source)
    "hstore",  #725 (line in Coconut source)
    "inet",  #726 (line in Coconut source)
    "int2",  #727 (line in Coconut source)
    "int4",  #728 (line in Coconut source)
    "int4multirange",  #729 (line in Coconut source)
    "int4range",  #730 (line in Coconut source)
    "int8",  #731 (line in Coconut source)
    "int8multirange",  #732 (line in Coconut source)
    "int8range",  #733 (line in Coconut source)
    "interval",  #734 (line in Coconut source)
    "json",  #735 (line in Coconut source)
    "jsonb",  #736 (line in Coconut source)
    "jsonbBytes",  #737 (line in Coconut source)
    "jsonBytes",  #738 (line in Coconut source)
    "listArray",  #739 (line in Coconut source)
    "macaddr",  #740 (line in Coconut source)
    "nonNullable",  #741 (line in Coconut source)
    "noResult",  #742 (line in Coconut source)
    "nullable",  #743 (line in Coconut source)
    "numeric",  #744 (line in Coconut source)
    "nummultirange",  #745 (line in Coconut source)
    "numrange",  #746 (line in Coconut source)
    "record",  #747 (line in Coconut source)
    "refine",  #748 (line in Coconut source)
    "refineResult",  #749 (line in Coconut source)
    "Result",  #750 (line in Coconut source)
    "Row",  #751 (line in Coconut source)
    "rowList",  #752 (line in Coconut source)
    "rowMaybe",  #753 (line in Coconut source)
    "RowProblem",  #754 (line in Coconut source)
    "rowsAffected",  #755 (line in Coconut source)
    "rowVector",  #756 (line in Coconut source)
    "serverError",  #757 (line in Coconut source)
    "singleRow",  #758 (line in Coconut source)
    "StatementProblem",  #759 (line in Coconut source)
    "text",  #760 (line in Coconut source)
    "time",  #761 (line in Coconut source)
    "timestamp",  #762 (line in Coconut source)
    "timestamptz",  #763 (line in Coconut source)
    "timetz",  #764 (line in Coconut source)
    "tsmultirange",  #765 (line in Coconut source)
    "tsrange",  #766 (line in Coconut source)
    "tstzmultirange",  #767 (line in Coconut source)
    "tstzrange",  #768 (line in Coconut source)
    "uuid",  #769 (line in Coconut source)
    "Value",  #770 (line in Coconut source)
    "varchar",  #771 (line in Coconut source)
    "vectorArray"]  #772 (line in Coconut source)
