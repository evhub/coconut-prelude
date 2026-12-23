#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd770989e

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/Earley/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Earley.Parser: parsing with any context-free grammar, with Earley's
algorithm. All of the ways to parse the input are found.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.Text.Earley.Grammar import Grammar  #9 (line in Coconut source)
from prelude.Text.Earley.Grammar import Prod  #9 (line in Coconut source)
from prelude.Text.Earley.Grammar import runGrammar  #9 (line in Coconut source)
from prelude.Text.Earley.Internal import State  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import Table  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import madeOf  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import position as _position  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import resultsOf  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import startOf  #10 (line in Coconut source)
from prelude.Text.Earley.Internal import tableOf  #10 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #13 (line in Coconut source)
_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #13 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.Tuple['int', 'T.List[_coconut_typevar_E_0]', '_coconut_typevar_I_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #13 (line in Coconut source)
        __match_args__ = ('position', 'expected', 'unconsumed')  #13 (line in Coconut source)
        def __new__(cls, position: 'int', expected: 'T.List[_coconut_typevar_E_0]', unconsumed: '_coconut_typevar_I_0'):  #13 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def position(self) -> 'int':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def expected(self) -> 'T.List[_coconut_typevar_E_0]':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
        @_coconut.property  #13 (line in Coconut source)
        def unconsumed(self) -> '_coconut_typevar_I_0':  #13 (line in Coconut source)
            raise _coconut.NotImplementedError()  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.NamedTuple("Report", [("position", 'int'), ("expected", 'T.List[_coconut_typevar_E_0]'), ("unconsumed", '_coconut_typevar_I_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #13 (line in Coconut source)
        __slots__ = ()  #13 (line in Coconut source)
class Report(_coconut_data_fields_Report[_coconut_typevar_E_0, _coconut_typevar_I_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #13 (line in Coconut source)
    """
    data Report e i = Report { position :: Int, expected :: [e], unconsumed :: i }
    -- how far the input could be parsed, the names of what could have been
    --  there (each of them once, unlike in Haskell), and the rest of the
    --  input. There's a Report when it could be parsed, too
    """  #19 (line in Coconut source)


    __slots__ = ()  #13 (line in Coconut source)
    _coconut_is_data = True  #13 (line in Coconut source)
    __match_args__ = ('position', 'expected', 'unconsumed')  #13 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #13 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #13 (line in Coconut source)
    def __eq__(self, other):  #13 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #13 (line in Coconut source)
    def __hash__(self):  #13 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #13 (line in Coconut source)
    if not TYPE_CHECKING:  #13 (line in Coconut source)
        position: int  #13 (line in Coconut source)
        expected: T.List[_coconut_typevar_E_0]  #13 (line in Coconut source)
        unconsumed: _coconut_typevar_I_0  #13 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #13 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #13 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #13 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #13 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #13 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (position, expected, unconsumed,) = _coconut.data_field_getters(3)  #13 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #13 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('position', 'expected', 'unconsumed'))  #13 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #22 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #22 (line in Coconut source)
    """
    data Result s e i a = Ended (Report e i) | Parsed (ST s [a]) Int i (ST s (Result s e i a))
    -- how it ended, or some results, for the input up to a position: they're
    --  given by functions, along with the rest of the input and the results
    --  after these, since finding them can take long
    """  #28 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('Ended', 'Parsed')  #22 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #22 (line in Coconut source)
if TYPE_CHECKING:  #29 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.typing.Tuple['Report'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __match_args__ = ('ending',)  #29 (line in Coconut source)
        def __new__(cls, ending: 'Report') -> 'Ended[_coconut.typing.Any]':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
        @_coconut.property  #29 (line in Coconut source)
        def ending(self) -> 'Report':  #29 (line in Coconut source)
            raise _coconut.NotImplementedError()  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.typing.NamedTuple("Ended", [("ending", 'Report')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #29 (line in Coconut source)
        __slots__ = ()  #29 (line in Coconut source)
class Ended(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Ended[_coconut_typevar_A_0], _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('ending',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        ending: Report  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ending,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ending',))  #29 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_data_fields_Parsed(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]', 'int', '_coconut.typing.Callable[[], T.Any]', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __match_args__ = ('results', 'position', 'rest', 'next')  #30 (line in Coconut source)
        def __new__(cls, results: '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]', position: 'int', rest: '_coconut.typing.Callable[[], T.Any]', next: '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'):  #30 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def position(self) -> 'int':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def rest(self) -> '_coconut.typing.Callable[[], T.Any]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
        @_coconut.property  #30 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]':  #30 (line in Coconut source)
            raise _coconut.NotImplementedError()  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    class _coconut_data_fields_Parsed(_coconut.typing.NamedTuple("Parsed", [("results", '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]'), ("position", 'int'), ("rest", '_coconut.typing.Callable[[], T.Any]'), ("next", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
        __slots__ = ()  #30 (line in Coconut source)
class Parsed(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Parsed[_coconut_typevar_A_0], _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('results', 'position', 'rest', 'next')  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]  #30 (line in Coconut source)
        position: int  #30 (line in Coconut source)
        rest: _coconut.typing.Callable[[], T.Any]  #30 (line in Coconut source)
        next: _coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results, position, rest, next,) = _coconut.data_field_getters(4)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results', 'position', 'rest', 'next'))  #30 (line in Coconut source)


if TYPE_CHECKING:  #22 (line in Coconut source)
    Result = _coconut.typing.Union[Ended[_coconut_typevar_A_0], Parsed[_coconut_typevar_A_0]]  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Ended, Parsed)  #22 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #22 (line in Coconut source)
    Result = _coconut_union_Result  #22 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #33 (line in Coconut source)
if TYPE_CHECKING:  #33 (line in Coconut source)
    Parser = _coconut.TypeAliasType("Parser", '_coconut.typing.Callable[[T.Any], Result[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    Parser = _coconut_type_alias('Parser', '_coconut.typing.Callable[[T.Any], Result[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #33 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #36 (line in Coconut source)

def once(func: _coconut.typing.Callable[[], _coconut_typevar_A_2]) -> _coconut.typing.Callable[[], _coconut_typevar_A_2]:  #36 (line in Coconut source)
    """A function that calls func only the first time."""  #37 (line in Coconut source)
    found: T.List[_coconut_typevar_A_2] = []  #38 (line in Coconut source)

    def result() -> _coconut_typevar_A_2:  #40 (line in Coconut source)
        if not found:  #41 (line in Coconut source)
            found.append(func())  #42 (line in Coconut source)
        return found[0]  #43 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(result, None, lambda: {"_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #40 (line in Coconut source)


    return result  #45 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #36 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #48 (line in Coconut source)

def parser(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_3]], Prod[_coconut_typevar_A_3]]) -> Parser[_coconut_typevar_A_3]:  #48 (line in Coconut source)
    """
    parser :: ListLike i t => (forall r. Grammar r (Prod r e t a)) -> Parser e i a
    -- the parser of a grammar, or of a Prod. Its input can be a str or any
    --  other sequence of tokens, or an iterable, which doesn't have to end
    """  #53 (line in Coconut source)
    table = once(lambda: tableOf(runGrammar(grammar)))  #54 (line in Coconut source)

    @_coconut_tco  #56 (line in Coconut source)
    def parse(inp: T.Any) -> Result[_coconut_typevar_A_3]:  #56 (line in Coconut source)
        source = inp if (isinstance)(inp, T.Sequence) else reiterable(inp)  #57 (line in Coconut source)
        return _coconut_tail_call_of(_parsed)(table(), source, iter(source), startOf(table()), 0)  #58 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "Result": lambda: Result, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #56 (line in Coconut source)


    return parse  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parser)  #48 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _parsed(table: Table, inp: T.Any, tokens: T.Iterator[T.Any], states: T.List[State], at: int) -> Result:  #63 (line in Coconut source)
    """The results from a position on, given the states and tokens that are left there."""  #64 (line in Coconut source)
    here = _position(table, _coconut_partial(_look, list(_coconut_iter_getitem(tokens, _coconut.slice(None, 1)))), ident, states)  #65 (line in Coconut source)
    rest = lambda: inp[at:] if (isinstance)(inp, T.Sequence) else _coconut_iter_getitem(inp, _coconut.slice(at, None))  #66 (line in Coconut source)

    @_coconut_tco  #68 (line in Coconut source)
    def after() -> Result:  #68 (line in Coconut source)
        if not here.later:  #69 (line in Coconut source)
            return Ended(Report(at, reduce(_with_name, reversed(here.names), []), rest()))  #70 (line in Coconut source)
        return _coconut_tail_call_of(_parsed)(table, inp, tokens, here.later, at + 1)  #71 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"Result": lambda: Result})  #68 (line in Coconut source)


    if here.done:  #73 (line in Coconut source)
        return Parsed(once(lambda: resultsOf(madeOf, here.done)), at, rest, once(after))  #74 (line in Coconut source)
    return _coconut_tail_call_of(after)()  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #63 (line in Coconut source)


def _with_name(names: T.List[T.Any], name: T.Any) -> T.List[T.Any]:  #78 (line in Coconut source)
    return names if name in names else [*names, name]  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_name)  #78 (line in Coconut source)


def _look(token: T.List[T.Any], test: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #82 (line in Coconut source)
    """What the token here is to a terminal, if there's a token."""  #83 (line in Coconut source)
    found = test(token[0]) if token else None  #84 (line in Coconut source)
    return [found.x,] if (isinstance)(found, Just) else []  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look)  #82 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def _all_results(result: Result[_coconut_typevar_A_4], before: T.Any) -> (_coconut.typing.Tuple[T.List[Parsed], Report]):  #88 (line in Coconut source)
    while True:  #88 (line in Coconut source)
        _coconut_case_match_to_0 = result  #89 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #90 (line in Coconut source)
            _coconut_match_set_name_ending = _coconut_sentinel  #90 (line in Coconut source)
            ending = _coconut_sentinel  #90 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ended):  #90 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Ended and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Ended, 'Ended', 1)  #90 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #90 (line in Coconut source)
                _coconut_match_set_name_ending = _coconut_match_temp_0[0]  #90 (line in Coconut source)
                _coconut_case_match_check_0 = True  #90 (line in Coconut source)
        if _coconut_case_match_check_0:  #90 (line in Coconut source)
            ending = _coconut_match_set_name_ending  #90 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #90 (line in Coconut source)
            return ([*unfold(ident, before),][::-1], ending)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #92 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_sentinel  #92 (line in Coconut source)
                found = _coconut_sentinel  #92 (line in Coconut source)
                after = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Parsed):  #92 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_case_match_to_0  #92 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Parsed and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, Parsed, 'Parsed', 4)  #92 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #92 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[3]  #92 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_case_match_check_0:  #92 (line in Coconut source)
                found = _coconut_match_set_name_found  #92 (line in Coconut source)
                after = _coconut_match_set_name_after  #92 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
                try:  #93 (line in Coconut source)
                    _coconut_tre_check_0 = _all_results is _coconut_recursive_func_0  #93 (line in Coconut source)
                except _coconut.NameError:  #93 (line in Coconut source)
                    _coconut_tre_check_0 = False  #93 (line in Coconut source)
                if _coconut_tre_check_0:  #93 (line in Coconut source)
                    (result, before,) = (after(), (found, before),)  #93 (line in Coconut source)
                    continue  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    return _coconut_tail_call_of(_all_results)(after(), (found, before))  #93 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Ended) or _coconut.isinstance(_coconut_case_match_to_0, Parsed):  #89 (line in Coconut source)
                    _coconut.match_already_handled()  #89 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #89 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #89 (line in Coconut source)
                try: assert not _coconut.isinstance(result, (Ended, Parsed))  #89 (line in Coconut source)
                finally: pass  #89 (line in Coconut source)
        return None  #88 (line in Coconut source)
_coconut_recursive_func_0 = _all_results  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_results)  #88 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #96 (line in Coconut source)

def allParses(parse: Parser[_coconut_typevar_A_5], inp: T.Any) -> (_coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[_coconut_typevar_A_5, int])], Report]):  #96 (line in Coconut source)
    """
    allParses :: Parser e i a -> i -> ([(a, Int)], Report e i)
    -- every result, for all of the input or only the first part of it, with
    --  the position that it goes to; those that end first are first
    """  #101 (line in Coconut source)
    found, ending = _all_results(parse(inp), None)  #102 (line in Coconut source)
    return ([(x, one.position) for one in found for x in one.results()], ending)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allParses)  #96 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #106 (line in Coconut source)

def fullParses(parse: Parser[_coconut_typevar_A_6], inp: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], Report]):  #106 (line in Coconut source)
    """
    fullParses :: ListLike i t => Parser e i a -> i -> ([a], Report e i)
    -- every result for all of the input
    """  #110 (line in Coconut source)
    found, ending = _all_results(parse(inp), None)  #111 (line in Coconut source)
# (only the last ones can be for all of it)
    return (found[-1].results() if found and not list(_coconut_iter_getitem(found[-1].rest(), _coconut.slice(None, 1))) else [], ending)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullParses)  #106 (line in Coconut source)


def report(parse: Parser[T.Any], inp: T.Any) -> Report:  #116 (line in Coconut source)
    """
    report :: Parser e i a -> i -> Report e i
    -- only the Report, which can take much less time than the results, if
    --  there are many ways to parse the input
    """  #121 (line in Coconut source)
    return _all_results(parse(inp), None)[1]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #116 (line in Coconut source)


__all__ = [  #125 (line in Coconut source)
    "Report",  #126 (line in Coconut source)
    "Result",  #127 (line in Coconut source)
    "once",  #128 (line in Coconut source)
    "parser",  #129 (line in Coconut source)
    "allParses",  #130 (line in Coconut source)
    "fullParses",  #131 (line in Coconut source)
    "report",  #132 (line in Coconut source)
    "Parser",  #133 (line in Coconut source)
    "Ended",  #134 (line in Coconut source)
    "Parsed"]  #135 (line in Coconut source)
