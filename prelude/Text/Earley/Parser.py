#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7298d145

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #21 (line in Coconut source)
if TYPE_CHECKING:  #21 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.typing.Tuple['int', 'T.List[_coconut_typevar_E_0]', '_coconut_typevar_I_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #21 (line in Coconut source)
        __match_args__ = ('position', 'expected', 'unconsumed')  #21 (line in Coconut source)
        def __new__(cls, position: 'int', expected: 'T.List[_coconut_typevar_E_0]', unconsumed: '_coconut_typevar_I_0'):  #21 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def position(self) -> 'int':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def expected(self) -> 'T.List[_coconut_typevar_E_0]':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
        @_coconut.property  #21 (line in Coconut source)
        def unconsumed(self) -> '_coconut_typevar_I_0':  #21 (line in Coconut source)
            raise _coconut.NotImplementedError()  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    class _coconut_data_fields_Report(_coconut.NamedTuple("Report", [("position", 'int'), ("expected", 'T.List[_coconut_typevar_E_0]'), ("unconsumed", '_coconut_typevar_I_0')]), _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #21 (line in Coconut source)
        __slots__ = ()  #21 (line in Coconut source)
class Report(_coconut_data_fields_Report[_coconut_typevar_E_0, _coconut_typevar_I_0], _coconut.typing.Generic[_coconut_typevar_E_0, _coconut_typevar_I_0]):  #21 (line in Coconut source)
    """
    data Report e i = Report { position :: Int, expected :: [e], unconsumed :: i }
    -- how far the input could be parsed, the names of what could have been
    --  there (each of them once, unlike in Haskell), and the rest of the
    --  input. There's a Report when it could be parsed, too
    """  #27 (line in Coconut source)


    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('position', 'expected', 'unconsumed')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        position: int  #21 (line in Coconut source)
        expected: T.List[_coconut_typevar_E_0]  #21 (line in Coconut source)
        unconsumed: _coconut_typevar_I_0  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (position, expected, unconsumed,) = _coconut.data_field_getters(3)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('position', 'expected', 'unconsumed'))  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    class _coconut_type_first_Result(_coconut.type_first['Result']): pass  # pyright: ignore[reportMissingTypeArgument]  #30 (line in Coconut source)
class _coconut_union_Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #30 (line in Coconut source)
    """
    data Result s e i a = Ended (Report e i) | Parsed (ST s [a]) Int i (ST s (Result s e i a))
    -- how it ended, or some results, for the input up to a position: they're
    --  given by functions, along with the rest of the input and the results
    --  after these, since finding them can take long
    """  #36 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    if TYPE_CHECKING:  #30 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]], ...]]'  #30 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Result[_coconut.typing.Any]]]'  #30 (line in Coconut source)
    else:  #30 (line in Coconut source)
        _coconut_union_variants = ('Ended', 'Parsed')  #30 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Result = _coconut.class_named(_coconut_py_str('Result'))(_coconut_union_Result)  #30 (line in Coconut source)
