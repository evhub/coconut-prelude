#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd03dce07

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/GraphViz/Parsing.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.GraphViz.Parsing: reading Dot code.

Something can be parsed if its type has a static method __parseUnqt__, which
is the parser of what's inside of quotes. Outside of them, it's the same with
quotes around it or not, unless there's a __parse__ too. __parseUnqtList__ and
__parseList__ are for lists of it. Each of these is given the arguments of the
type, if it's generic.

    data Temperature(degrees: int):
        @staticmethod
        def __parseUnqt__() -> Parse[Temperature] =
            (parseUnqt(int) `seqAl` string("C")).__fmap__(Temperature)

    parseIt_(Temperature, '"20C"') == Temperature(20)

The functions that use these take the type first: parse(int), or
parse(type Temperature[]).

A parser that fails lets another one try (p.onFail(q)), whatever it has read,
until it's committed (by commit, failBad, or adjustErrBad), as it is by the =
of an attribute.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import re as _re  #25 (line in Coconut source)
if TYPE_CHECKING:  #26 (line in Coconut source)
    import typing as T  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    try:  #26 (line in Coconut source)
        T = _coconut.typing  #26 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #26 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #26 (line in Coconut source)

from prelude.base.classes import Monadic  #28 (line in Coconut source)
from prelude.base.classes import asActionOf  #28 (line in Coconut source)
from prelude.base.instances import defines  #29 (line in Coconut source)
from prelude.base.instances import instance  #29 (line in Coconut source)
from prelude.base.instances import method  #29 (line in Coconut source)
from prelude.base.instances import noInstance  #29 (line in Coconut source)
from prelude.base.types import Either  #30 (line in Coconut source)
from prelude.base.types import Just  #30 (line in Coconut source)
from prelude.base.types import Left  #30 (line in Coconut source)
from prelude.base.types import Maybe  #30 (line in Coconut source)
from prelude.base.types import Nothing  #30 (line in Coconut source)
from prelude.base.types import Right  #30 (line in Coconut source)
from prelude.base.types import Unit  #30 (line in Coconut source)
from prelude.base.types import nothing  #30 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BrewerName  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import Brewer  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import BScheme  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import ColorScheme  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import SVG  #31 (line in Coconut source)
from prelude.Data.GraphViz.Internal.ColorScheme import X11  #31 (line in Coconut source)
from prelude.Data.GraphViz.Exception import NotDotCode  #39 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import GraphvizState  #40 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import initialState  #40 (line in Coconut source)
from prelude.Data.GraphViz.Internal.State import setColorScheme  #40 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import NAME_REST  #45 (line in Coconut source)
from prelude.Data.GraphViz.Internal.Util import NAME_START  #45 (line in Coconut source)
from prelude.Data.Version import Version  #46 (line in Coconut source)
from prelude.typevars import TypeForm  #47 (line in Coconut source)
from prelude.base.deriving import constructors_of  #48 (line in Coconut source)
from prelude.util import type_parts  #49 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #52 (line in Coconut source)
class _coconut_union__Result(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #52 (line in Coconut source)
    """How a parser ended: in what state, where, and whether what comes next has to work."""  #53 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union__Result[_coconut.typing.Any]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Result[_coconut.typing.Any]]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('_Good', '_Bad')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Result = _coconut.class_named(_coconut_py_str('_Result'))(_coconut_union__Result)  #52 (line in Coconut source)
if TYPE_CHECKING:  #54 (line in Coconut source)
    class _coconut_data_fields__Good(_coconut.typing.Tuple['_coconut_typevar_A_0', 'GraphvizState', 'int', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __match_args__ = ('value', 'state', 'pos', 'committed')  #54 (line in Coconut source)
        def __new__(cls, value: '_coconut_typevar_A_0', state: 'GraphvizState', pos: 'int', committed: 'bool'):  #54 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def value(self) -> '_coconut_typevar_A_0':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def state(self) -> 'GraphvizState':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def pos(self) -> 'int':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
        @_coconut.property  #54 (line in Coconut source)
        def committed(self) -> 'bool':  #54 (line in Coconut source)
            raise _coconut.NotImplementedError()  #54 (line in Coconut source)
else:  #54 (line in Coconut source)
    class _coconut_data_fields__Good(_coconut.NamedTuple("_Good", [("value", '_coconut_typevar_A_0'), ("state", 'GraphvizState'), ("pos", 'int'), ("committed", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #54 (line in Coconut source)
        __slots__ = ()  #54 (line in Coconut source)
class _Good(_coconut_union__Result[_coconut_typevar_A_0], _coconut_data_fields__Good[_coconut_typevar_A_0], _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('value', 'state', 'pos', 'committed')  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        value: _coconut_typevar_A_0  #54 (line in Coconut source)
        state: GraphvizState  #54 (line in Coconut source)
        pos: int  #54 (line in Coconut source)
        committed: bool  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value, state, pos, committed,) = _coconut.data_field_getters(4)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value', 'state', 'pos', 'committed'))  #54 (line in Coconut source)
if TYPE_CHECKING:  #55 (line in Coconut source)
    class _coconut_data_fields__Bad(_coconut.typing.Tuple['_coconut.typing.Callable[[], str]', 'int', 'bool'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __match_args__ = ('message', 'pos', 'committed')  #55 (line in Coconut source)
        def __new__(cls, message: '_coconut.typing.Callable[[], str]', pos: 'int', committed: 'bool') -> '_Bad[_coconut.typing.Any]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def message(self) -> '_coconut.typing.Callable[[], str]':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def pos(self) -> 'int':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
        @_coconut.property  #55 (line in Coconut source)
        def committed(self) -> 'bool':  #55 (line in Coconut source)
            raise _coconut.NotImplementedError()  #55 (line in Coconut source)
else:  #55 (line in Coconut source)
    class _coconut_data_fields__Bad(_coconut.NamedTuple("_Bad", [("message", '_coconut.typing.Callable[[], str]'), ("pos", 'int'), ("committed", 'bool')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #55 (line in Coconut source)
        __slots__ = ()  #55 (line in Coconut source)
class _Bad(_coconut_union__Result[_coconut_typevar_A_0], _coconut_data_fields__Bad[_coconut_typevar_A_0], _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('message', 'pos', 'committed')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        message: _coconut.typing.Callable[[], str]  #55 (line in Coconut source)
        pos: int  #55 (line in Coconut source)
        committed: bool  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, pos, committed,) = _coconut.data_field_getters(3)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'pos', 'committed'))  #55 (line in Coconut source)


if TYPE_CHECKING:  #52 (line in Coconut source)
    _Result: _coconut.typing.TypeAlias = _coconut.typing.Union[_Good[_coconut_typevar_A_0], _Bad[_coconut_typevar_A_0]]  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union__Result.__union_variants__ = (_Good, _Bad)  #52 (line in Coconut source)
    _coconut_union__Result.__union__ = _coconut_union__Result  #52 (line in Coconut source)
    _Result = _coconut_union__Result  #52 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #58 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #65 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #94 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #101 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #104 (line in Coconut source)
if TYPE_CHECKING:  #58 (line in Coconut source)
    class _coconut_data_fields_Parse(_coconut.typing.Tuple['_coconut.typing.Callable[[GraphvizState, str, int], _Result[_coconut_typevar_A_1]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #58 (line in Coconut source)
        __match_args__ = ('run',)  #58 (line in Coconut source)
        def __new__(cls, run: '_coconut.typing.Callable[[GraphvizState, str, int], _Result[_coconut_typevar_A_1]]'):  #58 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #58 (line in Coconut source)
        @_coconut.property  #58 (line in Coconut source)
        def run(self) -> '_coconut.typing.Callable[[GraphvizState, str, int], _Result[_coconut_typevar_A_1]]':  #58 (line in Coconut source)
            raise _coconut.NotImplementedError()  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    class _coconut_data_fields_Parse(_coconut.NamedTuple("Parse", [("run", '_coconut.typing.Callable[[GraphvizState, str, int], _Result[_coconut_typevar_A_1]]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #58 (line in Coconut source)
        __slots__ = ()  #58 (line in Coconut source)
class Parse(_coconut_data_fields_Parse[_coconut_typevar_A_1], Monadic[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #58 (line in Coconut source)
    """
    type Parse a = Parser GraphvizState a
    -- a Monad and an Alternative
    """  #62 (line in Coconut source)

    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('run',)  #58 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        run: _coconut.typing.Callable[[GraphvizState, str, int], _Result[_coconut_typevar_A_1]]  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run,) = _coconut.data_field_getters(1)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #58 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #58 (line in Coconut source)
        __iter_getitem__ = None  #58 (line in Coconut source)

    @staticmethod  #64 (line in Coconut source)
    def __pure__(x: _coconut_typevar_B_0) -> Parse[_coconut_typevar_B_0]:  #65 (line in Coconut source)
        return Parse(lambda gs, s, pos: _Good(x, gs, pos, False))  #65 (line in Coconut source)


    @staticmethod  #67 (line in Coconut source)
    def __fail__(msg: str) -> Parse[T.Any]:  #68 (line in Coconut source)
        return Parse(  #68 (line in Coconut source)
            lambda gs, s, pos: _Bad(lambda: msg, pos, False))  #69 (line in Coconut source)


    @staticmethod  #72 (line in Coconut source)
    @_coconut_tco  #73 (line in Coconut source)
    def __empty__() -> Parse[T.Any]:  #73 (line in Coconut source)
        return _coconut_tail_call_of(Parse.__fail__)("no parse")  #73 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> Parse[_coconut_typevar_B_1]:  #75 (line in Coconut source)
        def mapped(gs: GraphvizState, s: str, pos: int) -> _Result[_coconut_typevar_B_1]:  #76 (line in Coconut source)
            _coconut_case_match_to_0 = self.run(gs, s, pos)  #77 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #78 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #78 (line in Coconut source)
                _coconut_match_set_name_end = _coconut.unmatched  #78 (line in Coconut source)
                _coconut_match_set_name_committed = _coconut.unmatched  #78 (line in Coconut source)
                x = _coconut.unmatched  #78 (line in Coconut source)
                after = _coconut.unmatched  #78 (line in Coconut source)
                end = _coconut.unmatched  #78 (line in Coconut source)
                committed = _coconut.unmatched  #78 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _Good):  #78 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is _Good and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, _Good, '_Good', 4)  #78 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #78 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_0[1]  #78 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_0[2]  #78 (line in Coconut source)
                    _coconut_match_set_name_committed = _coconut_match_temp_0[3]  #78 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                after = _coconut_match_set_name_after  #78 (line in Coconut source)
                end = _coconut_match_set_name_end  #78 (line in Coconut source)
                committed = _coconut_match_set_name_committed  #78 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
                return _Good(  #78 (line in Coconut source)
                    func(x), after, end, committed)  #79 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                bad = _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0, _Good)  #81 (line in Coconut source)
            bad = _coconut_case_match_to_0  #81 (line in Coconut source)
            return T.cast(T.Any, bad)  #81 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapped, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "_coconut_typevar_B_1": lambda: _coconut_typevar_B_1})  #76 (line in Coconut source)


        return Parse(mapped)  #83 (line in Coconut source)


    def __bind__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], Parse[_coconut_typevar_B_2]]) -> Parse[_coconut_typevar_B_2]:  #85 (line in Coconut source)
        @_coconut_tco  #86 (line in Coconut source)
        def bound(gs: GraphvizState, s: str, pos: int) -> _Result[_coconut_typevar_B_2]:  #86 (line in Coconut source)
            _coconut_case_match_to_1 = self.run(gs, s, pos)  #87 (line in Coconut source)
            _coconut_case_match_check_1 = False  # type: _coconut.bool  #88 (line in Coconut source)
            if TYPE_CHECKING:  #88 (line in Coconut source)
                _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #88 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_after = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_end = _coconut.unmatched  #88 (line in Coconut source)
                _coconut_match_set_name_committed = _coconut.unmatched  #88 (line in Coconut source)
                x = _coconut.unmatched  #88 (line in Coconut source)
                after = _coconut.unmatched  #88 (line in Coconut source)
                end = _coconut.unmatched  #88 (line in Coconut source)
                committed = _coconut.unmatched  #88 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _Good):  #88 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Good and _coconut.len(_coconut_case_match_to_1) == 4 else _coconut_match_data_fields(_coconut_case_match_to_1, _Good, '_Good', 4)  #88 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #88 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #88 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_1[1]  #88 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_1[2]  #88 (line in Coconut source)
                    _coconut_match_set_name_committed = _coconut_match_temp_1[3]  #88 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_case_match_check_1:  #88 (line in Coconut source)
                x = _coconut_match_set_name_x  #88 (line in Coconut source)
                after = _coconut_match_set_name_after  #88 (line in Coconut source)
                end = _coconut_match_set_name_end  #88 (line in Coconut source)
                committed = _coconut_match_set_name_committed  #88 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #88 (line in Coconut source)
                return _coconut_tail_call_of((_committing))(committed, ((asActionOf)(func(x), _done)).run(after, s, end))  # type: ignore  #89 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                bad = _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #90 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1, _Good)  #90 (line in Coconut source)
            bad = _coconut_case_match_to_1  #90 (line in Coconut source)
            return T.cast(T.Any, bad)  #90 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(bound, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "_coconut_typevar_B_2": lambda: _coconut_typevar_B_2})  #86 (line in Coconut source)


        return Parse(bound)  #92 (line in Coconut source)


    @_coconut_tco  #94 (line in Coconut source)
    def __alt__(self, other: Parse[_coconut_typevar_B_3]) -> Parse[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_3]]:  #94 (line in Coconut source)
        return _coconut_tail_call_of(self.onFail)(other)  #94 (line in Coconut source)


    @staticmethod  #96 (line in Coconut source)
    def __modifyGS__(func: _coconut.typing.Callable[[GraphvizState], GraphvizState]) -> Parse[Unit]:  #97 (line in Coconut source)
        return Parse(lambda gs, s, pos: _Good((), func(gs), pos, False))  #98 (line in Coconut source)


    @staticmethod  #100 (line in Coconut source)
    def __getsGS__(func: _coconut.typing.Callable[[GraphvizState], _coconut_typevar_B_4]) -> Parse[_coconut_typevar_B_4]:  #101 (line in Coconut source)
        return Parse(lambda gs, s, pos: _Good(func(gs), gs, pos, False))  #102 (line in Coconut source)


    def onFail(self, other: Parse[_coconut_typevar_B_5]) -> Parse[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #104 (line in Coconut source)
        """
        onFail :: Parser s a -> Parser s a -> Parser s a
        -- the first of these to work, if the first one's failure isn't committed
        """  #108 (line in Coconut source)

        @_coconut_tco  #110 (line in Coconut source)
        def tried(gs: GraphvizState, s: str, pos: int) -> _Result[_coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_5]]:  #110 (line in Coconut source)
            _coconut_case_match_to_2 = self.run(gs, s, pos)  #111 (line in Coconut source)
            _coconut_case_match_check_2 = False  # type: _coconut.bool  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #112 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _Bad):  #112 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_2 if _coconut_type(_coconut_case_match_to_2) is _Bad and _coconut.len(_coconut_case_match_to_2) == 3 else _coconut_match_data_fields(_coconut_case_match_to_2, _Bad, '_Bad', 3)  #112 (line in Coconut source)
                if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_2[2] is False):  #112 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #112 (line in Coconut source)
                return _coconut_tail_call_of(other.run)(gs, s, pos)  #112 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #113 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  # type: ignore  #113 (line in Coconut source)
            result = _coconut_case_match_to_2  # type: ignore  #113 (line in Coconut source)
            return result  # type: ignore  #113 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(tried, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "_coconut": lambda: _coconut, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1, "_coconut_typevar_B_5": lambda: _coconut_typevar_B_5})  #110 (line in Coconut source)


        return Parse(tried)  #115 (line in Coconut source)


    @_coconut_tco  #117 (line in Coconut source)
    def adjustErr(self, func: _coconut.typing.Callable[[str], str]) -> Parse[_coconut_typevar_A_1]:  #117 (line in Coconut source)
        """
        adjustErr :: Parser s a -> (String -> String) -> Parser s a
        """  #120 (line in Coconut source)
        return _coconut_tail_call_of(_on_failure)(self, func, False)  #121 (line in Coconut source)


    @_coconut_tco  #123 (line in Coconut source)
    def adjustErrBad(self, func: _coconut.typing.Callable[[str], str]) -> Parse[_coconut_typevar_A_1]:  #123 (line in Coconut source)
        """
        adjustErrBad :: Parser s a -> (String -> String) -> Parser s a
        -- adjustErr, with a failure that nothing else gets to try after
        """  #127 (line in Coconut source)
        return _coconut_tail_call_of(_on_failure)(self, func, True)  #128 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run',))  #128 (line in Coconut source)

if TYPE_CHECKING:  #131 (line in Coconut source)
    def _committing(committed: bool, result: _Result[T.Any]) -> _Result[T.Any]:  #131 (line in Coconut source)
        """A result after something that was committed or not."""  #131 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #131 (line in Coconut source)
            if committed is False:  #131 (line in Coconut source)
                pass  #131 (line in Coconut source)
            else:  #131 (line in Coconut source)
                _coconut.match_unhandled(committed)  #131 (line in Coconut source)
                if _coconut.isinstance(result, _Good) or _coconut.isinstance(result, _Bad):  #131 (line in Coconut source)
                    pass  #131 (line in Coconut source)
                else:  #131 (line in Coconut source)
                    _coconut.match_must_be_total(result)  #131 (line in Coconut source)
        if _coconut.isinstance(committed, _coconut.bool) and committed is False:  #134 (line in Coconut source)
            return result  #134 (line in Coconut source)
        if _coconut.isinstance(result, _Good):  #135 (line in Coconut source)
            x = result.value  #135 (line in Coconut source)
            gs = result.state  #135 (line in Coconut source)
            _coconut_case_pos_0 = result.pos  #135 (line in Coconut source)
            return _Good(x, gs, _coconut_case_pos_0, True)  #135 (line in Coconut source)
        if _coconut.isinstance(result, _Bad):  #136 (line in Coconut source)
            message = result.message  #136 (line in Coconut source)
            _coconut_case_pos_1 = result.pos  #136 (line in Coconut source)
            return _Bad(message, _coconut_case_pos_1, True)  #136 (line in Coconut source)


        raise _coconut.NotImplementedError  #131 (line in Coconut source)
else:  #131 (line in Coconut source)
    @_coconut_match_params('1 committed, result', {"committed": 'bool', "result": '_Result[T.Any]', "return": '_Result[T.Any]'})  #131 (line in Coconut source)
    def _committing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)
        """A result after something that was committed or not."""  #131 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #131 (line in Coconut source)
        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("result" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                if _coconut_match_args[0] is False:  #134 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("result")  #134 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_temp_3  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                result = _coconut_match_set_name_result  #134 (line in Coconut source)

                return result  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 2:  #135 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #135 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, _Good):  #135 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is _Good and _coconut.len(_coconut_match_temp_4) == 4 else _coconut_match_data_fields(_coconut_match_temp_4, _Good, '_Good', 4)  #135 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #135 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_5[0]  #135 (line in Coconut source)
                        _coconut_match_set_name_gs = _coconut_match_temp_5[1]  #135 (line in Coconut source)
                        _coconut_match_set_name_pos = _coconut_match_temp_5[2]  #135 (line in Coconut source)
                        if not _coconut_match_kwargs:  #135 (line in Coconut source)
                            _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)
                gs = _coconut_match_set_name_gs  #135 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #135 (line in Coconut source)

                return _Good(x, gs, pos, True)  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #136 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, _Bad):  #136 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is _Bad and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, _Bad, '_Bad', 3)  #136 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #136 (line in Coconut source)
                        _coconut_match_set_name_message = _coconut_match_temp_7[0]  #136 (line in Coconut source)
                        _coconut_match_set_name_pos = _coconut_match_temp_7[1]  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                message = _coconut_match_set_name_message  #136 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #136 (line in Coconut source)

                return _Bad(message, pos, True)  #136 (line in Coconut source)



        if _coconut_match_check_0 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _committing', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #139 (line in Coconut source)

def _on_failure(p: Parse[_coconut_typevar_A_2], func: _coconut.typing.Callable[[str], str], commits: bool) -> Parse[_coconut_typevar_A_2]:  #139 (line in Coconut source)
    def adjusted(gs: GraphvizState, s: str, pos: int) -> _Result[_coconut_typevar_A_2]:  #140 (line in Coconut source)
        _coconut_case_match_to_3 = p.run(gs, s, pos)  #141 (line in Coconut source)
        _coconut_case_match_check_3 = False  # type: _coconut.bool  #142 (line in Coconut source)
        if TYPE_CHECKING:  #142 (line in Coconut source)
            _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #142 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #142 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #142 (line in Coconut source)
            _coconut_match_set_name_committed = _coconut.unmatched  #142 (line in Coconut source)
            message = _coconut.unmatched  #142 (line in Coconut source)
            end = _coconut.unmatched  #142 (line in Coconut source)
            committed = _coconut.unmatched  #142 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, _Bad):  #142 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_case_match_to_3 if _coconut_type(_coconut_case_match_to_3) is _Bad and _coconut.len(_coconut_case_match_to_3) == 3 else _coconut_match_data_fields(_coconut_case_match_to_3, _Bad, '_Bad', 3)  #142 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #142 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_8[0]  #142 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_8[1]  #142 (line in Coconut source)
                _coconut_match_set_name_committed = _coconut_match_temp_8[2]  #142 (line in Coconut source)
                _coconut_case_match_check_3 = True  #142 (line in Coconut source)
        if _coconut_case_match_check_3:  #142 (line in Coconut source)
            message = _coconut_match_set_name_message  #142 (line in Coconut source)
            end = _coconut_match_set_name_end  #142 (line in Coconut source)
            committed = _coconut_match_set_name_committed  #142 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #142 (line in Coconut source)
            return _Bad(_coconut_base_compose(message, (func, 0, False)), end, committed or commits)  #143 (line in Coconut source)
        if TYPE_CHECKING:  #144 (line in Coconut source)
            good = _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #144 (line in Coconut source)
            assert not _coconut.isinstance(_coconut_case_match_to_3, _Bad)  #144 (line in Coconut source)
        good = _coconut_case_match_to_3  #144 (line in Coconut source)
        return good  #144 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjusted, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "_coconut_typevar_A_2": lambda: _coconut_typevar_A_2})  #140 (line in Coconut source)


    return Parse(adjusted)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on_failure)  #139 (line in Coconut source)


_done: Parse[Unit] = Parse(lambda gs, s, pos: _Good((), gs, pos, False))  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


# Combining parsers:


def failBad(msg: str) -> Parse[T.Any]:  #155 (line in Coconut source)
    """
    failBad :: String -> Parser s a
    """  #158 (line in Coconut source)
    return Parse(lambda gs, s, pos: _Bad(lambda: msg, pos, True))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failBad)  #155 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #162 (line in Coconut source)

def commit(p: Parse[_coconut_typevar_A_3]) -> Parse[_coconut_typevar_A_3]:  #162 (line in Coconut source)
    """
    commit :: Parser s a -> Parser s a
    """  #165 (line in Coconut source)
    return Parse(lambda gs, s, pos: _committing(True, p.run(gs, s, pos)))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commit)  #162 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #169 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def then(p: Parse[T.Any], q: Parse[_coconut_typevar_A_4]) -> Parse[_coconut_typevar_A_4]:  #169 (line in Coconut source)
    """p *> q"""  #170 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda _: q)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(then)  #169 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def discard(p: Parse[_coconut_typevar_A_5], q: Parse[T.Any]) -> Parse[_coconut_typevar_A_5]:  #174 (line in Coconut source)
    """
    discard :: Parser s a -> Parser s b -> Parser s a
    -- p <* q
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: q.__fmap__(lambda _: x))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(discard)  #174 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #182 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #182 (line in Coconut source)

@_coconut_tco  #183 (line in Coconut source)
def both(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_6], _coconut_typevar_C_0], p: Parse[_coconut_typevar_A_6], q: Parse[_coconut_typevar_B_6]) -> Parse[_coconut_typevar_C_0]:  #182 (line in Coconut source)
    """liftA2 func p q"""  #183 (line in Coconut source)
    return _coconut_tail_call_of(p.__bind__)(lambda x: q.__fmap__(lambda y: func(x, y)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #182 (line in Coconut source)


def oneOf(ps: _coconut.typing.Iterable[Parse[T.Any]]) -> Parse[T.Any]:  #187 (line in Coconut source)
    """
    oneOf :: [Parser s a] -> Parser s a
    -- the first of these to work
    """  #191 (line in Coconut source)
    choices = tuple(ps)  #192 (line in Coconut source)

    def tried(gs: GraphvizState, s: str, pos: int) -> _Result[T.Any]:  #194 (line in Coconut source)
        results = (reiterable)((p.run(gs, s, pos) for p in choices))  #195 (line in Coconut source)
        ends = (filter)(  #196 (line in Coconut source)
            lambda result: (_coconut.isinstance)(result, _Good) or result.committed, results)  #197 (line in Coconut source)
        _coconut_case_match_to_4 = (tuple)(_coconut_iter_getitem((ends), (_coconut.slice(None, 1))))  #199 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #200 (line in Coconut source)
        if TYPE_CHECKING:  #200 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_4,)))  #200 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #200 (line in Coconut source)
            result = _coconut.unmatched  #200 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_4) == 1):  #200 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_case_match_to_4[0]  #200 (line in Coconut source)
            _coconut_case_match_check_4 = True  #200 (line in Coconut source)
        if _coconut_case_match_check_4:  #200 (line in Coconut source)
            result = _coconut_match_set_name_result  #200 (line in Coconut source)
        if _coconut_case_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_4, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_4, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_4, _coconut.str_like_types)):  #200 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (result,)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #200 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #200 (line in Coconut source)
            return result  #201 (line in Coconut source)
        if _coconut_case_match_check_4 is False:  #202 (line in Coconut source)
            return _Bad(lambda: _none_of(results), pos, False)  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tried, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "T": lambda: T})  #194 (line in Coconut source)


    return Parse(tried)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oneOf)  #187 (line in Coconut source)


def _none_of(results: _coconut.typing.Iterable[T.Any]) -> str:  #208 (line in Coconut source)
    return "failed to parse any of the possible choices:\n" + "\n".join(  #209 (line in Coconut source)
        ["  " + result.message().replace("\n", "\n  ") for result in results])  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_none_of)  #208 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #214 (line in Coconut source)

@_coconut_tco  #217 (line in Coconut source)
def optional(p: Parse[_coconut_typevar_A_7]) -> Parse[Maybe[_coconut_typevar_A_7]]:  #214 (line in Coconut source)
    """
    optional :: Parser s a -> Parser s (Maybe a)
    """  #217 (line in Coconut source)
    return _coconut_tail_call_of(p.__fmap__(Just).onFail)(Parse.__pure__(nothing))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optional)  #214 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #221 (line in Coconut source)

def many(p: Parse[_coconut_typevar_A_8]) -> Parse[T.List[_coconut_typevar_A_8]]:  #221 (line in Coconut source)
    """
    many :: Parser s a -> Parser s [a]
    """  #224 (line in Coconut source)

    def repeated(gs: GraphvizState, s: str, pos: int) -> _Result[T.List[_coconut_typevar_A_8]]:  #226 (line in Coconut source)
        # (each result is of the next p, from where the one before it ended)
        results = list(  #228 (line in Coconut source)
            takewhile(  #229 (line in Coconut source)
                (_coconut_complex_partial(_coconut.operator.is_not, {1: None}, 2, ())),  #230 (line in Coconut source)
                iterate(T.cast(T.Any, _coconut_partial(_again, p, s)), _Good(None, gs, pos, False))))  #231 (line in Coconut source)
        values = [result.value for result in results[1:] if (_coconut.isinstance)(result, _Good)]  # type: ignore  #234 (line in Coconut source)
        _coconut_case_match_to_5 = results[-1]  #235 (line in Coconut source)
        _coconut_case_match_check_5 = False  # type: _coconut.bool  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #236 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #236 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #236 (line in Coconut source)
            _coconut_match_set_name_committed = _coconut.unmatched  #236 (line in Coconut source)
            after = _coconut.unmatched  #236 (line in Coconut source)
            end = _coconut.unmatched  #236 (line in Coconut source)
            committed = _coconut.unmatched  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, _Good):  #236 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_case_match_to_5 if _coconut_type(_coconut_case_match_to_5) is _Good and _coconut.len(_coconut_case_match_to_5) == 4 else _coconut_match_data_fields(_coconut_case_match_to_5, _Good, '_Good', 4)  #236 (line in Coconut source)
            if _coconut_match_temp_9 is not None:  #236 (line in Coconut source)
                _coconut_match_set_name_after = _coconut_match_temp_9[1]  #236 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_9[2]  #236 (line in Coconut source)
                _coconut_match_set_name_committed = _coconut_match_temp_9[3]  #236 (line in Coconut source)
                _coconut_case_match_check_5 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_5:  #236 (line in Coconut source)
            after = _coconut_match_set_name_after  #236 (line in Coconut source)
            end = _coconut_match_set_name_end  #236 (line in Coconut source)
            committed = _coconut_match_set_name_committed  #236 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #236 (line in Coconut source)
            return _Good(values, after, end, committed)  #237 (line in Coconut source)
        if _coconut_case_match_check_5 is False:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                bad = _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #238 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_5, _Good)  #238 (line in Coconut source)
            bad = _coconut_case_match_to_5  #238 (line in Coconut source)
            return bad  #239 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(repeated, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result, "T": lambda: T, "_coconut_typevar_A_8": lambda: _coconut_typevar_A_8})  #226 (line in Coconut source)


    return Parse(repeated)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many)  #221 (line in Coconut source)


if TYPE_CHECKING:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    def _again(p: Parse[T.Any], s: str, result: _Result[T.Any]) -> _coconut.typing.Optional[_Result[T.Any]]:  #244 (line in Coconut source)
        """p after a result of it, or None if that's the last one: before p fails, or its failure if that's committed."""  #244 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #244 (line in Coconut source)
            if _coconut.isinstance(result, _Bad) or _coconut.isinstance(result, _Good):  #244 (line in Coconut source)
                pass  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(result)  #244 (line in Coconut source)
        if _coconut.isinstance(result, _Bad):  #247 (line in Coconut source)
            return None  #247 (line in Coconut source)
        if _coconut.isinstance(result, _Good):  #248 (line in Coconut source)
            gs = result.state  #248 (line in Coconut source)
            pos = result.pos  #248 (line in Coconut source)
            committed = result.committed  #248 (line in Coconut source)
            _coconut_case_match_to_6 = p.run(gs, s, pos)  #249 (line in Coconut source)
            _coconut_case_match_check_6 = False  # type: _coconut.bool  #250 (line in Coconut source)
            if TYPE_CHECKING:  #250 (line in Coconut source)
                _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #250 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_6, _Bad):  #250 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_case_match_to_6, _Bad, '_Bad', 3)  #250 (line in Coconut source)
                if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[2] is False):  #250 (line in Coconut source)
                    _coconut_case_match_check_6 = True  #250 (line in Coconut source)
            if _coconut_case_match_check_6 is True:  #250 (line in Coconut source)
                return None  #250 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #251 (line in Coconut source)
            _coconut_case_result_0 = _coconut_case_match_to_6  #251 (line in Coconut source)
            return _committing(committed, _coconut_case_result_0)  #251 (line in Coconut source)


        raise _coconut.NotImplementedError  #244 (line in Coconut source)
else:  #244 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('3 p, s, result', {"p": 'Parse[T.Any]', "s": 'str', "result": '_Result[T.Any]', "return": '_coconut.typing.Optional[_Result[T.Any]]'})  #244 (line in Coconut source)
    def _again(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #244 (line in Coconut source)
        """p after a result of it, or None if that's the last one: before p fails, or its failure if that's committed."""  #244 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if not _coconut_match_check_1:  #247 (line in Coconut source)
            if _coconut_match_args_len == 3:  #247 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2]  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Bad):  #247 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Bad and _coconut.len(_coconut_match_temp_11) == 3 else _coconut_match_data_fields(_coconut_match_temp_11, _Bad, '_Bad', 3)  #247 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #247 (line in Coconut source)
                        if not _coconut_match_kwargs:  #247 (line in Coconut source)
                            _coconut_match_check_1 = True  #247 (line in Coconut source)
            if _coconut_match_check_1:  #247 (line in Coconut source)

                return None  #247 (line in Coconut source)

        if not _coconut_match_check_1:  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("p" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #248 (line in Coconut source)
                _coconut_match_set_name_p = _coconut_match_args[0]  #248 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #248 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2]  #248 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _Good):  #248 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is _Good and _coconut.len(_coconut_match_temp_13) == 4 else _coconut_match_data_fields(_coconut_match_temp_13, _Good, '_Good', 4)  #248 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #248 (line in Coconut source)
                        _coconut_match_set_name_gs = _coconut_match_temp_14[1]  #248 (line in Coconut source)
                        _coconut_match_set_name_pos = _coconut_match_temp_14[2]  #248 (line in Coconut source)
                        _coconut_match_set_name_committed = _coconut_match_temp_14[3]  #248 (line in Coconut source)
                        if not _coconut_match_kwargs:  #248 (line in Coconut source)
                            _coconut_match_check_1 = True  #248 (line in Coconut source)
            if _coconut_match_check_1:  #248 (line in Coconut source)
                p = _coconut_match_set_name_p  #248 (line in Coconut source)
                s = _coconut_match_set_name_s  #248 (line in Coconut source)
                gs = _coconut_match_set_name_gs  #248 (line in Coconut source)
                pos = _coconut_match_set_name_pos  #248 (line in Coconut source)
                committed = _coconut_match_set_name_committed  #248 (line in Coconut source)

                _coconut_case_match_to_6 = p.run(gs, s, pos)  #249 (line in Coconut source)
                _coconut_case_match_check_6 = False  # type: _coconut.bool  #250 (line in Coconut source)
                if TYPE_CHECKING:  #250 (line in Coconut source)
                    _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #250 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_6, _Bad):  #250 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_case_match_to_6 if _coconut_type(_coconut_case_match_to_6) is _Bad and _coconut.len(_coconut_case_match_to_6) == 3 else _coconut_match_data_fields(_coconut_case_match_to_6, _Bad, '_Bad', 3)  #250 (line in Coconut source)
                    if (_coconut_match_temp_10 is not None) and (_coconut_match_temp_10[2] is False):  #250 (line in Coconut source)
                        _coconut_case_match_check_6 = True  #250 (line in Coconut source)
                if _coconut_case_match_check_6 is True:  #250 (line in Coconut source)
                    return None  #250 (line in Coconut source)
                if TYPE_CHECKING:  #251 (line in Coconut source)
                    _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #251 (line in Coconut source)
                result = _coconut_case_match_to_6  #251 (line in Coconut source)
                return _coconut_tail_call_of(_committing)(committed, result)  #251 (line in Coconut source)



        if _coconut_match_check_1 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _again', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)




_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #254 (line in Coconut source)

@_coconut_tco  #257 (line in Coconut source)
def many1(p: Parse[_coconut_typevar_A_9]) -> Parse[T.List[_coconut_typevar_A_9]]:  #254 (line in Coconut source)
    """
    many1 :: Parser s a -> Parser s [a]
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(both)(lambda x, xs: [x, *xs], p.adjustErr((_coconut_left_section(_coconut.operator.add, "In a sequence:\n"))), many(p))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(many1)  #254 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #261 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def sepBy1(p: Parse[_coconut_typevar_A_10], sep: Parse[T.Any]) -> Parse[T.List[_coconut_typevar_A_10]]:  #261 (line in Coconut source)
    """
    sepBy1 :: Parser s a -> Parser s sep -> Parser s [a]
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(both)(lambda x, xs: [x, *xs], p, many(then(sep, p)))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy1)  #261 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #271 (line in Coconut source)
def sepBy(p: Parse[_coconut_typevar_A_11], sep: Parse[T.Any]) -> Parse[T.List[_coconut_typevar_A_11]]:  #268 (line in Coconut source)
    """
    sepBy :: Parser s a -> Parser s sep -> Parser s [a]
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(sepBy1(p, sep).onFail)(Parse.__pure__([]))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sepBy)  #268 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #275 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def bracket(opening: Parse[T.Any], closing: Parse[T.Any], p: Parse[_coconut_typevar_A_12]) -> Parse[_coconut_typevar_A_12]:  #275 (line in Coconut source)
    """
    bracket :: Parser s bra -> Parser s ket -> Parser s a -> Parser s a
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(then)(  #279 (line in Coconut source)
        opening.adjustErr((_coconut_left_section(_coconut.operator.add, "Missing opening bracket:\n\t"))),  #280 (line in Coconut source)
        (discard)(p, closing.adjustErr((_coconut_left_section(_coconut.operator.add, "When looking for closing bracket:\n\t")))))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracket)  #275 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #293 (line in Coconut source)
def bracketSep(  #285 (line in Coconut source)
    opening: Parse[T.Any],  #286 (line in Coconut source)
    sep: Parse[T.Any],  #287 (line in Coconut source)
    closing: Parse[T.Any],  #288 (line in Coconut source)
    p: Parse[_coconut_typevar_A_13]  #289 (line in Coconut source)
    ) -> Parse[T.List[_coconut_typevar_A_13]]:  #290 (line in Coconut source)
    """
    bracketSep :: Parser s bra -> Parser s sep -> Parser s ket -> Parser s a -> Parser s [a]
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(then(opening, closing).__fmap__(lambda _: []).onFail)(  #294 (line in Coconut source)
        (discard)  #296 (line in Coconut source)
        (  #294 (line in Coconut source)
        then(opening, sepBy1(p, sep)),  #295 (line in Coconut source)
        closing.adjustErrBad((_coconut_left_section(_coconut.operator.add, "When looking for closing bracket:\n\t")))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bracketSep)  #285 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #300 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #300 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #300 (line in Coconut source)

@_coconut_tco  #308 (line in Coconut source)
def ignoreSep(  #300 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_14, _coconut_typevar_B_7], _coconut_typevar_C_1],  #301 (line in Coconut source)
    p: Parse[_coconut_typevar_A_14],  #302 (line in Coconut source)
    sep: Parse[T.Any],  #303 (line in Coconut source)
    q: Parse[_coconut_typevar_B_7]  #304 (line in Coconut source)
    ) -> Parse[_coconut_typevar_C_1]:  #305 (line in Coconut source)
    """
    ignoreSep :: (a -> b -> c) -> Parse a -> Parse sep -> Parse b -> Parse c
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(both)(func, p, then(sep, q))  #309 (line in Coconut source)


# Characters:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignoreSep)  #300 (line in Coconut source)


def matching(regex: str, expected: str) -> Parse[str]:  #315 (line in Coconut source)
    """What a regular expression matches from here on."""  #316 (line in Coconut source)
    compiled = _re.compile(regex)  #317 (line in Coconut source)

    def matched(gs: GraphvizState, s: str, pos: int) -> _Result[str]:  #319 (line in Coconut source)
        _coconut_case_match_to_7 = compiled.match(s, pos)  #320 (line in Coconut source)
        _coconut_case_match_check_7 = False  # type: _coconut.bool  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #321 (line in Coconut source)
        if _coconut_case_match_to_7 is None:  #321 (line in Coconut source)
            _coconut_case_match_check_7 = True  #321 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #321 (line in Coconut source)
            return _Bad(lambda: f"Expected {expected}", pos, False)  #321 (line in Coconut source)
        if TYPE_CHECKING:  #322 (line in Coconut source)
            found = _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #322 (line in Coconut source)
            assert _coconut_case_match_to_7 is not None  #322 (line in Coconut source)
        found = _coconut_case_match_to_7  #322 (line in Coconut source)
        return _Good(found.group(), gs, found.end(), False)  #322 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(matched, None, lambda: {"GraphvizState": lambda: GraphvizState, "str": lambda: str, "int": lambda: int, "_Result": lambda: _Result})  #319 (line in Coconut source)


    return Parse(matched)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(matching)  #315 (line in Coconut source)


eof: Parse[Unit] = matching(r"\Z", "the end of the input").__fmap__(lambda _: ())  #327 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #327 (line in Coconut source)
anyChar: Parse[str] = matching(r"(?s:.)", "a character")  #328 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #328 (line in Coconut source)


def satisfy(pred: _coconut.typing.Callable[[str], bool]) -> Parse[str]:  #331 (line in Coconut source)
    """
    satisfy :: (Char -> Bool) -> Parse Char
    """  #334 (line in Coconut source)
    return Parse(  #335 (line in Coconut source)
        lambda gs, s, pos: (  #336 (line in Coconut source)
            _Good(s[pos], gs, pos + 1, False)  #337 (line in Coconut source)
            if pos < len(s) and pred(s[pos])  #338 (line in Coconut source)
            else _Bad(lambda: "Not the expected character", pos, False)))  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(satisfy)  #331 (line in Coconut source)


def string(expected: str) -> Parse[Unit]:  #344 (line in Coconut source)
    """
    string :: String -> Parse ()
    -- in upper case or lower case
    """  #348 (line in Coconut source)
    size = len(expected)  #349 (line in Coconut source)
    lower = expected.lower()  #350 (line in Coconut source)
    return Parse(  #351 (line in Coconut source)
        lambda gs, s, pos: (  #352 (line in Coconut source)
            _Good((), gs, pos + size, False)  #353 (line in Coconut source)
            if s[pos:pos + size].lower() == lower  #354 (line in Coconut source)
            else _Bad(lambda: f"Not the expected string: {expected}", pos, False)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(string)  #344 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def character(c: str) -> Parse[str]:  #360 (line in Coconut source)
    """
    character :: Char -> Parse Char
    -- in upper case or lower case
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(string(c).__fmap__)(lambda _: c)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(character)  #360 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def strings(choices: _coconut.typing.Iterable[str]) -> Parse[Unit]:  #368 (line in Coconut source)
    """
    strings :: [String] -> Parse ()
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(oneOf)(map(string, choices))  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strings)  #368 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def noneOf(chars: str) -> Parse[str]:  #375 (line in Coconut source)
    """
    noneOf :: [Char] -> Parse Char
    """  #378 (line in Coconut source)
    return _coconut_tail_call_of(satisfy)(lambda c: c not in chars)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(noneOf)  #375 (line in Coconut source)


_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #385 (line in Coconut source)
def stringRep(x: _coconut_typevar_A_15, name: str) -> Parse[_coconut_typevar_A_15]:  #382 (line in Coconut source)
    """
    stringRep :: a -> String -> Parse a
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(string(name).__fmap__)(lambda _: x)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringRep)  #382 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def stringReps(x: _coconut_typevar_A_16, names: _coconut.typing.Iterable[str]) -> Parse[_coconut_typevar_A_16]:  #389 (line in Coconut source)
    """
    stringReps :: a -> [String] -> Parse a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(strings(names).__fmap__)(lambda _: x)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringReps)  #389 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #396 (line in Coconut source)

@_coconut_tco  #400 (line in Coconut source)
def stringParse(choices: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Parse[_coconut_typevar_A_17]])]) -> Parse[_coconut_typevar_A_17]:  #396 (line in Coconut source)
    """
    stringParse :: [(String, Parse a)] -> Parse a
    -- the parser for the longest of the names that works
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(oneOf)(  #401 (line in Coconut source)
        (then(string(name), p) for name, p in sorted(choices, key=_coconut.operator.itemgetter((0)), reverse=True)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringParse)  #396 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #406 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def stringValue(choices: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, _coconut_typevar_A_18])]) -> Parse[_coconut_typevar_A_18]:  #406 (line in Coconut source)
    """
    stringValue :: [(String, a)] -> Parse a
    """  #409 (line in Coconut source)
    values = {name.lower(): x for name, x in choices}  #410 (line in Coconut source)
    names = (  #411 (line in Coconut source)
        "|".join(  #415 (line in Coconut source)
        (map)(_re.escape,  #414 (line in Coconut source)
        (sorted)(values, reverse=True))))  #413 (line in Coconut source)
    return _coconut_tail_call_of(matching(f"(?i:{names})", " or ".join(sorted(values))).__fmap__)(  #417 (line in Coconut source)
        lambda name: values[name.lower()])  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stringValue)  #406 (line in Coconut source)


whitespace: Parse[Unit] = matching(r"\s*", "whitespace").__fmap__(lambda _: ())  #422 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)
whitespace1: Parse[Unit] = matching(r"\s+", "whitespace").__fmap__(lambda _: ())  #423 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #423 (line in Coconut source)
newline: Parse[Unit] = matching(r"\r\n|\n|\r", "a new line").__fmap__(lambda _: ())  #424 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #424 (line in Coconut source)
newline_: Parse[Unit] = matching(r"(\s*[\r\n])*", "new lines").__fmap__(lambda _: ())  #425 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #425 (line in Coconut source)
consumeLine: Parse[str] = matching(r"[^\r\n]*", "a line")  #426 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)
quoteChar = '"'  #427 (line in Coconut source)
parseComma: Parse[str] = character(",")  #428 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #428 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #431 (line in Coconut source)

@_coconut_tco  #434 (line in Coconut source)
def parseAndSpace(p: Parse[_coconut_typevar_A_19]) -> Parse[_coconut_typevar_A_19]:  #431 (line in Coconut source)
    """
    parseAndSpace :: Parse a -> Parse a
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of((discard))(p, whitespace)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAndSpace)  #431 (line in Coconut source)


_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #438 (line in Coconut source)

@_coconut_tco  #441 (line in Coconut source)
def wrapWhitespace(p: Parse[_coconut_typevar_A_20]) -> Parse[_coconut_typevar_A_20]:  #438 (line in Coconut source)
    """
    wrapWhitespace :: Parse a -> Parse a
    """  #441 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(whitespace, whitespace, p)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(wrapWhitespace)  #438 (line in Coconut source)


parseEq: Parse[str] = wrapWhitespace(character("="))  #445 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #445 (line in Coconut source)


_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #448 (line in Coconut source)

@_coconut_tco  #451 (line in Coconut source)
def quotedParse(p: Parse[_coconut_typevar_A_21]) -> Parse[_coconut_typevar_A_21]:  #448 (line in Coconut source)
    """
    quotedParse :: Parse a -> Parse a
    """  #451 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(character(quoteChar), character(quoteChar), p)  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(quotedParse)  #448 (line in Coconut source)


_coconut_typevar_A_22 = _coconut.typing.TypeVar("_coconut_typevar_A_22", infer_variance=True)  #455 (line in Coconut source)

@_coconut_tco  #458 (line in Coconut source)
def optionalQuoted(p: Parse[_coconut_typevar_A_22]) -> Parse[_coconut_typevar_A_22]:  #455 (line in Coconut source)
    """
    optionalQuoted :: Parse a -> Parse a
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(quotedParse(p).onFail)(p)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalQuoted)  #455 (line in Coconut source)


@_coconut_tco  #462 (line in Coconut source)
def optionalQuotedString(s: str) -> Parse[Unit]:  #462 (line in Coconut source)
    return _coconut_tail_call_of(optionalQuoted)(string(s))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(optionalQuotedString)  #462 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def orQuote(p: Parse[str]) -> Parse[str]:  #465 (line in Coconut source)
    """
    orQuote :: Parse Char -> Parse Char
    -- p, or an escaped quote
    """  #469 (line in Coconut source)
    return _coconut_tail_call_of(stringRep(quoteChar, '\\"').onFail)(p)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(orQuote)  #465 (line in Coconut source)


_coconut_typevar_A_23 = _coconut.typing.TypeVar("_coconut_typevar_A_23", infer_variance=True)  #473 (line in Coconut source)

@_coconut_tco  #473 (line in Coconut source)
def parseAngled(p: Parse[_coconut_typevar_A_23]) -> Parse[_coconut_typevar_A_23]:  #473 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(character("<"), character(">"), p)  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseAngled)  #473 (line in Coconut source)


_coconut_typevar_A_24 = _coconut.typing.TypeVar("_coconut_typevar_A_24", infer_variance=True)  #476 (line in Coconut source)

@_coconut_tco  #476 (line in Coconut source)
def parseBraced(p: Parse[_coconut_typevar_A_24]) -> Parse[_coconut_typevar_A_24]:  #476 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(character("{"), character("}"), p)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseBraced)  #476 (line in Coconut source)


_coconut_typevar_A_25 = _coconut.typing.TypeVar("_coconut_typevar_A_25", infer_variance=True)  #479 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def tryParseList_(p: Parse[T.List[_coconut_typevar_A_25]]) -> Parse[T.List[_coconut_typevar_A_25]]:  #479 (line in Coconut source)
    """
    tryParseList' :: Parse [a] -> Parse [a]
    """  #482 (line in Coconut source)
    return _coconut_tail_call_of(p.onFail)(Parse.__pure__([]))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryParseList_)  #479 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def tryParseList(tp: T.Any) -> Parse[T.List[T.Any]]:  #486 (line in Coconut source)
    """
    tryParseList :: ParseDot a => Parse [a]
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(tryParseList_)(parseList(tp))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tryParseList)  #486 (line in Coconut source)


_coconut_typevar_A_26 = _coconut.typing.TypeVar("_coconut_typevar_A_26", infer_variance=True)  #493 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #493 (line in Coconut source)

@_coconut_tco  #496 (line in Coconut source)
def commaSep_(p: Parse[_coconut_typevar_A_26], q: Parse[_coconut_typevar_B_8]) -> Parse[(_coconut.typing.Tuple[_coconut_typevar_A_26, _coconut_typevar_B_8])]:  #493 (line in Coconut source)
    """
    commaSep' :: Parse a -> Parse b -> Parse (a, b)
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(ignoreSep)(lambda x, y: (x, y), p, wrapWhitespace(parseComma), q)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSep_)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def commaSep(tp1: T.Any, tp2: T.Any) -> Parse[(_coconut.typing.Tuple[T.Any, T.Any])]:  #500 (line in Coconut source)
    """
    commaSep :: (ParseDot a, ParseDot b) => Parse (a, b)
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(commaSep_)(parse(tp1), parse(tp2))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSep)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def commaSepUnqt(tp1: T.Any, tp2: T.Any) -> Parse[(_coconut.typing.Tuple[T.Any, T.Any])]:  #507 (line in Coconut source)
    """
    commaSepUnqt :: (ParseDot a, ParseDot b) => Parse (a, b)
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(commaSep_)(parseUnqt(tp1), parseUnqt(tp2))  #511 (line in Coconut source)


# Text:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(commaSepUnqt)  #507 (line in Coconut source)


_MANTISSA = r"(?:\d+\.\d*|\.\d+)"  #516 (line in Coconut source)
_EXPONENT = r"[eE](?:\+|-)?\d+"  #517 (line in Coconut source)

stringBlock: Parse[str] = matching(f"[{NAME_START}][{NAME_REST}]*", "a name")  #519 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #519 (line in Coconut source)


@_coconut_tco  #522 (line in Coconut source)
def numString(quoted: bool) -> Parse[str]:  #522 (line in Coconut source)
    """
    numString :: Bool -> Parse Text
    -- as it's written, while Haskell's makes 1.50 into 1.5
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(matching(  #527 (line in Coconut source)
        f"-?(?:{_MANTISSA}|\\d+(?={_EXPONENT}))(?:{_EXPONENT})?"  #528 (line in Coconut source)
        if quoted  #529 (line in Coconut source)
        else f"-?{_MANTISSA}",  #530 (line in Coconut source)
        "a floating point number"  #531 (line in Coconut source)
        ).onFail)(matching(r"-?\d+(?![.eE\d])", "an integer"))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(numString)  #522 (line in Coconut source)


quotelessString: Parse[str] = numString(False).onFail(stringBlock)  #535 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #535 (line in Coconut source)


@memoize(None)  #538 (line in Coconut source)
@_coconut_lazy_annotated  #539 (line in Coconut source)
def _escaped_text(  #539 (line in Coconut source)
    empty: bool,  #540 (line in Coconut source)
    chars: str,  #541 (line in Coconut source)
    bounds: str) -> (  #542 (line in Coconut source)
    _coconut.typing.Tuple[Parse[str], _re.Pattern[str]]):  #543 (line in Coconut source)
    escapable = _re.escape('"\\' + chars)  #544 (line in Coconut source)
    return (  #545 (line in Coconut source)
        matching(  #546 (line in Coconut source)
            f"(?:\\\\[{escapable}]?|[^{escapable}{_re.escape(bounds)}])" + "+*"[empty],  #547 (line in Coconut source)
            "some text"),  #548 (line in Coconut source)
        _re.compile(f"\\\\([{escapable}])"))  #550 (line in Coconut source)



@_coconut_tco  #554 (line in Coconut source)
def parseEscaped(empty: bool, chars: str, bounds: str) -> Parse[str]:  #554 (line in Coconut source)
    """
    parseEscaped :: Bool -> [Char] -> [Char] -> Parse Text
    -- text (which can be empty) up to a quote or one of these characters,
    --  the first of which can have a backslash before them instead
    """  #559 (line in Coconut source)
    escaped, escapes = _escaped_text(empty, chars, bounds)  #560 (line in Coconut source)
    return _coconut_tail_call_of(escaped.__fmap__)(_coconut_partial(escapes.sub, r"\1"))  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseEscaped)  #554 (line in Coconut source)


quotedString: Parse[str] = parseEscaped(True, "", "")  #564 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #564 (line in Coconut source)


# Numbers:


@_coconut_tco  #570 (line in Coconut source)
def _signed(regex: str, expected: str) -> Parse[str]:  #570 (line in Coconut source)
    return _coconut_tail_call_of(matching)("-?" + regex, expected)  #570 (line in Coconut source)


#: digits that aren't the beginning of a floating point number
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #570 (line in Coconut source)


_DIGITS = r"\d+(?![.eE\d])"  #574 (line in Coconut source)

parseInt: Parse[int] = matching(_DIGITS, "digits").__fmap__(int)  #576 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #576 (line in Coconut source)
parseSignedInt: Parse[int] = _signed(_DIGITS, "digits").__fmap__(int)  #577 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #577 (line in Coconut source)


@_coconut_tco  #580 (line in Coconut source)
def parseStrictFloat(quoted: bool) -> Parse[float]:  #580 (line in Coconut source)
    """
    parseStrictFloat :: Bool -> Parse Double
    -- a number with a decimal point or, if it's quoted, an exponent
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(_signed(  #585 (line in Coconut source)
        f"(?:{_MANTISSA}(?:{_EXPONENT})?|\\d+{_EXPONENT})" if quoted else _MANTISSA,  #586 (line in Coconut source)
        "a floating point number"  #587 (line in Coconut source)
        ).__fmap__)(float)  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseStrictFloat)  #580 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def parseSignedFloat(quoted: bool) -> Parse[float]:  #591 (line in Coconut source)
    """
    parseSignedFloat :: Bool -> Parse Double
    """  #594 (line in Coconut source)
    return _coconut_tail_call_of(parseStrictFloat(quoted).onFail)(parseSignedInt.__fmap__(float))  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseSignedFloat)  #591 (line in Coconut source)


onlyBool: Parse[bool] = stringValue([("true", True), ("false", False)])  #598 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #598 (line in Coconut source)


# The class:


@_coconut_tco  #604 (line in Coconut source)
def _parser_of(name: str, tp: T.Any) -> Maybe[Parse[T.Any]]:  #604 (line in Coconut source)
    """The parser that a type defines with this name, if it does."""  #605 (line in Coconut source)
    _coconut_where_origin_0, _coconut_where_args_0 = type_parts(tp)  #609 (line in Coconut source)


    if (defines)(_coconut_where_origin_0, name):  #607 (line in Coconut source)
        return _coconut_tail_call_of(Just)(method(_coconut_where_origin_0, name)(*_coconut_where_args_0))  #607 (line in Coconut source)
    return _coconut_tail_call_of(Nothing)()  #607 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parser_of)  #604 (line in Coconut source)


_coconut_typevar_A_27 = _coconut.typing.TypeVar("_coconut_typevar_A_27", infer_variance=True)  #612 (line in Coconut source)

@_coconut_tco  #616 (line in Coconut source)
def parseUnqt(tp: TypeForm[_coconut_typevar_A_27]) -> Parse[_coconut_typevar_A_27]:  #612 (line in Coconut source)
    """
    parseUnqt :: ParseDot a => Parse a
    -- what's inside of quotes
    """  #616 (line in Coconut source)
    _coconut_case_match_to_8 = _parser_of("__parseUnqt__", tp)  #617 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #618 (line in Coconut source)
    if TYPE_CHECKING:  #618 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #618 (line in Coconut source)
        p = _coconut.unmatched  #618 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #618 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #618 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_15[0]  #618 (line in Coconut source)
            _coconut_case_match_check_8 = True  #618 (line in Coconut source)
    if _coconut_case_match_check_8:  #618 (line in Coconut source)
        p = _coconut_match_set_name_p  #618 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #618 (line in Coconut source)
        return p  #618 (line in Coconut source)
    return _coconut_tail_call_of(_unquoted)(*type_parts(tp))  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUnqt)  #612 (line in Coconut source)


_coconut_typevar_A_28 = _coconut.typing.TypeVar("_coconut_typevar_A_28", infer_variance=True)  #622 (line in Coconut source)

@_coconut_tco  #625 (line in Coconut source)
def parse(tp: TypeForm[_coconut_typevar_A_28]) -> Parse[_coconut_typevar_A_28]:  #622 (line in Coconut source)
    """
    parse :: ParseDot a => Parse a
    """  #625 (line in Coconut source)
    _coconut_case_match_to_9 = _parser_of("__parse__", tp)  #626 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #627 (line in Coconut source)
    if TYPE_CHECKING:  #627 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #627 (line in Coconut source)
        p = _coconut.unmatched  #627 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #627 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #627 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #627 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_16[0]  #627 (line in Coconut source)
            _coconut_case_match_check_9 = True  #627 (line in Coconut source)
    if _coconut_case_match_check_9:  #627 (line in Coconut source)
        p = _coconut_match_set_name_p  #627 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #627 (line in Coconut source)
        return p  #627 (line in Coconut source)
    return _coconut_tail_call_of(_quoted)(*type_parts(tp))  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #622 (line in Coconut source)


_coconut_typevar_A_29 = _coconut.typing.TypeVar("_coconut_typevar_A_29", infer_variance=True)  #631 (line in Coconut source)

@_coconut_tco  #634 (line in Coconut source)
def parseUnqtList(tp: TypeForm[_coconut_typevar_A_29]) -> Parse[T.List[_coconut_typevar_A_29]]:  #631 (line in Coconut source)
    """
    parseUnqtList :: ParseDot a => Parse [a]
    """  #634 (line in Coconut source)
    _coconut_case_match_to_10 = _parser_of("__parseUnqtList__", tp)  #635 (line in Coconut source)
    _coconut_case_match_check_10 = False  # type: _coconut.bool  #636 (line in Coconut source)
    if TYPE_CHECKING:  #636 (line in Coconut source)
        _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #636 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #636 (line in Coconut source)
        p = _coconut.unmatched  #636 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_10, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #636 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_10, Just, 'Just', 1)  # type: _coconut_matched_fields  #636 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #636 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_17[0]  #636 (line in Coconut source)
            _coconut_case_match_check_10 = True  #636 (line in Coconut source)
    if _coconut_case_match_check_10:  #636 (line in Coconut source)
        p = _coconut_match_set_name_p  #636 (line in Coconut source)
    if _coconut_case_match_check_10 is True:  #636 (line in Coconut source)
        return p  #636 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #637 (line in Coconut source)
        if TYPE_CHECKING:  #637 (line in Coconut source)
            _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #637 (line in Coconut source)
        _coconut_case_match_check_10 = True  #637 (line in Coconut source)
        if _coconut_case_match_check_10 and not (tp is float):  #637 (line in Coconut source)
            _coconut_case_match_check_10 = False  #637 (line in Coconut source)

        if _coconut_case_match_check_10 is True:  #637 (line in Coconut source)
            if TYPE_CHECKING:  #637 (line in Coconut source)
                assert tp is float  #637 (line in Coconut source)
            return _coconut_tail_call_of(sepBy1)(parseUnqt(tp), character(":"))  #637 (line in Coconut source)
    return _coconut_tail_call_of(bracketSep)(  #639 (line in Coconut source)
        parseAndSpace(character("[")),  #640 (line in Coconut source)
        wrapWhitespace(parseComma).onFail(whitespace1),  #641 (line in Coconut source)
        then(whitespace, character("]")),  #642 (line in Coconut source)
        parseUnqt(tp))  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseUnqtList)  #631 (line in Coconut source)


_coconut_typevar_A_30 = _coconut.typing.TypeVar("_coconut_typevar_A_30", infer_variance=True)  #647 (line in Coconut source)

@_coconut_tco  #650 (line in Coconut source)
def parseList(tp: TypeForm[_coconut_typevar_A_30]) -> Parse[T.List[_coconut_typevar_A_30]]:  #647 (line in Coconut source)
    """
    parseList :: ParseDot a => Parse [a]
    """  #650 (line in Coconut source)
    _coconut_case_match_to_11 = _parser_of("__parseList__", tp)  #651 (line in Coconut source)
    _coconut_case_match_check_11 = False  # type: _coconut.bool  #652 (line in Coconut source)
    if TYPE_CHECKING:  #652 (line in Coconut source)
        _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #652 (line in Coconut source)
        _coconut_match_set_name_p = _coconut.unmatched  #652 (line in Coconut source)
        p = _coconut.unmatched  #652 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_11, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #652 (line in Coconut source)
        _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_11, Just, 'Just', 1)  # type: _coconut_matched_fields  #652 (line in Coconut source)
        if _coconut_match_temp_18 is not None:  #652 (line in Coconut source)
            _coconut_match_set_name_p = _coconut_match_temp_18[0]  #652 (line in Coconut source)
            _coconut_case_match_check_11 = True  #652 (line in Coconut source)
    if _coconut_case_match_check_11:  #652 (line in Coconut source)
        p = _coconut_match_set_name_p  #652 (line in Coconut source)
    if _coconut_case_match_check_11 is True:  #652 (line in Coconut source)
        return p  #652 (line in Coconut source)
    if _coconut_case_match_check_11 is False:  #653 (line in Coconut source)
        if TYPE_CHECKING:  #653 (line in Coconut source)
            _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #653 (line in Coconut source)
        _coconut_case_match_check_11 = True  #653 (line in Coconut source)
        if _coconut_case_match_check_11 and not (tp is float):  #653 (line in Coconut source)
            _coconut_case_match_check_11 = False  #653 (line in Coconut source)

        if _coconut_case_match_check_11 is True:  #653 (line in Coconut source)
            if TYPE_CHECKING:  #653 (line in Coconut source)
                assert tp is float  #653 (line in Coconut source)
            return _coconut_tail_call_of(quotedParse(parseUnqtList(tp)).onFail)(parse(tp).__fmap__(lambda x: [x,]))  #654 (line in Coconut source)
    return _coconut_tail_call_of(quotedParse)(parseUnqtList(tp))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseList)  #647 (line in Coconut source)


def _is_list(origin: T.Any) -> bool:  #658 (line in Coconut source)
    return (_coconut.isinstance)(origin, type) and issubclass(origin, T.Sequence)  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_list)  #658 (line in Coconut source)


if TYPE_CHECKING:  #662 (line in Coconut source)
    @_coconut_tco  #662 (line in Coconut source)
    def _unquoted(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Parse[T.Any]:  #662 (line in Coconut source)
        """parseUnqt, for Python's own types."""  #662 (line in Coconut source)

        _coconut_case_item_0 = origin  #665 (line in Coconut source)
        if _coconut.bool():  #665 (line in Coconut source)
            return onlyBool.onFail(parseSignedInt.__fmap__((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #665 (line in Coconut source)
        _coconut_case_item_1 = origin  #666 (line in Coconut source)
        if _coconut.bool():  #666 (line in Coconut source)
            return parseSignedInt  #666 (line in Coconut source)
        _coconut_case_item_2 = origin  #667 (line in Coconut source)
        if _coconut.bool():  #667 (line in Coconut source)
            return parseSignedFloat(True)  #667 (line in Coconut source)
        _coconut_case_item_3 = origin  #668 (line in Coconut source)
        if _coconut.bool():  #668 (line in Coconut source)
            return quotedString  #668 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #669 (line in Coconut source)
        _coconut_case_item_4 = args  #669 (line in Coconut source)
        if _coconut.bool():  #669 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #669 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) >= 1  #669 (line in Coconut source)
            _coconut_case_origin_0 = origin  #669 (line in Coconut source)
            tp = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #669 (line in Coconut source)
            if _is_list(_coconut_case_origin_0):  #669 (line in Coconut source)
                return parseUnqtList(tp)  #669 (line in Coconut source)
        return noInstance("ParseDot", origin)  #670 (line in Coconut source)


else:  #662 (line in Coconut source)
    @_coconut_tco  #662 (line in Coconut source)
    @_coconut_match_params('2 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Parse[T.Any]'})  #662 (line in Coconut source)
    def _unquoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #662 (line in Coconut source)
        """parseUnqt, for Python's own types."""  #662 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #662 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #662 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #662 (line in Coconut source)
        if not _coconut_match_check_2:  #665 (line in Coconut source)
            if _coconut_match_args_len == 2:  #665 (line in Coconut source)
                if _coconut_match_args[0] == bool:  #665 (line in Coconut source)
                    if not _coconut_match_kwargs:  #665 (line in Coconut source)
                        _coconut_match_check_2 = True  #665 (line in Coconut source)
            if _coconut_match_check_2:  #665 (line in Coconut source)

                return _coconut_tail_call_of(onlyBool.onFail)(parseSignedInt.__fmap__((_coconut_complex_partial(_coconut.operator.ne, {1: 0}, 2, ()))))  #665 (line in Coconut source)

        if not _coconut_match_check_2:  #666 (line in Coconut source)
            if _coconut_match_args_len == 2:  #666 (line in Coconut source)
                if _coconut_match_args[0] == int:  #666 (line in Coconut source)
                    if not _coconut_match_kwargs:  #666 (line in Coconut source)
                        _coconut_match_check_2 = True  #666 (line in Coconut source)
            if _coconut_match_check_2:  #666 (line in Coconut source)

                return parseSignedInt  #666 (line in Coconut source)

        if not _coconut_match_check_2:  #667 (line in Coconut source)
            if _coconut_match_args_len == 2:  #667 (line in Coconut source)
                if _coconut_match_args[0] == float:  #667 (line in Coconut source)
                    if not _coconut_match_kwargs:  #667 (line in Coconut source)
                        _coconut_match_check_2 = True  #667 (line in Coconut source)
            if _coconut_match_check_2:  #667 (line in Coconut source)

                return _coconut_tail_call_of(parseSignedFloat)(True)  #667 (line in Coconut source)

        if not _coconut_match_check_2:  #668 (line in Coconut source)
            if _coconut_match_args_len == 2:  #668 (line in Coconut source)
                if _coconut_match_args[0] == str:  #668 (line in Coconut source)
                    if not _coconut_match_kwargs:  #668 (line in Coconut source)
                        _coconut_match_check_2 = True  #668 (line in Coconut source)
            if _coconut_match_check_2:  #668 (line in Coconut source)

                return quotedString  #668 (line in Coconut source)

        if not _coconut_match_check_2:  #669 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #669 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #669 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #669 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut.list(_coconut_match_args[1]) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #669 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_19) >= 1:  #669 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_19[0]  #669 (line in Coconut source)
                        if not _coconut_match_kwargs:  #669 (line in Coconut source)
                            _coconut_match_check_2 = True  #669 (line in Coconut source)
            if _coconut_match_check_2:  #669 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #669 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #669 (line in Coconut source)
                if _is_list(origin):  #669 (line in Coconut source)
                    if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #669 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (tp, *_) if _is_list(origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #669 (line in Coconut source)

                    return _coconut_tail_call_of(parseUnqtList)(tp)  #669 (line in Coconut source)
                else:  #669 (line in Coconut source)
                    _coconut_match_check_2 = False  #669 (line in Coconut source)

        if not _coconut_match_check_2:  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #670 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_args[0]  #670 (line in Coconut source)
                if not _coconut_match_kwargs:  #670 (line in Coconut source)
                    _coconut_match_check_2 = True  #670 (line in Coconut source)
            if _coconut_match_check_2:  #670 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #670 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("ParseDot", origin)  #670 (line in Coconut source)



        if _coconut_match_check_2 is False:  #662 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unquoted', _coconut_match_args, _coconut_match_kwargs)  #662 (line in Coconut source)




if TYPE_CHECKING:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    def _quoted(origin: T.Any, args: T.Tuple[T.Any, ...]) -> Parse[T.Any]:  #673 (line in Coconut source)
        """parse, for Python's own types and those with only __parseUnqt__."""  #673 (line in Coconut source)

        _coconut_case_item_5 = origin  #676 (line in Coconut source)
        if _coconut.bool():  #676 (line in Coconut source)
            return quotedParse(parseSignedFloat(True)).onFail(  #676 (line in Coconut source)
                parseSignedFloat(False))  #677 (line in Coconut source)
        _coconut_case_item_6 = origin  #679 (line in Coconut source)
        if _coconut.bool():  #679 (line in Coconut source)
            return quotelessString.onFail(quotedParse(quotedString))  #679 (line in Coconut source)
        _coconut_case_origin_1 = origin  #680 (line in Coconut source)
        if (defines)(_coconut_case_origin_1, "__parseUnqt__"):  #680 (line in Coconut source)
            return optionalQuoted(method(_coconut_case_origin_1, "__parseUnqt__")(*args))  #681 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #682 (line in Coconut source)
        _coconut_case_item_7 = args  #682 (line in Coconut source)
        if _coconut.bool():  #682 (line in Coconut source)
            _coconut_case_origin_2 = _coconut_sentinel  #682 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #682 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) >= 1  #682 (line in Coconut source)
            tp = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #682 (line in Coconut source)
            if _is_list(_coconut_case_origin_2):  #682 (line in Coconut source)
                return parseList(tp)  #682 (line in Coconut source)
        _coconut_case_origin_3 = _coconut_case_args_0 = _coconut_sentinel  #683 (line in Coconut source)
        return optionalQuoted(_unquoted(_coconut_case_origin_3, _coconut_case_args_0))  #683 (line in Coconut source)


else:  #673 (line in Coconut source)
    @_coconut_tco  #673 (line in Coconut source)
    @_coconut_match_params('0 origin, args', {"origin": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "return": 'Parse[T.Any]'})  #673 (line in Coconut source)
    def _quoted(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #673 (line in Coconut source)
        """parse, for Python's own types and those with only __parseUnqt__."""  #673 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #673 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #673 (line in Coconut source)

        _coconut_match_iterators_0 = _coconut_match_iterators()  #673 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #673 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #673 (line in Coconut source)
        if not _coconut_match_check_3:  #676 (line in Coconut source)
            if _coconut_match_args_len == 2:  #676 (line in Coconut source)
                if _coconut_match_args[0] == float:  #676 (line in Coconut source)
                    if not _coconut_match_kwargs:  #676 (line in Coconut source)
                        _coconut_match_check_3 = True  #676 (line in Coconut source)
            if _coconut_match_check_3:  #676 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #676 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #676 (line in Coconut source)

                return _coconut_tail_call_of(quotedParse(parseSignedFloat(True)).onFail)(  #676 (line in Coconut source)
                    parseSignedFloat(False))  #677 (line in Coconut source)

        if not _coconut_match_check_3:  #679 (line in Coconut source)
            if _coconut_match_args_len == 2:  #679 (line in Coconut source)
                if _coconut_match_args[0] == str:  #679 (line in Coconut source)
                    if not _coconut_match_kwargs:  #679 (line in Coconut source)
                        _coconut_match_check_3 = True  #679 (line in Coconut source)
            if _coconut_match_check_3:  #679 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #679 (line in Coconut source)
                    _coconut_match_iterators_0.clear()  #679 (line in Coconut source)

                return _coconut_tail_call_of(quotelessString.onFail)(quotedParse(quotedString))  #679 (line in Coconut source)

        if not _coconut_match_check_3:  #680 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #680 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #680 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #680 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #680 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_20  #680 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_21  #680 (line in Coconut source)
                if not _coconut_match_kwargs:  #680 (line in Coconut source)
                    _coconut_match_check_3 = True  #680 (line in Coconut source)
            if _coconut_match_check_3:  #680 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #680 (line in Coconut source)
                args = _coconut_match_set_name_args  #680 (line in Coconut source)
                if (defines)(origin, "__parseUnqt__"):  #680 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #680 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #680 (line in Coconut source)

                    return _coconut_tail_call_of(optionalQuoted)(method(origin, "__parseUnqt__")(*args))  #681 (line in Coconut source)
                else:  #680 (line in Coconut source)
                    _coconut_match_check_3 = False  #680 (line in Coconut source)

        if not _coconut_match_check_3:  #682 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #682 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("origin" not in _coconut_match_kwargs):  #682 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_type(_coconut_match_args[1]) in _coconut_iterable_types or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Iterable) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)):  #682 (line in Coconut source)
                    _coconut_match_set_name_origin = _coconut_match_args[0]  #682 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut.list(_coconut_match_iterators_0.take(_coconut.iter(_coconut_match_args[1]), _coconut_match_args[1])) if TYPE_CHECKING or _coconut_type(_coconut_match_args[1]) is not _coconut.list else _coconut_match_args[1]  #682 (line in Coconut source)
                    if _coconut.len(_coconut_match_temp_22) >= 1:  #682 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_22[0]  #682 (line in Coconut source)
                        if not _coconut_match_kwargs:  #682 (line in Coconut source)
                            _coconut_match_check_3 = True  #682 (line in Coconut source)
            if _coconut_match_check_3:  #682 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #682 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #682 (line in Coconut source)
                if _is_list(origin):  #682 (line in Coconut source)
                    if _coconut_match_iterators_0 and not TYPE_CHECKING:  #682 (line in Coconut source)
                        _coconut_match_iterators_0.clear()  #682 (line in Coconut source)
                    if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list)) and (not _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) or _coconut.isinstance(_coconut_match_args[1], _coconut.str_like_types))):  #682 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(origin, (tp, *_) if _is_list(origin))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #682 (line in Coconut source)

                    return _coconut_tail_call_of(parseList)(tp)  #682 (line in Coconut source)
                else:  #682 (line in Coconut source)
                    _coconut_match_check_3 = False  #682 (line in Coconut source)

        if not _coconut_match_check_3:  #683 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #683 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("origin" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #683 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("origin")  #683 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #683 (line in Coconut source)
                _coconut_match_set_name_origin = _coconut_match_temp_23  #683 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_24  #683 (line in Coconut source)
                if not _coconut_match_kwargs:  #683 (line in Coconut source)
                    _coconut_match_check_3 = True  #683 (line in Coconut source)
            if _coconut_match_check_3:  #683 (line in Coconut source)
                origin = _coconut_match_set_name_origin  #683 (line in Coconut source)
                args = _coconut_match_set_name_args  #683 (line in Coconut source)
                if _coconut_match_iterators_0 and not TYPE_CHECKING:  #683 (line in Coconut source)
                    args, = _coconut_match_iterators_0.finish((0,), args)  #683 (line in Coconut source)

                return _coconut_tail_call_of(optionalQuoted)(_unquoted(origin, args))  #683 (line in Coconut source)



        if _coconut_match_check_3 is False:  #673 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _quoted', _coconut_match_args, _coconut_match_kwargs)  #673 (line in Coconut source)