if TYPE_CHECKING:  #37 (line in Coconut source)
    class _coconut_data_tuple_Ended(_coconut.typing.Tuple['Report'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        pass  #37 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut_type_first_Result, _coconut_data_tuple_Ended[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __match_args__ = ('ending',)  #37 (line in Coconut source)
        def __new__(cls, ending: 'Report') -> 'Ended[_coconut.typing.Any]':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
        @_coconut.property  #37 (line in Coconut source)
        def ending(self) -> 'Report':  #37 (line in Coconut source)
            raise _coconut.NotImplementedError()  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    class _coconut_data_fields_Ended(_coconut.NamedTuple("Ended", [("ending", 'Report')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #37 (line in Coconut source)
        __slots__ = ()  #37 (line in Coconut source)
class Ended(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Ended[_coconut_typevar_A_0], _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('ending',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        ending: Report  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ending,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ending',))  #37 (line in Coconut source)

if TYPE_CHECKING:  #39 (line in Coconut source)
    class _coconut_data_tuple_Parsed(_coconut.typing.Tuple['_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]', 'int', '_coconut.typing.Callable[[], T.Any]', '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        pass  #39 (line in Coconut source)
    class _coconut_data_fields_Parsed(_coconut_type_first_Result, _coconut_data_tuple_Parsed[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __match_args__ = ('results', 'position', 'rest', 'next')  #39 (line in Coconut source)
        def __new__(cls,  #39 (line in Coconut source)
            results: '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]',  #40 (line in Coconut source)
            position: 'int',  #41 (line in Coconut source)
            rest: '_coconut.typing.Callable[[], T.Any]',  #42 (line in Coconut source)
            next: '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]'):  #43 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def results(self) -> '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def position(self) -> 'int':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def rest(self) -> '_coconut.typing.Callable[[], T.Any]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
        @_coconut.property  #39 (line in Coconut source)
        def next(self) -> '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]':  #39 (line in Coconut source)
            raise _coconut.NotImplementedError()  #39 (line in Coconut source)
else:  #39 (line in Coconut source)
    class _coconut_data_fields_Parsed(_coconut.NamedTuple("Parsed", [("results", '_coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]'), ("position", 'int'), ("rest", '_coconut.typing.Callable[[], T.Any]'), ("next", '_coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #39 (line in Coconut source)
        __slots__ = ()  #39 (line in Coconut source)
class Parsed(_coconut_union_Result[_coconut_typevar_A_0], _coconut_data_fields_Parsed[_coconut_typevar_A_0], _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('results', 'position', 'rest', 'next')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        results: _coconut.typing.Callable[[], T.List[_coconut_typevar_A_0]]  #39 (line in Coconut source)
        position: int  #39 (line in Coconut source)
        rest: _coconut.typing.Callable[[], T.Any]  #39 (line in Coconut source)
        next: _coconut.typing.Callable[[], Result[_coconut_typevar_A_0]]  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (results, position, rest, next,) = _coconut.data_field_getters(4)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('results', 'position', 'rest', 'next'))  #39 (line in Coconut source)


if TYPE_CHECKING:  #30 (line in Coconut source)
    _coconut_never_type_Result: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Ended[_coconut.typing.Any], _coconut_data_tuple_Parsed[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #30 (line in Coconut source)
    Result: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Result, Ended[_coconut_typevar_A_0], Parsed[_coconut_typevar_A_0]]  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    _coconut_union_Result.__union_variants__ = (Ended, Parsed)  #30 (line in Coconut source)
    _coconut_union_Result.__union__ = _coconut_union_Result  #30 (line in Coconut source)
    Result = _coconut_union_Result  #30 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #47 (line in Coconut source)
if TYPE_CHECKING:  #47 (line in Coconut source)
    Parser = _coconut.TypeAliasType("Parser", '_coconut.typing.Callable[[T.Any], Result[_coconut_typevar_A_1]]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Parser = _coconut_type_alias('Parser', '_coconut.typing.Callable[[T.Any], Result[_coconut_typevar_A_1]]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #47 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #50 (line in Coconut source)

def once(func: _coconut.typing.Callable[[], _coconut_typevar_A_2]) -> _coconut.typing.Callable[[], _coconut_typevar_A_2]:  #50 (line in Coconut source)
    """A function that calls func only the first time."""  #51 (line in Coconut source)
    found: T.List[_coconut_typevar_A_2] = []  #52 (line in Coconut source)

    def result() -> _coconut_typevar_A_2:  #54 (line in Coconut source)
        if not found:  #55 (line in Coconut source)
            found.append(func())  # NOQA (the parser's own state)  #56 (line in Coconut source)
        return found[0]  #57 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(result, None, lambda: {"_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #54 (line in Coconut source)


    return result  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(once)  #50 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #62 (line in Coconut source)

def parser(grammar: _coconut.typing.Union[Grammar[Prod[_coconut_typevar_A_3]], Prod[_coconut_typevar_A_3]]) -> Parser[_coconut_typevar_A_3]:  #62 (line in Coconut source)
    """
    parser :: ListLike i t => (forall r. Grammar r (Prod r e t a)) -> Parser e i a
    -- the parser of a grammar, or of a Prod. Its input can be a str or any
    --  other sequence of tokens, or an iterable, which doesn't have to end
    """  #67 (line in Coconut source)
    table = once(lambda: tableOf(runGrammar(grammar)))  #68 (line in Coconut source)

    @_coconut_tco  #70 (line in Coconut source)
    def parse(inp: T.Any) -> Result[_coconut_typevar_A_3]:  #70 (line in Coconut source)
        source = inp if (isinstance)(inp, T.Sequence) else reiterable(inp)  #71 (line in Coconut source)
        return _coconut_tail_call_of(_parsed)(table(), source, iter(source), startOf(table()), 0)  #72 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse, None, lambda: {"T": lambda: T, "Result": lambda: Result, "_coconut_typevar_A_3": lambda: _coconut_typevar_A_3})  #70 (line in Coconut source)


    return parse  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parser)  #62 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _parsed(  #77 (line in Coconut source)
    table: Table,  #78 (line in Coconut source)
    inp: T.Any,  #79 (line in Coconut source)
    tokens: T.Iterator[T.Any],  #80 (line in Coconut source)
    states: T.List[State],  #81 (line in Coconut source)
    at: int  #82 (line in Coconut source)
    ) -> Result:  #83 (line in Coconut source)
    """The results from a position on, given the states and tokens that are left there."""  #84 (line in Coconut source)
    here = _position(table, _coconut_partial(_look, list(_coconut_iter_getitem(tokens, _coconut.slice(None, 1)))), ident, states)  #85 (line in Coconut source)
    rest = lambda: inp[at:] if (isinstance)(inp, T.Sequence) else _coconut_iter_getitem(inp, _coconut.slice(at, None))  #86 (line in Coconut source)

    @_coconut_tco  #88 (line in Coconut source)
    def after() -> Result:  #88 (line in Coconut source)
        if not here.later:  #89 (line in Coconut source)
            return Ended(  #90 (line in Coconut source)
                Report(at, reduce(_with_name, reversed(here.names), []), rest()))  #91 (line in Coconut source)
        return _coconut_tail_call_of(_parsed)(table, inp, tokens, here.later, at + 1)  #93 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(after, None, lambda: {"Result": lambda: Result})  #88 (line in Coconut source)


    if here.done:  #95 (line in Coconut source)
        return Parsed(once(lambda: resultsOf(madeOf, here.done)), at, rest, once(after))  #96 (line in Coconut source)
    return _coconut_tail_call_of(after)()  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parsed)  #77 (line in Coconut source)


def _with_name(names: T.List[T.Any], name: T.Any) -> T.List[T.Any]:  #100 (line in Coconut source)
    return names if name in names else [*names, name]  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_name)  #100 (line in Coconut source)


def _look(token: T.List[T.Any], test: _coconut.typing.Callable[[T.Any], T.Any]) -> T.List[T.Any]:  #104 (line in Coconut source)
    """What the token here is to a terminal, if there's a token."""  #105 (line in Coconut source)
    found = test(token[0]) if token else None  #106 (line in Coconut source)
    return [found.x,] if (isinstance)(found, Just) else []  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look)  #104 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #111 (line in Coconut source)
def _all_results(result: Result[_coconut_typevar_A_4], before: T.Any) -> (_coconut.typing.Tuple[T.List[Parsed], Report]):  #110 (line in Coconut source)
    while True:  #110 (line in Coconut source)
        _coconut_case_match_to_0 = result  #111 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
        if TYPE_CHECKING:  #112 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #112 (line in Coconut source)
            _coconut_match_set_name_ending = _coconut.unmatched  #112 (line in Coconut source)
            ending = _coconut.unmatched  #112 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Ended):  #112 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Ended and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, Ended, 'Ended', 1)  #112 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
                _coconut_match_set_name_ending = _coconut_match_temp_0[0]  #112 (line in Coconut source)
                _coconut_case_match_check_0 = True  #112 (line in Coconut source)
        if _coconut_case_match_check_0:  #112 (line in Coconut source)
            ending = _coconut_match_set_name_ending  #112 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
            return ([*unfold(ident, before),][::-1], ending)  #113 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #114 (line in Coconut source)
                _coconut_match_set_name_found = _coconut.unmatched  #114 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #114 (line in Coconut source)
                found = _coconut.unmatched  #114 (line in Coconut source)
                after = _coconut.unmatched  #114 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Parsed):  #114 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_case_match_to_0  #114 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is Parsed and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, Parsed, 'Parsed', 4)  #114 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #114 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[3]  #114 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_case_match_check_0:  #114 (line in Coconut source)
                found = _coconut_match_set_name_found  #114 (line in Coconut source)
                after = _coconut_match_set_name_after  #114 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #114 (line in Coconut source)
                try:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = _all_results is _coconut_recursive_func_0  #115 (line in Coconut source)
                except _coconut.NameError:  #115 (line in Coconut source)
                    _coconut_tre_check_0 = False  #115 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #115 (line in Coconut source)
                    (result, before,) = (after(), (found, before),)  #115 (line in Coconut source)
                    continue  #115 (line in Coconut source)
                else:  #115 (line in Coconut source)
                    return _coconut_tail_call_of(_all_results)(after(), (found, before))  #115 (line in Coconut source)



        if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Ended) or _coconut.isinstance(_coconut_case_match_to_0, Parsed):  #111 (line in Coconut source)
                    _coconut.match_already_handled()  #111 (line in Coconut source)
                else:  #111 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #111 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #111 (line in Coconut source)
                assert not _coconut.isinstance(result, (Ended, Parsed))  #111 (line in Coconut source)
        return None  #110 (line in Coconut source)
_coconut_recursive_func_0 = _all_results  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_results)  #110 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #118 (line in Coconut source)

def allParses(parse: Parser[_coconut_typevar_A_5], inp: T.Any) -> (_coconut.typing.Tuple[T.List[(_coconut.typing.Tuple[_coconut_typevar_A_5, int])], Report]):  #118 (line in Coconut source)
    """
    allParses :: Parser e i a -> i -> ([(a, Int)], Report e i)
    -- every result, for all of the input or only the first part of it, with
    --  the position that it goes to; those that end first are first
    """  #123 (line in Coconut source)
    found, ending = _all_results(parse(inp), None)  #124 (line in Coconut source)
    return ([(x, one.position) for one in found for x in one.results()], ending)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(allParses)  #118 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #128 (line in Coconut source)

def fullParses(parse: Parser[_coconut_typevar_A_6], inp: T.Any) -> (_coconut.typing.Tuple[T.List[_coconut_typevar_A_6], Report]):  #128 (line in Coconut source)
    """
    fullParses :: ListLike i t => Parser e i a -> i -> ([a], Report e i)
    -- every result for all of the input
    """  #132 (line in Coconut source)
    found, ending = _all_results(parse(inp), None)  #133 (line in Coconut source)
    # (only the last ones can be for all of it)
    return (  #135 (line in Coconut source)
        found[-1].results() if found and not list(_coconut_iter_getitem(found[-1].rest(), _coconut.slice(None, 1))) else [], ending)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fullParses)  #128 (line in Coconut source)


def report(parse: Parser[T.Any], inp: T.Any) -> Report:  #140 (line in Coconut source)
    """
    report :: Parser e i a -> i -> Report e i
    -- only the Report, which can take much less time than the results, if
    --  there are many ways to parse the input
    """  #145 (line in Coconut source)
    return _all_results(parse(inp), None)[1]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #140 (line in Coconut source)


__all__ = [  #149 (line in Coconut source)
    "Report",  #150 (line in Coconut source)
    "Result",  #151 (line in Coconut source)
    "once",  #152 (line in Coconut source)
    "parser",  #153 (line in Coconut source)
    "allParses",  #154 (line in Coconut source)
    "fullParses",  #155 (line in Coconut source)
    "report",  #156 (line in Coconut source)
    "Parser",  #157 (line in Coconut source)
    "Ended",  #158 (line in Coconut source)
    "Parsed"]  #159 (line in Coconut source)