@instance(Version)  #686 (line in Coconut source)
class _ParseVersion():  #687 (line in Coconut source)
    @staticmethod  #688 (line in Coconut source)
    @_coconut_tco  #689 (line in Coconut source)
    def __parseUnqt__() -> Parse[Version]:  #689 (line in Coconut source)
        return _coconut_tail_call_of(matching(r"\d+(?:\.\d+)*", "a version").__fmap__)(_version)  #690 (line in Coconut source)


    @staticmethod  #692 (line in Coconut source)
    @_coconut_tco  #693 (line in Coconut source)
    def __parse__() -> Parse[Version]:  #693 (line in Coconut source)
        return _coconut_tail_call_of(quotedParse(parseUnqt(Version)).onFail)(  #694 (line in Coconut source)
            matching(r"\d+(?:\.\d+)?", "a version").__fmap__(_version))  #695 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #694 (line in Coconut source)

@_coconut_tco  #699 (line in Coconut source)
def _version(s: str) -> Version:  #699 (line in Coconut source)
    return _coconut_tail_call_of(Version)([int(part) for part in s.split(".")], [])  #699 (line in Coconut source)


# Color schemes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_version)  #699 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def parseColorScheme(sets: bool) -> Parse[ColorScheme]:  #705 (line in Coconut source)
    """
    parseColorScheme :: Bool -> Parse ColorScheme
    -- a scheme, which can also be what names of colors are in from then on
    """  #709 (line in Coconut source)
    _coconut_where_scheme_0 = stringValue([("X11", X11()), ("svg", SVG())]).onFail(  #715 (line in Coconut source)
        parseUnqt(BScheme).__fmap__(Brewer))  #716 (line in Coconut source)


    if sets:  #712 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_scheme_0.__bind__)(lambda found: setColorScheme(found).__fmap__(lambda _: found))  #711 (line in Coconut source)
    return _coconut_where_scheme_0  #712 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseColorScheme)  #705 (line in Coconut source)


@instance(ColorScheme)  #720 (line in Coconut source)
class _ParseColorScheme():  #721 (line in Coconut source)
    @staticmethod  #722 (line in Coconut source)
    @_coconut_tco  #723 (line in Coconut source)
    def __parseUnqt__() -> Parse[ColorScheme]:  #723 (line in Coconut source)
        return _coconut_tail_call_of(parseColorScheme)(True)  #723 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #723 (line in Coconut source)

@instance(BScheme)  #726 (line in Coconut source)
class _ParseBrewerScheme():  #727 (line in Coconut source)
    @staticmethod  #728 (line in Coconut source)
    @_coconut_tco  #729 (line in Coconut source)
    def __parseUnqt__() -> Parse[BScheme]:  #729 (line in Coconut source)
        return _coconut_tail_call_of(both)(  #729 (line in Coconut source)
            BScheme, parseUnqt(BrewerName), parseInt)  #730 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #729 (line in Coconut source)

@instance(BrewerName)  #734 (line in Coconut source)
class _ParseBrewerName():  #735 (line in Coconut source)
    @staticmethod  #736 (line in Coconut source)
    @_coconut_tco  #737 (line in Coconut source)
    def __parseUnqt__() -> Parse[BrewerName]:  #737 (line in Coconut source)
        return _coconut_tail_call_of(stringValue)(  #738 (line in Coconut source)
            [(con.__name__.lower(), con()) for con in constructors_of(BrewerName)])  #739 (line in Coconut source)


    # Running parsers:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #738 (line in Coconut source)

@_coconut_tco  #746 (line in Coconut source)
def parseLiberally(gs: GraphvizState) -> GraphvizState:  #746 (line in Coconut source)
    """
    parseLiberally :: GraphvizState -> GraphvizState
    -- attributes whose values can't be parsed become UnknownAttributes
    """  #750 (line in Coconut source)
    return _coconut_tail_call_of(gs._replace)(parseStrictly=False)  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLiberally)  #746 (line in Coconut source)


_coconut_typevar_A_31 = _coconut.typing.TypeVar("_coconut_typevar_A_31", infer_variance=True)  #754 (line in Coconut source)

def runParserWith(  #754 (line in Coconut source)
    func: _coconut.typing.Callable[[GraphvizState], GraphvizState],  #755 (line in Coconut source)
    p: Parse[_coconut_typevar_A_31],  #756 (line in Coconut source)
    s: str) -> (  #757 (line in Coconut source)
    _coconut.typing.Tuple[Either[str, _coconut_typevar_A_31], str]):  #758 (line in Coconut source)
    """
    runParserWith :: (GraphvizState -> GraphvizState) -> Parse a -> Text -> (Either String a, Text)
    """  #761 (line in Coconut source)
    _coconut_case_match_to_12 = ((asActionOf)(p, _done)).run(func(initialState), s, 0)  # type: ignore  #762 (line in Coconut source)
    _coconut_case_match_check_12 = False  # type: _coconut.bool  #763 (line in Coconut source)
    if TYPE_CHECKING:  #763 (line in Coconut source)
        _coconut_case_match_to_12_orig = _coconut_case_match_to_12  #763 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #763 (line in Coconut source)
        _coconut_match_set_name_pos = _coconut.unmatched  #763 (line in Coconut source)
        x = _coconut.unmatched  #763 (line in Coconut source)
        pos = _coconut.unmatched  #763 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_12, _Good):  #763 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_case_match_to_12 if _coconut_type(_coconut_case_match_to_12) is _Good and _coconut.len(_coconut_case_match_to_12) == 4 else _coconut_match_data_fields(_coconut_case_match_to_12, _Good, '_Good', 4)  #763 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #763 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_25[0]  #763 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut_match_temp_25[2]  #763 (line in Coconut source)
            _coconut_case_match_check_12 = True  #763 (line in Coconut source)
    if _coconut_case_match_check_12:  #763 (line in Coconut source)
        x = _coconut_match_set_name_x  #763 (line in Coconut source)
        pos = _coconut_match_set_name_pos  #763 (line in Coconut source)
    if _coconut_case_match_check_12 is True:  #763 (line in Coconut source)
        return (T.cast(T.Any, Right(x)), s[pos:])  #763 (line in Coconut source)
    if _coconut_case_match_check_12 is False:  #764 (line in Coconut source)
        if TYPE_CHECKING:  #764 (line in Coconut source)
            _coconut_case_match_to_12 = _coconut_case_match_to_12_orig  #764 (line in Coconut source)
            _coconut_match_set_name_message = _coconut.unmatched  #764 (line in Coconut source)
            _coconut_match_set_name_pos = _coconut.unmatched  #764 (line in Coconut source)
            message = _coconut.unmatched  #764 (line in Coconut source)
            pos = _coconut.unmatched  #764 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_12, _Bad):  #764 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_case_match_to_12 if _coconut_type(_coconut_case_match_to_12) is _Bad and _coconut.len(_coconut_case_match_to_12) == 3 else _coconut_match_data_fields(_coconut_case_match_to_12, _Bad, '_Bad', 3)  #764 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #764 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_26[0]  #764 (line in Coconut source)
                _coconut_match_set_name_pos = _coconut_match_temp_26[1]  #764 (line in Coconut source)
                _coconut_case_match_check_12 = True  #764 (line in Coconut source)
        if _coconut_case_match_check_12:  #764 (line in Coconut source)
            message = _coconut_match_set_name_message  #764 (line in Coconut source)
            pos = _coconut_match_set_name_pos  #764 (line in Coconut source)
        if _coconut_case_match_check_12 is True:  #764 (line in Coconut source)
            return (Left(message()), s[pos:])  #764 (line in Coconut source)


    raise _coconut_MatchError('match (p `asActionOf` _done).run(func(initialState), s, 0):  # type: ignore', _coconut_case_match_to_12)  # type: ignore  #762 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParserWith)  #754 (line in Coconut source)


_coconut_typevar_A_32 = _coconut.typing.TypeVar("_coconut_typevar_A_32", infer_variance=True)  #767 (line in Coconut source)

@_coconut_tco  #771 (line in Coconut source)
def runParser(p: Parse[_coconut_typevar_A_32], s: str) -> (_coconut.typing.Tuple[Either[str, _coconut_typevar_A_32], str]):  #767 (line in Coconut source)
    """
    runParser :: Parse a -> Text -> (Either String a, Text)
    -- the result, and the rest of the text
    """  #771 (line in Coconut source)
    return _coconut_tail_call_of(runParserWith)(ident, p, s)  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser)  #767 (line in Coconut source)


_coconut_typevar_A_33 = _coconut.typing.TypeVar("_coconut_typevar_A_33", infer_variance=True)  #775 (line in Coconut source)

@_coconut_tco  #779 (line in Coconut source)
def runParser_(p: Parse[_coconut_typevar_A_33], s: str) -> _coconut_typevar_A_33:  #775 (line in Coconut source)
    """
    runParser' :: Parse a -> Text -> a
    -- raises NotDotCode unless p can parse all of the text
    """  #779 (line in Coconut source)
    return _coconut_tail_call_of((checkValidParseWithRest))(runParser((discard)(p, then(whitespace, eof)), s))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runParser_)  #775 (line in Coconut source)


_coconut_typevar_A_34 = _coconut.typing.TypeVar("_coconut_typevar_A_34", infer_variance=True)  #783 (line in Coconut source)

def parseIt(tp: TypeForm[_coconut_typevar_A_34], s: str) -> (_coconut.typing.Tuple[_coconut_typevar_A_34, str]):  #783 (line in Coconut source)
    """
    parseIt :: ParseDot a => Text -> (a, Text)
    """  #786 (line in Coconut source)
    _coconut_where_result_0, _coconut_where_rest_0 = runParser(parse(tp), s)  #788 (line in Coconut source)


    return (checkValidParse(_coconut_where_result_0), _coconut_where_rest_0)  #787 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIt)  #783 (line in Coconut source)


_coconut_typevar_A_35 = _coconut.typing.TypeVar("_coconut_typevar_A_35", infer_variance=True)  #791 (line in Coconut source)

@_coconut_tco  #795 (line in Coconut source)
def parseIt_(tp: TypeForm[_coconut_typevar_A_35], s: str) -> _coconut_typevar_A_35:  #791 (line in Coconut source)
    """
    parseIt' :: ParseDot a => Text -> a
    -- parses all of the text
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(runParser_)(parse(tp), s)  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseIt_)  #791 (line in Coconut source)


if TYPE_CHECKING:  #799 (line in Coconut source)
    _coconut_typevar_A_36 = _coconut.typing.TypeVar("_coconut_typevar_A_36", infer_variance=True)  #799 (line in Coconut source)
    def checkValidParse(result: Either[str, _coconut_typevar_A_36]) -> _coconut_typevar_A_36:  #799 (line in Coconut source)
        """
    checkValidParse :: Either String a -> a
    """  #799 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #799 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #799 (line in Coconut source)
                pass  #799 (line in Coconut source)
            else:  #799 (line in Coconut source)
                _coconut.match_must_be_total(result)  #799 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #804 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #805 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #804 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #804 (line in Coconut source)
            return x  #804 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #805 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #805 (line in Coconut source)
            raise NotDotCode(err)  #806 (line in Coconut source)


        raise _coconut.NotImplementedError  #799 (line in Coconut source)
else:  #799 (line in Coconut source)
    @_coconut_match_params('1 result')  #799 (line in Coconut source)
    def checkValidParse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #799 (line in Coconut source)
        """
    checkValidParse :: Either String a -> a
    """  #799 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #799 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #799 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #799 (line in Coconut source)
        if not _coconut_match_check_4:  #804 (line in Coconut source)
            if _coconut_match_args_len == 1:  #804 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #804 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #804 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_27, Right, 'Right', 1)  # type: _coconut_matched_fields  #804 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #804 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28[0]  #804 (line in Coconut source)
                        if not _coconut_match_kwargs:  #804 (line in Coconut source)
                            _coconut_match_check_4 = True  #804 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #804 (line in Coconut source)
                        _coconut_match_check_4 = None  #804 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Right, 'Right', 1, ())  #804 (line in Coconut source)
            if _coconut_match_check_4:  #804 (line in Coconut source)
                x = _coconut_match_set_name_x  #804 (line in Coconut source)

                return x  #804 (line in Coconut source)

        if not _coconut_match_check_4:  #805 (line in Coconut source)
            if _coconut_match_args_len == 1:  #805 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0]  #805 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_29, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #805 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_29, Left, 'Left', 1)  # type: _coconut_matched_fields  #805 (line in Coconut source)
                    if _coconut_match_temp_30 is not None:  #805 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_30[0]  #805 (line in Coconut source)
                        if not _coconut_match_kwargs:  #805 (line in Coconut source)
                            _coconut_match_check_4 = True  #805 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #805 (line in Coconut source)
                        _coconut_match_check_4 = None  #805 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_29, Left, 'Left', 1, ())  #805 (line in Coconut source)
            if _coconut_match_check_4:  #805 (line in Coconut source)
                err = _coconut_match_set_name_err  #805 (line in Coconut source)

                raise NotDotCode(err)  #806 (line in Coconut source)



        if not _coconut_match_check_4:  #799 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def checkValidParse[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_0)  #799 (line in Coconut source)




_coconut_typevar_A_37 = _coconut.typing.TypeVar("_coconut_typevar_A_37", infer_variance=True)  #809 (line in Coconut source)

def checkValidParseWithRest(result: (_coconut.typing.Tuple[Either[str, _coconut_typevar_A_37], str])) -> _coconut_typevar_A_37:  #809 (line in Coconut source)
    """
    checkValidParseWithRest :: (Either String a, Text) -> a
    """  #812 (line in Coconut source)
    _coconut_case_match_to_13 = result  #813 (line in Coconut source)
    _coconut_case_match_check_13 = False  # type: _coconut.bool  #814 (line in Coconut source)
    if not TYPE_CHECKING:  #814 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_13) if (_coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_13, "ndim", 1) != 0)) else -1  #814 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #814 (line in Coconut source)
        if TYPE_CHECKING:  #814 (line in Coconut source)
            _coconut_case_match_to_13_orig = _coconut_case_match_to_13  #814 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_13,)))  #814 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #814 (line in Coconut source)
            x = _coconut.unmatched  #814 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_13) == 2):  #814 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_case_match_to_13[0]  #814 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_31, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #814 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_31, Right, 'Right', 1)  # type: _coconut_matched_fields  #814 (line in Coconut source)
                if _coconut_match_temp_32 is not None:  #814 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_32[0]  #814 (line in Coconut source)
                    _coconut_case_match_check_13 = True  #814 (line in Coconut source)
        if _coconut_case_match_check_13:  #814 (line in Coconut source)
            x = _coconut_match_set_name_x  #814 (line in Coconut source)
        if _coconut_case_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_13, _coconut.str_like_types)):  #814 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Right(x), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #814 (line in Coconut source)
    if _coconut_case_match_check_13 is True:  #814 (line in Coconut source)
        return x  #815 (line in Coconut source)
    if _coconut_case_match_check_13 is False:  #816 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #816 (line in Coconut source)
            if TYPE_CHECKING:  #816 (line in Coconut source)
                _coconut_case_match_to_13 = _coconut_case_match_to_13_orig  #816 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_13,)))  #816 (line in Coconut source)
                _coconut_match_set_name_err = _coconut.unmatched  #816 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #816 (line in Coconut source)
                err = _coconut.unmatched  #816 (line in Coconut source)
                rest = _coconut.unmatched  #816 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_13) == 2):  #816 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_case_match_to_13[0]  #816 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_13[1]  #816 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #816 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Left, 'Left', 1)  # type: _coconut_matched_fields  #816 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #816 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_34[0]  #816 (line in Coconut source)
                        _coconut_case_match_check_13 = True  #816 (line in Coconut source)
            if _coconut_case_match_check_13:  #816 (line in Coconut source)
                err = _coconut_match_set_name_err  #816 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #816 (line in Coconut source)
            if _coconut_case_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_13, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_13, _coconut.str_like_types)):  #816 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Left(err), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #816 (line in Coconut source)
        if _coconut_case_match_check_13 is True:  #816 (line in Coconut source)
            raise NotDotCode(f"{err}\n\nRemaining input:\n\t{rest!r}")  #817 (line in Coconut source)


    if _coconut_case_match_check_13 is False:  #813 (line in Coconut source)
        if TYPE_CHECKING:  #813 (line in Coconut source)
            _coconut_case_match_to_13 = _coconut_case_match_to_13_orig  #813 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) and _coconut.len(_coconut_case_match_to_13) == 2:  #813 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_13[0]  #813 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #813 (line in Coconut source)
                    _coconut.match_already_handled()  #813 (line in Coconut source)
                else:  #813 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #813 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #813 (line in Coconut source)
            else:  #813 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_13, _coconut_case_match_to_13 if not _coconut.isinstance(_coconut_case_match_to_13, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #813 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_13)  #813 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(checkValidParseWithRest)  #809 (line in Coconut source)


__all__ = [  #820 (line in Coconut source)
    "Parse",  #821 (line in Coconut source)
    "failBad",  #822 (line in Coconut source)
    "commit",  #823 (line in Coconut source)
    "then",  #824 (line in Coconut source)
    "discard",  #825 (line in Coconut source)
    "both",  #826 (line in Coconut source)
    "oneOf",  #827 (line in Coconut source)
    "optional",  #828 (line in Coconut source)
    "many",  #829 (line in Coconut source)
    "many1",  #830 (line in Coconut source)
    "sepBy1",  #831 (line in Coconut source)
    "sepBy",  #832 (line in Coconut source)
    "bracket",  #833 (line in Coconut source)
    "bracketSep",  #834 (line in Coconut source)
    "ignoreSep",  #835 (line in Coconut source)
    "matching",  #836 (line in Coconut source)
    "eof",  #837 (line in Coconut source)
    "anyChar",  #838 (line in Coconut source)
    "satisfy",  #839 (line in Coconut source)
    "string",  #840 (line in Coconut source)
    "character",  #841 (line in Coconut source)
    "strings",  #842 (line in Coconut source)
    "noneOf",  #843 (line in Coconut source)
    "stringRep",  #844 (line in Coconut source)
    "stringReps",  #845 (line in Coconut source)
    "stringParse",  #846 (line in Coconut source)
    "stringValue",  #847 (line in Coconut source)
    "whitespace",  #848 (line in Coconut source)
    "whitespace1",  #849 (line in Coconut source)
    "newline",  #850 (line in Coconut source)
    "newline_",  #851 (line in Coconut source)
    "consumeLine",  #852 (line in Coconut source)
    "quoteChar",  #853 (line in Coconut source)
    "parseComma",  #854 (line in Coconut source)
    "parseAndSpace",  #855 (line in Coconut source)
    "wrapWhitespace",  #856 (line in Coconut source)
    "parseEq",  #857 (line in Coconut source)
    "quotedParse",  #858 (line in Coconut source)
    "optionalQuoted",  #859 (line in Coconut source)
    "optionalQuotedString",  #860 (line in Coconut source)
    "orQuote",  #861 (line in Coconut source)
    "parseAngled",  #862 (line in Coconut source)
    "parseBraced",  #863 (line in Coconut source)
    "tryParseList_",  #864 (line in Coconut source)
    "tryParseList",  #865 (line in Coconut source)
    "commaSep_",  #866 (line in Coconut source)
    "commaSep",  #867 (line in Coconut source)
    "commaSepUnqt",  #868 (line in Coconut source)
    "stringBlock",  #869 (line in Coconut source)
    "numString",  #870 (line in Coconut source)
    "quotelessString",  #871 (line in Coconut source)
    "parseEscaped",  #872 (line in Coconut source)
    "quotedString",  #873 (line in Coconut source)
    "parseInt",  #874 (line in Coconut source)
    "parseSignedInt",  #875 (line in Coconut source)
    "parseStrictFloat",  #876 (line in Coconut source)
    "parseSignedFloat",  #877 (line in Coconut source)
    "onlyBool",  #878 (line in Coconut source)
    "parseUnqt",  #879 (line in Coconut source)
    "parse",  #880 (line in Coconut source)
    "parseUnqtList",  #881 (line in Coconut source)
    "parseList",  #882 (line in Coconut source)
    "parseColorScheme",  #883 (line in Coconut source)
    "parseLiberally",  #884 (line in Coconut source)
    "runParserWith",  #885 (line in Coconut source)
    "runParser",  #886 (line in Coconut source)
    "runParser_",  #887 (line in Coconut source)
    "parseIt",  #888 (line in Coconut source)
    "parseIt_",  #889 (line in Coconut source)
    "checkValidParse",  #890 (line in Coconut source)
    "checkValidParseWithRest"]  #891 (line in Coconut source)
