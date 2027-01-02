#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x47f440e5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Data/SBV/Solver/Encode.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.SBV.Solver.Encode: what symbolic values are for the search: a condition is a literal, a word
its bits (from the lowest), and a number a sum of Simplex's variables. Operations
become clauses, by Tseitin's transformation.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
from fractions import Fraction  #8 (line in Coconut source)
from math import gcd  #9 (line in Coconut source)
from math import lcm  #9 (line in Coconut source)

from prelude.Data.SBV.Core.Data import asArray  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import BINDERS  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import choose  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import construct  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import FALSE  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import inOrder  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import literalOf  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import make  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import sameAs  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import SBV  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import substitute  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import TRUE  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Data import variable  #11 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import symbolicKind  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import sizeOf  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import constructors  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import isRecursive  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KADT  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KArray  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBool  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KBounded  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KChar  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import Kind  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KReal  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KSet  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KTuple  #26 (line in Coconut source)
from prelude.Data.SBV.Core.Kind import KUnbounded  #26 (line in Coconut source)
from prelude.Data.SBV.Solver.Search import Arithmetic  #42 (line in Coconut source)
from prelude.Data.SBV.Solver.Search import Undecided  #42 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import exact  #43 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Linear  #43 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import near  #43 (line in Coconut source)
from prelude.Data.SBV.Solver.Simplex import Near  #43 (line in Coconut source)


#: a word, from its lowest bit
if TYPE_CHECKING:  #47 (line in Coconut source)
    Word = _coconut.TypeAliasType("Word", 'T.List[int]')  # type: _coconut.typing.TypeAlias  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    Word = _coconut_type_alias('Word', 'T.List[int]', _coconut.globals())  #47 (line in Coconut source)



#: a sum of variables with factors, and a number
class Sum(_coconut.NamedTuple("Sum", [("parts", 'Linear'), ("constant", 'T.Any')])):  #51 (line in Coconut source)
    """A number."""  #52 (line in Coconut source)


    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ('parts', 'constant')  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        parts: Linear  #51 (line in Coconut source)
        constant: T.Any  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (parts, constant,) = _coconut.data_field_getters(2)  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('parts', 'constant'))  #51 (line in Coconut source)

class Parts(_coconut.NamedTuple("Parts", [("tag", 'T.Any'), ("fields", '_coconut.typing.Sequence[T.Any]')])):  #55 (line in Coconut source)
    """A tuple, or a value of a data type: the number of its constructor, and each one's fields."""  #56 (line in Coconut source)


    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('tag', 'fields')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        tag: T.Any  #55 (line in Coconut source)
        fields: _coconut.typing.Sequence[T.Any]  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tag, fields,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tag', 'fields'))  #55 (line in Coconut source)

class Opaque(_coconut.NamedTuple("Opaque", [("node", 'SBV[T.Any]')])):  #59 (line in Coconut source)
    """An array, about which only what's read from it is known."""  #60 (line in Coconut source)


    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ('node',)  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        node: SBV[T.Any]  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (node,) = _coconut.data_field_getters(1)  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('node',))  #59 (line in Coconut source)

class Applied(_coconut.NamedTuple("Applied", [("args", '_coconut.typing.Sequence[T.Any]'), ("result", 'T.Any'), ("node", 'SBV[T.Any]')])):  #63 (line in Coconut source)
    """What a function gives for some arguments."""  #64 (line in Coconut source)


    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('args', 'result', 'node')  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        args: _coconut.typing.Sequence[T.Any]  #63 (line in Coconut source)
        result: T.Any  #63 (line in Coconut source)
        node: SBV[T.Any]  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (args, result, node,) = _coconut.data_field_getters(3)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('args', 'result', 'node'))  #63 (line in Coconut source)

class Quantified(_coconut.NamedTuple("Quantified", [("holds", 'int'), ("variables", 'T.Tuple[SBV[T.Any], ...]'), ("body", 'SBV[T.Any]')])):  #67 (line in Coconut source)
    """A literal that means that something is true of everything."""  #68 (line in Coconut source)


    #: how many bits a character has
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('holds', 'variables', 'body')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        holds: int  #67 (line in Coconut source)
        variables: T.Tuple[SBV[T.Any], ...]  #67 (line in Coconut source)
        body: SBV[T.Any]  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (holds, variables, body,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('holds', 'variables', 'body'))  #67 (line in Coconut source)

_CHAR = 21  #72 (line in Coconut source)


class Encoder():  #75 (line in Coconut source)
    """
    Encodes values for a search, each one once. With a width, whole numbers only have that many
    bits, so that they can be multiplied with each other, but then not finding any doesn't mean
    that there aren't any.
    """  #80 (line in Coconut source)

    def __init__(self, width: _coconut.typing.Optional[int]=None) -> None:  #82 (line in Coconut source)
        self.search = Arithmetic()  # NOQA (initialization)  #83 (line in Coconut source)
        self.width = width  # NOQA (initialization)  #84 (line in Coconut source)
        self.known: T.Dict[SBV[T.Any], T.Any] = {}  # NOQA (initialization)  #85 (line in Coconut source)
        self.gates: T.Dict[T.Any, int] = {}  # NOQA (initialization)  #86 (line in Coconut source)
        self.sums: T.Dict[T.Any, int] = {}  # NOQA (initialization)  #87 (line in Coconut source)
        #: for literals that say whether an odd number of others are true, which those are
        self.parities: T.Dict[int, T.FrozenSet[int]] = {}  # NOQA (initialization)  #89 (line in Coconut source)
        self.products: T.Dict[T.Any, T.Any] = {}  # NOQA (initialization)  #90 (line in Coconut source)
        self.factors: T.List[(_coconut.typing.Tuple[Sum, Sum, Sum])] = []  # NOQA (initialization)  #91 (line in Coconut source)
        self.indicators: T.Dict[int, int] = {}  # NOQA (initialization)  #92 (line in Coconut source)
        #: where functions and arrays have been looked at
        self.applied: T.Dict[T.Any, T.List[Applied]] = {}  # NOQA (initialization)  #94 (line in Coconut source)
        self.keys: T.Dict[Kind, T.List[SBV[T.Any]]] = {}  # NOQA (initialization)  #95 (line in Coconut source)
        #: for each kind of keys, one that nobody has looked at, and how many it isn't
        self.elsewhere: T.Dict[Kind, SBV[T.Any]] = {}  # NOQA (initialization)  #97 (line in Coconut source)
        self.apart: T.Dict[Kind, int] = {}  # NOQA (initialization)  #98 (line in Coconut source)
        self.equalities: T.List[(_coconut.typing.Tuple[int, SBV[T.Any], SBV[T.Any]])] = []  # NOQA (initialization)  #99 (line in Coconut source)
        self.quantified: T.List[Quantified] = []  # NOQA (initialization)  #100 (line in Coconut source)
        self.matched: T.Set[T.Any] = set()  # NOQA (initialization)  #101 (line in Coconut source)
        #: whether something only has some of its properties, so that a solution has to be checked
        self.inexact = False  # NOQA (initialization)  #103 (line in Coconut source)

    # Literals:


    def both(self, x: int, y: int) -> int:  #107 (line in Coconut source)
        """The literal that two others are both true."""  #108 (line in Coconut source)
        if x == -1 or y == -1 or x == -y:  #109 (line in Coconut source)
            return -1  #110 (line in Coconut source)
        if x == 1 or x == y:  #111 (line in Coconut source)
            return y  #112 (line in Coconut source)
        if y == 1:  #113 (line in Coconut source)
            return x  #114 (line in Coconut source)
        key = ("and", min(x, y), max(x, y))  #115 (line in Coconut source)
        if key not in self.gates:  #116 (line in Coconut source)
            new = self.search.literal()  #117 (line in Coconut source)
            self.gates[key] = new  # NOQA (a cache)  #118 (line in Coconut source)
            self.search.clause([-new, x])  #119 (line in Coconut source)
            self.search.clause([-new, y])  #120 (line in Coconut source)
            self.search.clause([new, -x, -y])  #121 (line in Coconut source)
        return self.gates[key]  #122 (line in Coconut source)


    def either(self, x: int, y: int) -> int:  #124 (line in Coconut source)
        return -self.both(-x, -y)  #124 (line in Coconut source)


    def differ(self, x: int, y: int) -> int:  #126 (line in Coconut source)
        """Whether one of two literals is true, but not both."""  #127 (line in Coconut source)
        if abs(x) == 1:  #128 (line in Coconut source)
            return -y if x == 1 else y  #129 (line in Coconut source)
        if abs(y) == 1:  #130 (line in Coconut source)
            return -x if y == 1 else x  #131 (line in Coconut source)
        if abs(x) == abs(y):  #132 (line in Coconut source)
            return -1 if x == y else 1  #133 (line in Coconut source)
        a, b = sorted((abs(x), abs(y)))  #134 (line in Coconut source)
        parts = self.parity(a) ^ self.parity(b)  #135 (line in Coconut source)
        if len(parts) < 2:  #136 (line in Coconut source)
            # the same as one of the parts, or as nothing
            only = next(iter(parts), -1)  #138 (line in Coconut source)
            return only if (x > 0) == (y > 0) else -only  #139 (line in Coconut source)
        key = ("xor", parts) if len(parts) <= _MANY else ("xor", a, b)  #140 (line in Coconut source)
        if key not in self.gates:  #141 (line in Coconut source)
            new = self.search.literal()  #142 (line in Coconut source)
            if len(parts) <= _MANY:  #143 (line in Coconut source)
                self.parities[new] = parts  # NOQA (a cache)  #144 (line in Coconut source)
            self.gates[key] = new  # NOQA (a cache)  #145 (line in Coconut source)
            self.search.clause([-new, a, b])  #146 (line in Coconut source)
            self.search.clause([-new, -a, -b])  #147 (line in Coconut source)
            self.search.clause([new, -a, b])  #148 (line in Coconut source)
            self.search.clause([new, a, -b])  #149 (line in Coconut source)
        found = self.gates[key]  #150 (line in Coconut source)
        return found if (x > 0) == (y > 0) else -found  #151 (line in Coconut source)


    def parity(self, x: int) -> T.FrozenSet[int]:  #153 (line in Coconut source)
        """Literals of which an odd number are true exactly if a literal is."""  #154 (line in Coconut source)
        return (frozenset((x,)) if (__coconut_none_coalesce_0__ := self.parities.get(x)) is None else __coconut_none_coalesce_0__)  #155 (line in Coconut source)


    @_coconut_tco  #157 (line in Coconut source)
    def mux(self, test: int, yes: int, no: int) -> int:  #157 (line in Coconut source)
        """One of two literals, by another one."""  #158 (line in Coconut source)
        if test == 1 or yes == no:  #159 (line in Coconut source)
            return yes  #160 (line in Coconut source)
        if test == -1:  #161 (line in Coconut source)
            return no  #162 (line in Coconut source)
        if abs(yes) == 1:  #163 (line in Coconut source)
            if yes == 1:  #164 (line in Coconut source)
                return _coconut_tail_call_of(self.either)(test, no)  #164 (line in Coconut source)
            return _coconut_tail_call_of(self.both)(-test, no)  #164 (line in Coconut source)
        if abs(no) == 1:  #165 (line in Coconut source)
            if no == 1:  #166 (line in Coconut source)
                return _coconut_tail_call_of(self.either)(-test, yes)  #166 (line in Coconut source)
            return _coconut_tail_call_of(self.both)(test, yes)  #166 (line in Coconut source)
        if yes == -no:  #167 (line in Coconut source)
            return -self.differ(test, yes)  #168 (line in Coconut source)
        between = self.parity(abs(yes)) ^ self.parity(abs(no))  #169 (line in Coconut source)
        if len(between) == 1:  #170 (line in Coconut source)
            # it's the second one, except that one part of it changes
            part, = between  #172 (line in Coconut source)
            return _coconut_tail_call_of(self.differ)(  #173 (line in Coconut source)
                no, self.both(test, part if (yes > 0) == (no > 0) else -part))  #174 (line in Coconut source)
        key = ("mux", test, yes, no)  #176 (line in Coconut source)
        if key not in self.gates:  #177 (line in Coconut source)
            new = self.search.literal()  #178 (line in Coconut source)
            self.gates[key] = new  # NOQA (a cache)  #179 (line in Coconut source)
            self.search.clause([-test, -yes, new])  #180 (line in Coconut source)
            self.search.clause([-test, yes, -new])  #181 (line in Coconut source)
            self.search.clause([test, -no, new])  #182 (line in Coconut source)
            self.search.clause([test, no, -new])  #183 (line in Coconut source)
        return self.gates[key]  #184 (line in Coconut source)


    def all_of(self, xs: _coconut.typing.Iterable[int]) -> int:  #186 (line in Coconut source)
        return reduce(self.both, xs, 1)  #186 (line in Coconut source)

    def any_of(self, xs: _coconut.typing.Iterable[int]) -> int:  #187 (line in Coconut source)
        return reduce(self.either, xs, -1)  #187 (line in Coconut source)

    # Words:


    def add(self, xs: Word, ys: Word, carry: int=-1) -> (_coconut.typing.Tuple[Word, int]):  #191 (line in Coconut source)
        """A sum that wraps around, and what's carried out of it."""  #192 (line in Coconut source)

        def step(  #194 (line in Coconut source)
            found: (_coconut.typing.Tuple[T.Tuple[int, ...], int]),  #195 (line in Coconut source)
            pair: (_coconut.typing.Tuple[int, int])) -> (  #196 (line in Coconut source)
            _coconut.typing.Tuple[T.Tuple[int, ...], int]):  #197 (line in Coconut source)
            bits, c = found  #198 (line in Coconut source)
            (x, y) = pair  #199 (line in Coconut source)
            half = self.differ(x, y)  #200 (line in Coconut source)
            return (  #201 (line in Coconut source)
                (*bits, self.differ(half, c)),  #202 (line in Coconut source)
                self.either(self.both(x, y), self.both(half, c)))  #203 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "int": lambda: int})  #194 (line in Coconut source)


        total, last = reduce(step, zip(xs, ys), (T.cast(T.Any, ()), carry))  #206 (line in Coconut source)
        return (list(total), last)  #207 (line in Coconut source)


    def subtract(self, xs: Word, ys: Word) -> Word:  #209 (line in Coconut source)
        return self.add(xs, [-y for y in ys], 1)[0]  #209 (line in Coconut source)


    def less(self, xs: Word, ys: Word, equal: int=-1) -> int:  #211 (line in Coconut source)
        """Whether a word without a sign is less than another one, or if equal is true, the same."""  #212 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_lambda_0 = (lambda lower, _coconut_lambda_arg_1: ([(self.mux(self.differ(x, y), y, lower)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #214 (line in Coconut source)
        else:  #213 (line in Coconut source)
            @_coconut_tco  #213 (line in Coconut source)
            @_coconut_match_params('2 lower, _coconut_match_arg_1')  #213 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
                if TYPE_CHECKING:  #213 (line in Coconut source)
                    _coconut_match_set_name_lower = _coconut.unmatched  #213 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #213 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut.unmatched  #213 (line in Coconut source)
                    lower = _coconut.unmatched  #214 (line in Coconut source)
                    x = _coconut.unmatched  #214 (line in Coconut source)
                    y = _coconut.unmatched  #214 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #213 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #213 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #213 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #213 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("lower" not in _coconut_match_kwargs)):  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                _coconut_match_set_name_lower = _coconut_match_args[0]  #213 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #213 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[0]  #213 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_0[1]  #213 (line in Coconut source)
                if _coconut_match_kwargs:  #213 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (lower, (x, y))', _coconut_match_args, _coconut_match_kwargs)  #213 (line in Coconut source)
                lower = _coconut_match_set_name_lower  #213 (line in Coconut source)
                x = _coconut_match_set_name_x  #213 (line in Coconut source)
                y = _coconut_match_set_name_y  #213 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #213 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (lower, (x, y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
                return _coconut_tail_call_of(self.mux)(self.differ(x, y), y, lower)  #214 (line in Coconut source)

        return reduce(  #213 (line in Coconut source)
            (((lambda lower, _coconut_lambda_arg_1: ([(self.mux(self.differ(x, y), y, lower)) for [x, y] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #214 (line in Coconut source)
            zip(xs, ys),  #215 (line in Coconut source)
            equal)  #216 (line in Coconut source)


    @_coconut_tco  #219 (line in Coconut source)
    def same_bits(self, xs: Word, ys: Word) -> int:  #219 (line in Coconut source)
        return _coconut_tail_call_of(self.all_of)((-self.differ(x, y) for x, y in zip(xs, ys)))  #220 (line in Coconut source)


    def multiply(self, xs: Word, ys: Word) -> Word:  #222 (line in Coconut source)
        """A product that wraps around."""  #223 (line in Coconut source)
        (few, many) = (xs, ys) if _constants(xs) >= _constants(ys) else (ys, xs)  #224 (line in Coconut source)
        size = len(xs)  #225 (line in Coconut source)
        return reduce(  #226 (line in Coconut source)
            lambda total, i: total if few[i] == -1 else self.add(  #227 (line in Coconut source)
                total, [*([-1,] * i), *(self.both(x, few[i]) for x in many[:size - i])]  #228 (line in Coconut source)
            )[0],  #229 (line in Coconut source)
            range(size),  #230 (line in Coconut source)
            [-1,] * size)  #231 (line in Coconut source)


    def divide(self, xs: Word, ys: Word) -> (_coconut.typing.Tuple[Word, Word]):  #234 (line in Coconut source)
        """Division by hand, for words without a sign: the quotient and the remainder."""  #235 (line in Coconut source)
        wide = [*ys, -1]  #236 (line in Coconut source)

        def step(found: (_coconut.typing.Tuple[Word, Word]), x: int) -> (_coconut.typing.Tuple[Word, Word]):  #238 (line in Coconut source)
            quotient, rest = found  #239 (line in Coconut source)
            now = [x, *rest]  #240 (line in Coconut source)
            left, fits = self.add(now, [-y for y in wide], 1)  #241 (line in Coconut source)
            return ([fits, *quotient], [  #242 (line in Coconut source)
                self.mux(fits, a, b) for a, b in zip(left, now)  #243 (line in Coconut source)
                ][:len(ys)])  #244 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(step, None, lambda: {"_coconut": lambda: _coconut, "Word": lambda: Word, "int": lambda: int})  #238 (line in Coconut source)


        return reduce(step, xs[::-1], (T.cast(Word, []), [-1,] * len(xs)))  #246 (line in Coconut source)


    def signed_divide(self, xs: Word, ys: Word) -> (_coconut.typing.Tuple[Word, Word]):  #248 (line in Coconut source)
        """Division that's rounded toward 0."""  #249 (line in Coconut source)
        quotient, rest = self.divide(self.absolute(xs), self.absolute(ys))  #250 (line in Coconut source)
        return (  #251 (line in Coconut source)
            self.negate_if(self.differ(xs[-1], ys[-1]), quotient),  #252 (line in Coconut source)
            self.negate_if(xs[-1], rest))  #253 (line in Coconut source)


    @_coconut_tco  #256 (line in Coconut source)
    def absolute(self, xs: Word) -> Word:  #256 (line in Coconut source)
        return _coconut_tail_call_of(self.negate_if)(xs[-1], xs)  #256 (line in Coconut source)


    def negate_if(self, test: int, xs: Word) -> Word:  #258 (line in Coconut source)
        return self.add([self.differ(test, x) for x in xs], [-1,] * len(xs), test)[0]  #259 (line in Coconut source)


    def shift(self, xs: Word, by: Word, left: bool, fill: int) -> Word:  #261 (line in Coconut source)
        """A shift by any number of bits."""  #262 (line in Coconut source)
        if TYPE_CHECKING:  #263 (line in Coconut source)
            _coconut_lambda_1 = (lambda now, _coconut_lambda_arg_1: ([([  #264 (line in Coconut source)
                    self.mux(bit, a, b) for a, b in zip(_shifted(now, 2**i, left, fill), now)]) for  #265 (line in Coconut source)
                [i, bit] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0]))  #264 (line in Coconut source)
        else:  #263 (line in Coconut source)
            @_coconut_match_params('2 now, _coconut_match_arg_1')  #263 (line in Coconut source)
            def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #263 (line in Coconut source)
                if TYPE_CHECKING:  #263 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut.unmatched  #263 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut.unmatched  #263 (line in Coconut source)
                    _coconut_match_set_name_bit = _coconut.unmatched  #263 (line in Coconut source)
                    now = _coconut.unmatched  #263 (line in Coconut source)
                    i = _coconut.unmatched  #263 (line in Coconut source)
                    bit = _coconut.unmatched  #263 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #263 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #263 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #263 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #263 (line in Coconut source)
                if not (_coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("now" not in _coconut_match_kwargs)):  #263 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (now, (i, bit))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #263 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #263 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (now, (i, bit))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_match_temp_1[0]  #263 (line in Coconut source)
                _coconut_match_set_name_bit = _coconut_match_temp_1[1]  #263 (line in Coconut source)
                if _coconut_match_kwargs:  #263 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def (now, (i, bit))', _coconut_match_args, _coconut_match_kwargs)  #263 (line in Coconut source)
                now = _coconut_match_set_name_now  #263 (line in Coconut source)
                i = _coconut_match_set_name_i  #263 (line in Coconut source)
                bit = _coconut_match_set_name_bit  #263 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #263 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def (now, (i, bit))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)
                return [self.mux(bit, a, b) for a, b in zip(_shifted(now, 2**i, left, fill), now)]  #265 (line in Coconut source)

        return reduce(  #263 (line in Coconut source)
            (((lambda now, _coconut_lambda_arg_1: ([([  #264 (line in Coconut source)
                self.mux(bit, a, b) for a, b in zip(_shifted(now, 2**i, left, fill), now)]) for  #265 (line in Coconut source)
            [i, bit] in ((_coconut_lambda_arg_1,) if _coconut.isinstance(_coconut_lambda_arg_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)),  #264 (line in Coconut source)
            enumerate(by),  #267 (line in Coconut source)
            xs)  #268 (line in Coconut source)

    # Numbers:


    @_coconut_tco  #273 (line in Coconut source)
    def is_at_most(self, x: Sum, limit: T.Any=0, below: bool=False) -> int:  #273 (line in Coconut source)
        """Whether a sum is at most 0, or below it."""  #274 (line in Coconut source)
        if not x.parts:  #275 (line in Coconut source)
            return 1 if (x.constant < limit if below else x.constant <= limit) else -1  #276 (line in Coconut source)
        scale = T.cast(T.Any, Fraction)(  #277 (line in Coconut source)
            lcm(*(c.denominator for c in x.parts.values())), gcd(*(  #278 (line in Coconut source)
                    (c * lcm(*(d.denominator for d in x.parts.values()))).numerator  #280 (line in Coconut source)
                    for c in x.parts.values()))  #281 (line in Coconut source)
            ) * (1 if x.parts[min(x.parts)] > 0 else -1)  #284 (line in Coconut source)
        parts = {v: exact(c * scale) for v, c in x.parts.items()}  #285 (line in Coconut source)
        end = exact((limit - x.constant) * scale)  #286 (line in Coconut source)
        whole = all((self.search.whole[v] for v in parts))  #287 (line in Coconut source)
        var = self.total(parts, whole)  #288 (line in Coconut source)
        # (in a sum of whole numbers, below 3 is at most 2, and at most 5/2 as well)
        if scale > 0:  #295 (line in Coconut source)
            return _coconut_tail_call_of(self.search.at_most)(  #291 (line in Coconut source)
                    var,  #292 (line in Coconut source)
                    near(_floor(end) - (1 if below and end.denominator == 1 else 0)) if whole  #293 (line in Coconut source)
                    else near(end, -1 if below else 0))  #294 (line in Coconut source)
        return -self.search.at_most(  #296 (line in Coconut source)
                var,  #297 (line in Coconut source)
                near(-_floor(-end) - (0 if below and end.denominator == 1 else 1)) if whole  #298 (line in Coconut source)
                else near(end, 0 if below else -1))  #299 (line in Coconut source)


    def total(self, parts: Linear, whole: bool) -> int:  #303 (line in Coconut source)
        """A variable for a sum: the same one for the same sum."""  #304 (line in Coconut source)
        if len(parts) == 1 and next(iter(parts.values())) == 1:  #305 (line in Coconut source)
            return next(iter(parts))  #306 (line in Coconut source)
        key = tuple(sorted(parts.items()))  #307 (line in Coconut source)
        if key not in self.sums:  #308 (line in Coconut source)
            self.sums[key] = self.search.total(parts, whole)  # NOQA (a cache)  #309 (line in Coconut source)
        return self.sums[key]  #310 (line in Coconut source)


    def is_whole(self, x: Sum) -> bool:  #312 (line in Coconut source)
        """Whether a sum is always a whole number."""  #313 (line in Coconut source)
        return _is_whole(x) and all((self.search.whole[v] for v in x.parts))  #314 (line in Coconut source)


    @_coconut_tco  #316 (line in Coconut source)
    def is_zero(self, x: Sum) -> int:  #316 (line in Coconut source)
        return _coconut_tail_call_of(self.both)(self.is_at_most(x), self.is_at_most(_scaled(-1, x)))  #317 (line in Coconut source)


    def new_number(self, whole: bool) -> Sum:  #319 (line in Coconut source)
        return Sum({self.search.number(whole): 1}, 0)  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def indicator(self, literal: int) -> Sum:  #321 (line in Coconut source)
        """1 if a literal is true, and 0 if it isn't."""  #322 (line in Coconut source)
        if abs(literal) == 1:  #323 (line in Coconut source)
            return Sum({}, 1 if literal == 1 else 0)  #324 (line in Coconut source)
        if literal < 0:  #325 (line in Coconut source)
            return _coconut_tail_call_of(_plus)(Sum({}, 1), _scaled(-1, self.indicator(-literal)))  #326 (line in Coconut source)
        if literal not in self.indicators:  #327 (line in Coconut source)
            new = self.search.number(True)  #328 (line in Coconut source)
            self.indicators[literal] = new  # NOQA (a cache)  #329 (line in Coconut source)
            self.search.clause([self.search.at_most(new, near(1)),])  #330 (line in Coconut source)
            self.search.clause([-self.search.at_most(new, near(-1)),])  #331 (line in Coconut source)
            none = self.search.at_most(new, near(0))  #332 (line in Coconut source)
            self.search.clause([none, literal])  #333 (line in Coconut source)
            self.search.clause([-none, -literal])  #334 (line in Coconut source)
        return Sum({self.indicators[literal]: 1}, 0)  #335 (line in Coconut source)


    @_coconut_tco  #337 (line in Coconut source)
    def pick(self, test: int, x: Sum, y: Sum) -> Sum:  #337 (line in Coconut source)
        """One of two numbers, by a literal."""  #338 (line in Coconut source)
        gap = _plus(x, _scaled(-1, y))  #339 (line in Coconut source)
        if not gap.parts:  #340 (line in Coconut source)
            return _coconut_tail_call_of(_plus)(y, _scaled(gap.constant, self.indicator(test)))  #341 (line in Coconut source)
        new = self.new_number(self.is_whole(x) and self.is_whole(y))  #342 (line in Coconut source)
        consume(starmap(_coconut_partial(self.equal_if, new), ((test, x), (-test, y))))  #343 (line in Coconut source)
        return new  #344 (line in Coconut source)


    def equal_if(self, x: Sum, test: int, y: Sum) -> None:  #346 (line in Coconut source)
        gap = _plus(x, _scaled(-1, y))  #347 (line in Coconut source)
        self.search.clause([-test, self.is_at_most(gap)])  #348 (line in Coconut source)
        self.search.clause([-test, self.is_at_most(_scaled(-1, gap))])  #349 (line in Coconut source)


    def require(self, literal: int) -> None:  #351 (line in Coconut source)
        self.search.clause([literal,])  #352 (line in Coconut source)


    @_coconut_tco  #354 (line in Coconut source)
    def product(self, x: Sum, y: Sum) -> Sum:  #354 (line in Coconut source)
        """
        A product. Of two numbers that aren't known, only some things are: its sign, and that
        it's 0 if one of them is.
        """  #358 (line in Coconut source)
        if not x.parts:  #359 (line in Coconut source)
            return _coconut_tail_call_of(_scaled)(x.constant, y)  #360 (line in Coconut source)
        if not y.parts:  #361 (line in Coconut source)
            return _coconut_tail_call_of(_scaled)(y.constant, x)  #362 (line in Coconut source)
        key = frozenset([_sum_key(x), _sum_key(y)])  #363 (line in Coconut source)
        if key not in self.products:  #364 (line in Coconut source)
            self.inexact = True  # NOQA (an encoder is mutable)  #365 (line in Coconut source)
            new = self.new_number(self.is_whole(x) and self.is_whole(y))  #366 (line in Coconut source)
            self.products[key] = new  # NOQA (a cache)  #367 (line in Coconut source)
            self.factors.append((x, y, new))  # NOQA (an encoder's state)  #368 (line in Coconut source)
            negative, zero = (  #369 (line in Coconut source)
                [self.is_at_most(z, below=True) for z in (x, y)],  #370 (line in Coconut source)
                [self.is_zero(z) for z in (x, y)])  #371 (line in Coconut source)
            none = self.any_of(zero)  #373 (line in Coconut source)
            self.require(-self.differ(self.is_zero(new), none))  #374 (line in Coconut source)
            self.search.clause([  #375 (line in Coconut source)
                none,  #376 (line in Coconut source)
                -self.differ(self.is_at_most(new, below=True), self.differ(*negative))])  #377 (line in Coconut source)
            if _sum_key(x) == _sum_key(y):  #379 (line in Coconut source)
                # (a square is at least as far from 0 as a whole number, and above its tangents)
                consume(  #381 (line in Coconut source)
                    (self.require(self.is_at_most(_plus(_scaled(2 * n, x), Sum(  #382 (line in Coconut source)
                        {v: -c for v, c in new.parts.items()}, -n * n))))  #383 (line in Coconut source)
                    for n in (-3, -2, -1, 1, 2, 3)))  #385 (line in Coconut source)
        return self.products[key]  #387 (line in Coconut source)


    def value_of(self, x: Sum) -> Near:  #389 (line in Coconut source)
        """What a sum is in the solution."""  #390 (line in Coconut source)
        return (  #391 (line in Coconut source)
            exact(  #392 (line in Coconut source)
                x.constant  #393 (line in Coconut source)
                + sum((c * self.search.numbers.values[v][0] for v, c in x.parts.items()))),  #394 (line in Coconut source)
            exact(sum((c * self.search.numbers.values[v][1] for v, c in x.parts.items()))))  #396 (line in Coconut source)


    def refine(self) -> bool:  #399 (line in Coconut source)
        """Learn more about the products that the solution has wrong, if there are any."""  #400 (line in Coconut source)
        wrong = [  #401 (line in Coconut source)
            (x, y, z, a, b)  #402 (line in Coconut source)
            for x, y, z in self.factors  #403 (line in Coconut source)
            for a, b, c in ([self.value_of(part)[0] for part in (x, y, z)],)  #404 (line in Coconut source)
            if a * b != c]  #405 (line in Coconut source)
        # (their planes touch the product in one point, and it's known on which side it is)
        consume(starmap(self.learn_product, wrong))  #408 (line in Coconut source)
        return bool(wrong)  #409 (line in Coconut source)


    def learn_product(self, x: Sum, y: Sum, z: Sum, a: T.Any, b: T.Any) -> None:  #411 (line in Coconut source)
        plane = _plus(  #412 (line in Coconut source)
            z, _scaled(-1, _plus(_plus(_scaled(b, x), _scaled(a, y)), Sum({}, -a * b))))  #413 (line in Coconut source)
        below = self.is_at_most(plane)  #415 (line in Coconut source)
        above = self.is_at_most(_scaled(-1, plane))  #416 (line in Coconut source)
        lower = [self.is_at_most(part, n) for part, n in ((x, a), (y, b))]  #417 (line in Coconut source)
        upper = [  #418 (line in Coconut source)
            self.is_at_most(_scaled(-1, part), -n) for part, n in ((x, a), (y, b))]  #419 (line in Coconut source)
        self.search.clause([-lower[0], -lower[1], above])  #421 (line in Coconut source)
        self.search.clause([-upper[0], -upper[1], above])  #422 (line in Coconut source)
        self.search.clause([-lower[0], -upper[1], below])  #423 (line in Coconut source)
        self.search.clause([-upper[0], -lower[1], below])  #424 (line in Coconut source)


    def divide_number(self, x: Sum, by: T.Any) -> (_coconut.typing.Tuple[Sum, Sum]):  #426 (line in Coconut source)
        """Division of a whole number by one that's known, whose remainder isn't negative."""  #427 (line in Coconut source)
        key = ("div", _sum_key(x), by)  #428 (line in Coconut source)
        quotient = (self.new_number(True) if (__coconut_none_coalesce_1__ := self.products.get(key)) is None else __coconut_none_coalesce_1__)  #429 (line in Coconut source)
        rest = _plus(x, _scaled(-by, quotient))  #430 (line in Coconut source)
        if key not in self.products:  #431 (line in Coconut source)
            self.products[key] = quotient  # NOQA (a cache)  #432 (line in Coconut source)
            self.require(self.is_at_most(_scaled(-1, rest)))  #433 (line in Coconut source)
            self.require(self.is_at_most(_plus(rest, Sum({}, -abs(by))), below=True))  #434 (line in Coconut source)
        return (quotient, rest)  #435 (line in Coconut source)


    def number_of(self, bits: Word, signed: bool) -> Sum:  #437 (line in Coconut source)
        """The number that a word is."""  #438 (line in Coconut source)
        return reduce(_plus, [  #439 (line in Coconut source)
            _scaled(  #440 (line in Coconut source)
                -(2**i) if signed and i == len(bits) - 1 else 2**i, self.indicator(bit))  #441 (line in Coconut source)
            for i, bit in enumerate(bits)]  #443 (line in Coconut source)
            , Sum({}, 0))  #444 (line in Coconut source)


    @_coconut_tco  #446 (line in Coconut source)
    def bits_of(self, x: Sum, size: int) -> Word:  #446 (line in Coconut source)
        """The lowest bits of a whole number."""  #447 (line in Coconut source)
        if not x.parts:  #448 (line in Coconut source)
            return _coconut_tail_call_of(_bits_of)(x.constant.numerator, size)  #449 (line in Coconut source)
        key = ("bits", _sum_key(x), size)  #450 (line in Coconut source)
        if key not in self.products:  #451 (line in Coconut source)
            bits = [self.search.literal() for _ in range(size)]  #452 (line in Coconut source)
            self.products[key] = T.cast(T.Any, bits)  # NOQA (a cache)  #453 (line in Coconut source)
            rest = _plus(_plus(x, _scaled(-1, self.number_of(bits, False))), _scaled(  #454 (line in Coconut source)
                -(2**size), self.new_number(True)))  #455 (line in Coconut source)
            self.require(self.is_zero(rest))  #457 (line in Coconut source)
        return T.cast(T.Any, self.products[key])  #458 (line in Coconut source)

    # Whole numbers with few bits:


    def fitting(self, xs: Word) -> Word:  #462 (line in Coconut source)
        """A wider number that has to fit into the width."""  #463 (line in Coconut source)
        width = T.cast(int, self.width)  #464 (line in Coconut source)
        consume((self.require(-self.differ(x, xs[width - 1])) for x in xs[width:]))  #465 (line in Coconut source)
        return xs[:width]  #466 (line in Coconut source)


    def widened(self, xs: Word, size: int) -> Word:  #468 (line in Coconut source)
        return [*xs,  #469 (line in Coconut source)
            *([xs[-1],] * (size - len(xs)))]  #470 (line in Coconut source)

    # Values of any kind:


    if TYPE_CHECKING:  #475 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        def fresh(self, kind: Kind) -> T.Any:  #475 (line in Coconut source)
            """A value that could be anything."""  #475 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #478 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #479 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #480 (line in Coconut source)
            _coconut_case_fields_3 = _coconut_match_fields(None, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #484 (line in Coconut source)
            _coconut_case_fields_4 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #488 (line in Coconut source)
            _coconut_case_fields_5 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #489 (line in Coconut source)
            _coconut_case_fields_6 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #490 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #478 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_0):  #478 (line in Coconut source)
                return self.search.literal()  #478 (line in Coconut source)
            if _coconut.isinstance(kind, KBounded):  #479 (line in Coconut source)
                size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #479 (line in Coconut source)
                return [self.search.literal() for _ in range(size)]  #479 (line in Coconut source)
            _coconut_case_instance_1 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #480 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_1):  #480 (line in Coconut source)
                bits = [self.search.literal() for _ in range(_CHAR)]  #481 (line in Coconut source)
                self.require(self.less(bits, _bits_of(0x110000, _CHAR)))  #482 (line in Coconut source)
                return bits  #483 (line in Coconut source)
            _coconut_case_instance_2 = _coconut.instance_of(KUnbounded, _coconut.typing.cast(KUnbounded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #484 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_2):  #485 (line in Coconut source)
                return (self.new_number(True) if self.width is None  #485 (line in Coconut source)
                    else [self.search.literal() for _ in range(T.cast(int, self.width))])  #486 (line in Coconut source)
            _coconut_case_instance_3 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #488 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_3):  #488 (line in Coconut source)
                return self.new_number(False)  #488 (line in Coconut source)
            if _coconut.isinstance(kind, KTuple):  #489 (line in Coconut source)
                parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #489 (line in Coconut source)
                return Parts([], [list(map(self.fresh, parts)),])  #489 (line in Coconut source)
            if _coconut.isinstance(kind, KADT):  #490 (line in Coconut source)
                _coconut_case_kind_0 = kind  #490 (line in Coconut source)
                if not isRecursive(_coconut_case_kind_0):  #490 (line in Coconut source)
                    cons = constructors(_coconut_case_kind_0)  #491 (line in Coconut source)
                    tag = [self.search.literal() for _ in range((len(cons) - 1).bit_length())]  #492 (line in Coconut source)
                    if len(cons) < 2**len(tag):  #493 (line in Coconut source)
                        self.require(self.less(tag, _bits_of(len(cons), len(tag))))  #494 (line in Coconut source)
                    return Parts(  #495 (line in Coconut source)
                        tag, [[self.fresh(field) for _, field in con.fields] for con in cons])  #496 (line in Coconut source)
            _coconut_case_kind_1 = _coconut_sentinel  #498 (line in Coconut source)
            return _unsupported(f"{symbolicKind(_coconut_case_kind_1)} values")  #498 (line in Coconut source)

    else:  #475 (line in Coconut source)
        @_coconut_tco  #475 (line in Coconut source)
        @_coconut_match_params('0 self, kind', {"kind": 'Kind', "return": 'T.Any'}, classdict=_coconut.locals())  #475 (line in Coconut source)
        def fresh(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #475 (line in Coconut source)
            """A value that could be anything."""  #475 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #475 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #475 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #475 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #475 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #475 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #475 (line in Coconut source)
            if not _coconut_match_check_0:  #478 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #478 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #478 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #478 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #478 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #478 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #478 (line in Coconut source)
                            if not _coconut_match_kwargs:  #478 (line in Coconut source)
                                _coconut_match_check_0 = True  #478 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #478 (line in Coconut source)
                            _coconut_match_check_0 = None  #478 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_2, KBool, 'KBool', 0, ())  #478 (line in Coconut source)
                if _coconut_match_check_0:  #478 (line in Coconut source)
                    self = _coconut_match_set_name_self  #478 (line in Coconut source)

                    return _coconut_tail_call_of(self.search.literal)()  #478 (line in Coconut source)

            if not _coconut_match_check_0:  #479 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #479 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #479 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #479 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #479 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #479 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #479 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_5[1]  #479 (line in Coconut source)
                            if not _coconut_match_kwargs:  #479 (line in Coconut source)
                                _coconut_match_check_0 = True  #479 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #479 (line in Coconut source)
                            _coconut_match_check_0 = None  #479 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, KBounded, 'KBounded', 2, ())  #479 (line in Coconut source)
                if _coconut_match_check_0:  #479 (line in Coconut source)
                    self = _coconut_match_set_name_self  #479 (line in Coconut source)
                    size = _coconut_match_set_name_size  #479 (line in Coconut source)

                    return [self.search.literal() for _ in range(size)]  #479 (line in Coconut source)

            if not _coconut_match_check_0:  #480 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #480 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #480 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #480 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_6, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #480 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #480 (line in Coconut source)
                        if _coconut_match_temp_7 is not None:  #480 (line in Coconut source)
                            if not _coconut_match_kwargs:  #480 (line in Coconut source)
                                _coconut_match_check_0 = True  #480 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #480 (line in Coconut source)
                            _coconut_match_check_0 = None  #480 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_6, KChar, 'KChar', 0, ())  #480 (line in Coconut source)
                if _coconut_match_check_0:  #480 (line in Coconut source)
                    self = _coconut_match_set_name_self  #480 (line in Coconut source)

                    bits = [self.search.literal() for _ in range(_CHAR)]  #481 (line in Coconut source)
                    self.require(self.less(bits, _bits_of(0x110000, _CHAR)))  #482 (line in Coconut source)
                    return bits  #483 (line in Coconut source)

            if not _coconut_match_check_0:  #484 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #484 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #484 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1]  #484 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, KUnbounded if TYPE_CHECKING or _coconut_type(KUnbounded) is _coconut_type else _coconut_checkable(KUnbounded)):  #484 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #484 (line in Coconut source)
                        if _coconut_match_temp_9 is not None:  #484 (line in Coconut source)
                            if not _coconut_match_kwargs:  #484 (line in Coconut source)
                                _coconut_match_check_0 = True  #484 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #484 (line in Coconut source)
                            _coconut_match_check_0 = None  #484 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_8, KUnbounded, 'KUnbounded', 0, ())  #484 (line in Coconut source)
                if _coconut_match_check_0:  #484 (line in Coconut source)
                    self = _coconut_match_set_name_self  #484 (line in Coconut source)

                    if self.width is None:  #485 (line in Coconut source)
                        return _coconut_tail_call_of(self.new_number)(True)  #485 (line in Coconut source)
                    return [self.search.literal() for _ in range(T.cast(int, self.width))]  #486 (line in Coconut source)

            if not _coconut_match_check_0:  #488 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #488 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #488 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[1]  #488 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #488 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #488 (line in Coconut source)
                        if _coconut_match_temp_11 is not None:  #488 (line in Coconut source)
                            if not _coconut_match_kwargs:  #488 (line in Coconut source)
                                _coconut_match_check_0 = True  #488 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #488 (line in Coconut source)
                            _coconut_match_check_0 = None  #488 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, KReal, 'KReal', 0, ())  #488 (line in Coconut source)
                if _coconut_match_check_0:  #488 (line in Coconut source)
                    self = _coconut_match_set_name_self  #488 (line in Coconut source)

                    return _coconut_tail_call_of(self.new_number)(False)  #488 (line in Coconut source)

            if not _coconut_match_check_0:  #489 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #489 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #489 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[1]  #489 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_12, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #489 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #489 (line in Coconut source)
                        if _coconut_match_temp_13 is not None:  #489 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_13[0]  #489 (line in Coconut source)
                            if not _coconut_match_kwargs:  #489 (line in Coconut source)
                                _coconut_match_check_0 = True  #489 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #489 (line in Coconut source)
                            _coconut_match_check_0 = None  #489 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_12, KTuple, 'KTuple', 1, ())  #489 (line in Coconut source)
                if _coconut_match_check_0:  #489 (line in Coconut source)
                    self = _coconut_match_set_name_self  #489 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #489 (line in Coconut source)

                    return Parts([], [list(map(self.fresh, parts)),])  #489 (line in Coconut source)

            if not _coconut_match_check_0:  #490 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #490 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)):  #490 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #490 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #490 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #490 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_14  #490 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_15  #490 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #490 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #490 (line in Coconut source)
                            if not _coconut_match_kwargs:  #490 (line in Coconut source)
                                _coconut_match_check_0 = True  #490 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #490 (line in Coconut source)
                            _coconut_match_check_0 = None  #490 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, KADT, 'KADT', 3, ())  #490 (line in Coconut source)
                if _coconut_match_check_0:  #490 (line in Coconut source)
                    self = _coconut_match_set_name_self  #490 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #490 (line in Coconut source)
                    if not isRecursive(kind):  #490 (line in Coconut source)

                        cons = constructors(kind)  #491 (line in Coconut source)
                        tag = [self.search.literal() for _ in range((len(cons) - 1).bit_length())]  #492 (line in Coconut source)
                        if len(cons) < 2**len(tag):  #493 (line in Coconut source)
                            self.require(self.less(tag, _bits_of(len(cons), len(tag))))  #494 (line in Coconut source)
                        return Parts(  #495 (line in Coconut source)
                            tag, [[self.fresh(field) for _, field in con.fields] for con in cons])  #496 (line in Coconut source)
                    else:  #490 (line in Coconut source)
                        _coconut_match_check_0 = False  #490 (line in Coconut source)

            if not _coconut_match_check_0:  #498 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #498 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #498 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_17  #498 (line in Coconut source)
                    if not _coconut_match_kwargs:  #498 (line in Coconut source)
                        _coconut_match_check_0 = True  #498 (line in Coconut source)
                if _coconut_match_check_0:  #498 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #498 (line in Coconut source)

                    return _coconut_tail_call_of(_unsupported)(f"{symbolicKind(kind)} values")  #498 (line in Coconut source)


            if not _coconut_match_check_0:  #475 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def fresh', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #475 (line in Coconut source)




    if TYPE_CHECKING:  #500 (line in Coconut source)
        @_coconut_tco  #500 (line in Coconut source)
        def constant(self, kind: Kind, x: T.Any) -> T.Any:  #500 (line in Coconut source)
            """What a value that's known is."""  #500 (line in Coconut source)

            _coconut_case_fields_7 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #503 (line in Coconut source)
            _coconut_case_fields_8 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #504 (line in Coconut source)
            _coconut_case_fields_9 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
            _coconut_case_fields_10 = _coconut_match_fields(None, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #506 (line in Coconut source)
            _coconut_case_fields_11 = _coconut_match_fields(None, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #512 (line in Coconut source)
            _coconut_case_fields_12 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #513 (line in Coconut source)
            _coconut_case_fields_13 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #514 (line in Coconut source)
            _coconut_case_fields_14 = _coconut_match_fields(None, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #525 (line in Coconut source)
            _coconut_case_fields_15 = _coconut_match_fields(None, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
            _coconut_case_instance_4 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #503 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_4):  #503 (line in Coconut source)
                return 1 if x else -1  #503 (line in Coconut source)
            if _coconut.isinstance(kind, KBounded):  #504 (line in Coconut source)
                size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #504 (line in Coconut source)
                return _bits_of(int(x), size)  #504 (line in Coconut source)
            _coconut_case_instance_5 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #505 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_5):  #505 (line in Coconut source)
                return _bits_of(ord(x), _CHAR)  #505 (line in Coconut source)
            _coconut_case_instance_6 = _coconut.instance_of(KUnbounded, _coconut.typing.cast(KUnbounded, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #506 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_6):  #507 (line in Coconut source)
                return (Sum({}, x) if self.width is None  #507 (line in Coconut source)
                    else self.fitting(  #508 (line in Coconut source)
                        _bits_of(x, max(T.cast(int, self.width), x.bit_length() + 1))))  #509 (line in Coconut source)
            _coconut_case_instance_7 = _coconut.instance_of(KReal, _coconut.typing.cast(KReal, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #512 (line in Coconut source)
            _coconut_case_item_0 = x  #512 (line in Coconut source)
            _coconut_case_instance_8 = _coconut.instance_of(Fraction, _coconut.typing.cast(Fraction, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #512 (line in Coconut source)
            if _coconut.is_instance(kind, _coconut_case_instance_7) and _coconut.bool():  #512 (line in Coconut source)
                assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_8)  #512 (line in Coconut source)
                _coconut_case_x_0 = _coconut_case_item_0  #512 (line in Coconut source)
                return Sum({}, exact(_coconut_case_x_0))  #512 (line in Coconut source)
            if _coconut.isinstance(kind, KTuple):  #513 (line in Coconut source)
                _coconut_case_x_1 = _coconut_sentinel  #513 (line in Coconut source)
                parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #513 (line in Coconut source)
                return Parts([], [list(map(self.constant, parts, _coconut_case_x_1)),])  #513 (line in Coconut source)
            if _coconut.isinstance(kind, KADT):  #514 (line in Coconut source)
                _coconut_case_kind_2 = _coconut_case_x_2 = _coconut_sentinel  #514 (line in Coconut source)
                if not isRecursive(_coconut_case_kind_2):  #514 (line in Coconut source)
                    cons = constructors(_coconut_case_kind_2)  #515 (line in Coconut source)
                    number = next(  #516 (line in Coconut source)
                        (i for i, con in enumerate(cons) if con.make is _coconut_case_x_2 or type(_coconut_case_x_2) is con.make))  #517 (line in Coconut source)
                    return Parts(_bits_of(number, (len(cons) - 1).bit_length()), [  #519 (line in Coconut source)
                        [self.constant(field, y) for (_, field), y in zip(con.fields, tuple(_coconut_case_x_2))]  #520 (line in Coconut source)
                        if i == number  #521 (line in Coconut source)
                        else [self.fresh(field) for _, field in con.fields]  #522 (line in Coconut source)
                        for i, con in enumerate(cons)])  #523 (line in Coconut source)
            if (_coconut.isinstance(kind, KArray) or _coconut.isinstance(kind, KSet)):  #525 (line in Coconut source)
                _coconut_case_kind_3 = _coconut_case_x_3 = _coconut_sentinel  #525 (line in Coconut source)
                return Opaque(literalOf(_coconut_case_kind_3, _coconut_case_x_3))  #525 (line in Coconut source)
            return _unsupported(f"{symbolicKind(kind)} values")  #526 (line in Coconut source)

    else:  #500 (line in Coconut source)
        @_coconut_tco  #500 (line in Coconut source)
        @_coconut_match_params('0 self, kind, x', {"kind": 'Kind', "x": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #500 (line in Coconut source)
        def constant(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #500 (line in Coconut source)
            """What a value that's known is."""  #500 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #500 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #500 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #500 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #500 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #500 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #500 (line in Coconut source)
            if not _coconut_match_check_1:  #503 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #503 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #503 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[1]  #503 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #503 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #503 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #503 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_19  #503 (line in Coconut source)
                        if _coconut_match_temp_20 is not None:  #503 (line in Coconut source)
                            if not _coconut_match_kwargs:  #503 (line in Coconut source)
                                _coconut_match_check_1 = True  #503 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #503 (line in Coconut source)
                            _coconut_match_check_1 = None  #503 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_18, KBool, 'KBool', 0, ())  #503 (line in Coconut source)
                if _coconut_match_check_1:  #503 (line in Coconut source)
                    x = _coconut_match_set_name_x  #503 (line in Coconut source)

                    return 1 if x else -1  #503 (line in Coconut source)

            if not _coconut_match_check_1:  #504 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #504 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #504 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[1]  #504 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #504 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #504 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_22  #504 (line in Coconut source)
                        if _coconut_match_temp_23 is not None:  #504 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_23[1]  #504 (line in Coconut source)
                            if not _coconut_match_kwargs:  #504 (line in Coconut source)
                                _coconut_match_check_1 = True  #504 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #504 (line in Coconut source)
                            _coconut_match_check_1 = None  #504 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_21, KBounded, 'KBounded', 2, ())  #504 (line in Coconut source)
                if _coconut_match_check_1:  #504 (line in Coconut source)
                    size = _coconut_match_set_name_size  #504 (line in Coconut source)
                    x = _coconut_match_set_name_x  #504 (line in Coconut source)

                    return _coconut_tail_call_of(_bits_of)(int(x), size)  #504 (line in Coconut source)

            if not _coconut_match_check_1:  #505 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #505 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #505 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1]  #505 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #505 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #505 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25  #505 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #505 (line in Coconut source)
                            if not _coconut_match_kwargs:  #505 (line in Coconut source)
                                _coconut_match_check_1 = True  #505 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #505 (line in Coconut source)
                            _coconut_match_check_1 = None  #505 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_24, KChar, 'KChar', 0, ())  #505 (line in Coconut source)
                if _coconut_match_check_1:  #505 (line in Coconut source)
                    x = _coconut_match_set_name_x  #505 (line in Coconut source)

                    return _coconut_tail_call_of(_bits_of)(ord(x), _CHAR)  #505 (line in Coconut source)

            if not _coconut_match_check_1:  #506 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #506 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #506 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #506 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1]  #506 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #506 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, KUnbounded if TYPE_CHECKING or _coconut_type(KUnbounded) is _coconut_type else _coconut_checkable(KUnbounded)):  #506 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, KUnbounded, 'KUnbounded', 0)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_28  #506 (line in Coconut source)
                        if _coconut_match_temp_29 is not None:  #506 (line in Coconut source)
                            if not _coconut_match_kwargs:  #506 (line in Coconut source)
                                _coconut_match_check_1 = True  #506 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #506 (line in Coconut source)
                            _coconut_match_check_1 = None  #506 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_27, KUnbounded, 'KUnbounded', 0, ())  #506 (line in Coconut source)
                if _coconut_match_check_1:  #506 (line in Coconut source)
                    self = _coconut_match_set_name_self  #506 (line in Coconut source)
                    x = _coconut_match_set_name_x  #506 (line in Coconut source)

                    if self.width is None:  #507 (line in Coconut source)
                        return Sum({}, x)  #507 (line in Coconut source)
                    return _coconut_tail_call_of(self.fitting)(  #508 (line in Coconut source)
                            _bits_of(x, max(T.cast(int, self.width), x.bit_length() + 1)))  #509 (line in Coconut source)

            if not _coconut_match_check_1:  #512 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #512 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #512 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[1]  #512 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #512 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, KReal if TYPE_CHECKING or _coconut_type(KReal) is _coconut_type else _coconut_checkable(KReal)):  #512 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, KReal, 'KReal', 0)  # type: _coconut_matched_fields  #512 (line in Coconut source)
                        if (_coconut_match_temp_32 is not None) and ((isinstance)(_coconut_match_temp_31, Fraction)):  #512 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_31  #512 (line in Coconut source)
                            if not _coconut_match_kwargs:  #512 (line in Coconut source)
                                _coconut_match_check_1 = True  #512 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #512 (line in Coconut source)
                            _coconut_match_check_1 = None  #512 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_30, KReal, 'KReal', 0, ())  #512 (line in Coconut source)
                if _coconut_match_check_1:  #512 (line in Coconut source)
                    x = _coconut_match_set_name_x  #512 (line in Coconut source)

                    return Sum({}, exact(x))  #512 (line in Coconut source)

            if not _coconut_match_check_1:  #513 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #513 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("self" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #513 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #513 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1]  #513 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #513 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_33, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #513 (line in Coconut source)
                        _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_33, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #513 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_34  #513 (line in Coconut source)
                        if _coconut_match_temp_35 is not None:  #513 (line in Coconut source)
                            _coconut_match_set_name_parts = _coconut_match_temp_35[0]  #513 (line in Coconut source)
                            if not _coconut_match_kwargs:  #513 (line in Coconut source)
                                _coconut_match_check_1 = True  #513 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #513 (line in Coconut source)
                            _coconut_match_check_1 = None  #513 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_33, KTuple, 'KTuple', 1, ())  #513 (line in Coconut source)
                if _coconut_match_check_1:  #513 (line in Coconut source)
                    self = _coconut_match_set_name_self  #513 (line in Coconut source)
                    parts = _coconut_match_set_name_parts  #513 (line in Coconut source)
                    x = _coconut_match_set_name_x  #513 (line in Coconut source)

                    return Parts([], [list(map(self.constant, parts, x)),])  #513 (line in Coconut source)

            if not _coconut_match_check_1:  #514 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #514 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #514 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #514 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #514 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #514 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_37, KADT if TYPE_CHECKING or _coconut_type(KADT) is _coconut_type else _coconut_checkable(KADT)):  #514 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_36  #514 (line in Coconut source)
                        _coconut_match_set_name_kind = _coconut_match_temp_37  #514 (line in Coconut source)
                        _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_37, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #514 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_38  #514 (line in Coconut source)
                        if _coconut_match_temp_39 is not None:  #514 (line in Coconut source)
                            if not _coconut_match_kwargs:  #514 (line in Coconut source)
                                _coconut_match_check_1 = True  #514 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #514 (line in Coconut source)
                            _coconut_match_check_1 = None  #514 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_37, KADT, 'KADT', 3, ())  #514 (line in Coconut source)
                if _coconut_match_check_1:  #514 (line in Coconut source)
                    self = _coconut_match_set_name_self  #514 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #514 (line in Coconut source)
                    x = _coconut_match_set_name_x  #514 (line in Coconut source)
                    if not isRecursive(kind):  #514 (line in Coconut source)

                        cons = constructors(kind)  #515 (line in Coconut source)
                        number = next(  #516 (line in Coconut source)
                            (i for i, con in enumerate(cons) if con.make is x or type(x) is con.make))  #517 (line in Coconut source)
                        return Parts(_bits_of(number, (len(cons) - 1).bit_length()), [  #519 (line in Coconut source)
                            [self.constant(field, y) for (_, field), y in zip(con.fields, tuple(x))]  #520 (line in Coconut source)
                            if i == number  #521 (line in Coconut source)
                            else [self.fresh(field) for _, field in con.fields]  #522 (line in Coconut source)
                            for i, con in enumerate(cons)])  #523 (line in Coconut source)
                    else:  #514 (line in Coconut source)
                        _coconut_match_check_1 = False  #514 (line in Coconut source)

            if not _coconut_match_check_1:  #525 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #525 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("kind" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #525 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("kind")  #525 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #525 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_40  #525 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_41  #525 (line in Coconut source)
                    if not _coconut_match_kwargs:  #525 (line in Coconut source)
                        _coconut_match_check_1 = True  #525 (line in Coconut source)
                if _coconut_match_check_1:  #525 (line in Coconut source)
                    _coconut_match_check_1 = False  #525 (line in Coconut source)
                    if not _coconut_match_check_1:  #525 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_40, KArray if TYPE_CHECKING or _coconut_type(KArray) is _coconut_type else _coconut_checkable(KArray)):  #525 (line in Coconut source)
                            _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_40, KArray, 'KArray', 2)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                            if _coconut_match_temp_42 is not None:  #525 (line in Coconut source)
                                _coconut_match_check_1 = True  #525 (line in Coconut source)

                    if not _coconut_match_check_1:  #525 (line in Coconut source)
                        _coconut_match_temp_43 = _coconut_match_temp_40  #525 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_43, KSet if TYPE_CHECKING or _coconut_type(KSet) is _coconut_type else _coconut_checkable(KSet)):  #525 (line in Coconut source)
                            _coconut_match_temp_44 = _coconut_match_fields(_coconut_match_temp_43, KSet, 'KSet', 1)  # type: _coconut_matched_fields  #525 (line in Coconut source)
                            if _coconut_match_temp_44 is not None:  #525 (line in Coconut source)
                                _coconut_match_check_1 = True  #525 (line in Coconut source)

                if _coconut_match_check_1:  #525 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #525 (line in Coconut source)
                    x = _coconut_match_set_name_x  #525 (line in Coconut source)

                    return Opaque(literalOf(kind, x))  #525 (line in Coconut source)

            if not _coconut_match_check_1:  #526 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #526 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("kind" not in _coconut_match_kwargs):  #526 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_args[1]  #526 (line in Coconut source)
                    if not _coconut_match_kwargs:  #526 (line in Coconut source)
                        _coconut_match_check_1 = True  #526 (line in Coconut source)
                if _coconut_match_check_1:  #526 (line in Coconut source)
                    kind = _coconut_match_set_name_kind  #526 (line in Coconut source)

                    return _coconut_tail_call_of(_unsupported)(f"{symbolicKind(kind)} values")  #526 (line in Coconut source)


            if not _coconut_match_check_1:  #500 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def constant', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #500 (line in Coconut source)




    if TYPE_CHECKING:  #528 (line in Coconut source)
        @_coconut_tco  #528 (line in Coconut source)
        def same(self, x: T.Any, y: T.Any) -> int:  #528 (line in Coconut source)
            """Whether two values are equal."""  #528 (line in Coconut source)

            if _coconut.isinstance(x, int):  #531 (line in Coconut source)
                _coconut_case_x_4 = x  #531 (line in Coconut source)
                return -self.differ(_coconut_case_x_4, y)  #531 (line in Coconut source)
            if _coconut.isinstance(x, list):  #532 (line in Coconut source)
                _coconut_case_x_5 = x  #532 (line in Coconut source)
                return self.same_bits(_coconut_case_x_5, y)  #532 (line in Coconut source)
            if _coconut.isinstance(x, Sum):  #533 (line in Coconut source)
                _coconut_case_x_6 = x  #533 (line in Coconut source)
                return self.is_zero(_plus(_coconut_case_x_6, _scaled(-1, y)))  #533 (line in Coconut source)
            _coconut_case_item_1 = x  #534 (line in Coconut source)
            _coconut_case_item_2 = y  #534 (line in Coconut source)
            if _coconut.bool():  #534 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_1, Parts)  #534 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_2, Parts)  #534 (line in Coconut source)
                tag = _coconut_case_item_1.tag  #534 (line in Coconut source)
                fields = _coconut_case_item_1.fields  #534 (line in Coconut source)
                tag_ = _coconut_case_item_2.tag  #534 (line in Coconut source)
                fields_ = _coconut_case_item_2.fields  #534 (line in Coconut source)
                return reduce(  #534 (line in Coconut source)
                    self.both, [  #535 (line in Coconut source)
                        self.either(-self.has_tag(tag, i), self.all_of(map(self.same, xs, ys)))  #537 (line in Coconut source)
                        for i, (xs, ys) in enumerate(zip(fields, fields_)) if xs],  #538 (line in Coconut source)
                    self.same_bits(tag, tag_))  #540 (line in Coconut source)
            _coconut_case_item_3 = x  #542 (line in Coconut source)
            _coconut_case_item_4 = y  #542 (line in Coconut source)
            if _coconut.bool():  #542 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_3, Opaque)  #542 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_4, Opaque)  #542 (line in Coconut source)
                _coconut_case_x_7 = _coconut_case_item_3.node  #542 (line in Coconut source)
                _coconut_case_y_0 = _coconut_case_item_4.node  #542 (line in Coconut source)
                return self.same_arrays(_coconut_case_x_7, _coconut_case_y_0)  #542 (line in Coconut source)

            raise _coconut.NotImplementedError  #528 (line in Coconut source)
    else:  #528 (line in Coconut source)
        @_coconut_tco  #528 (line in Coconut source)
        @_coconut_match_params('0 self, x, y', {"x": 'T.Any', "y": 'T.Any', "return": 'int'}, classdict=_coconut.locals())  #528 (line in Coconut source)
        def same(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #528 (line in Coconut source)
            """Whether two values are equal."""  #528 (line in Coconut source)

            _coconut_match_check_2 = False  # type: _coconut.bool  #528 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #528 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #528 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #528 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #528 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #528 (line in Coconut source)
            if not _coconut_match_check_2:  #531 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #531 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #531 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #531 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #531 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #531 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_45  #531 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_47  #531 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_46, int):  #531 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_46  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_2 = True  #531 (line in Coconut source)
                if _coconut_match_check_2:  #531 (line in Coconut source)
                    self = _coconut_match_set_name_self  #531 (line in Coconut source)
                    x = _coconut_match_set_name_x  #531 (line in Coconut source)
                    y = _coconut_match_set_name_y  #531 (line in Coconut source)

                    return -self.differ(x, y)  #531 (line in Coconut source)

            if not _coconut_match_check_2:  #532 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #532 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #532 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #532 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #532 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #532 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_48  #532 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_50  #532 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_49, list):  #532 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_49  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_2 = True  #532 (line in Coconut source)
                if _coconut_match_check_2:  #532 (line in Coconut source)
                    self = _coconut_match_set_name_self  #532 (line in Coconut source)
                    x = _coconut_match_set_name_x  #532 (line in Coconut source)
                    y = _coconut_match_set_name_y  #532 (line in Coconut source)

                    return _coconut_tail_call_of(self.same_bits)(x, y)  #532 (line in Coconut source)

            if not _coconut_match_check_2:  #533 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #533 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #533 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #533 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #533 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #533 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_52, Sum):  #533 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_51  #533 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_52  #533 (line in Coconut source)
                        _coconut_match_temp_54 = _coconut_match_temp_52 if _coconut_type(_coconut_match_temp_52) is Sum and _coconut.len(_coconut_match_temp_52) == 2 else _coconut_match_data_fields(_coconut_match_temp_52, Sum, 'Sum', 2)  #533 (line in Coconut source)
                        _coconut_match_set_name_y = _coconut_match_temp_53  #533 (line in Coconut source)
                        if _coconut_match_temp_54 is not None:  #533 (line in Coconut source)
                            if not _coconut_match_kwargs:  #533 (line in Coconut source)
                                _coconut_match_check_2 = True  #533 (line in Coconut source)
                if _coconut_match_check_2:  #533 (line in Coconut source)
                    self = _coconut_match_set_name_self  #533 (line in Coconut source)
                    x = _coconut_match_set_name_x  #533 (line in Coconut source)
                    y = _coconut_match_set_name_y  #533 (line in Coconut source)

                    return _coconut_tail_call_of(self.is_zero)(_plus(x, _scaled(-1, y)))  #533 (line in Coconut source)

            if not _coconut_match_check_2:  #534 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #534 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #534 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #534 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[1]  #534 (line in Coconut source)
                    _coconut_match_temp_56 = _coconut_match_args[2]  #534 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_55, Parts)) and (_coconut.isinstance(_coconut_match_temp_56, Parts)):  #534 (line in Coconut source)
                        _coconut_match_temp_57 = _coconut_match_temp_55 if _coconut_type(_coconut_match_temp_55) is Parts and _coconut.len(_coconut_match_temp_55) == 2 else _coconut_match_data_fields(_coconut_match_temp_55, Parts, 'Parts', 2)  #534 (line in Coconut source)
                        _coconut_match_temp_58 = _coconut_match_temp_56 if _coconut_type(_coconut_match_temp_56) is Parts and _coconut.len(_coconut_match_temp_56) == 2 else _coconut_match_data_fields(_coconut_match_temp_56, Parts, 'Parts', 2)  #534 (line in Coconut source)
                        if (_coconut_match_temp_57 is not None) and (_coconut_match_temp_58 is not None):  #534 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_57[0]  #534 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_57[1]  #534 (line in Coconut source)
                            _coconut_match_set_name_tag_ = _coconut_match_temp_58[0]  #534 (line in Coconut source)
                            _coconut_match_set_name_fields_ = _coconut_match_temp_58[1]  #534 (line in Coconut source)
                            if not _coconut_match_kwargs:  #534 (line in Coconut source)
                                _coconut_match_check_2 = True  #534 (line in Coconut source)
                if _coconut_match_check_2:  #534 (line in Coconut source)
                    self = _coconut_match_set_name_self  #534 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #534 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #534 (line in Coconut source)
                    tag_ = _coconut_match_set_name_tag_  #534 (line in Coconut source)
                    fields_ = _coconut_match_set_name_fields_  #534 (line in Coconut source)

                    return reduce(  #534 (line in Coconut source)
                        self.both, [  #535 (line in Coconut source)
                            self.either(-self.has_tag(tag, i), self.all_of(map(self.same, xs, ys)))  #537 (line in Coconut source)
                            for i, (xs, ys) in enumerate(zip(fields, fields_)) if xs],  #538 (line in Coconut source)
                        self.same_bits(tag, tag_))  #540 (line in Coconut source)

            if not _coconut_match_check_2:  #542 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("self" not in _coconut_match_kwargs):  #542 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #542 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1]  #542 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2]  #542 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_59, Opaque)) and (_coconut.isinstance(_coconut_match_temp_60, Opaque)):  #542 (line in Coconut source)
                        _coconut_match_temp_61 = _coconut_match_temp_59 if _coconut_type(_coconut_match_temp_59) is Opaque and _coconut.len(_coconut_match_temp_59) == 1 else _coconut_match_data_fields(_coconut_match_temp_59, Opaque, 'Opaque', 1)  #542 (line in Coconut source)
                        _coconut_match_temp_62 = _coconut_match_temp_60 if _coconut_type(_coconut_match_temp_60) is Opaque and _coconut.len(_coconut_match_temp_60) == 1 else _coconut_match_data_fields(_coconut_match_temp_60, Opaque, 'Opaque', 1)  #542 (line in Coconut source)
                        if (_coconut_match_temp_61 is not None) and (_coconut_match_temp_62 is not None):  #542 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_61[0]  #542 (line in Coconut source)
                            _coconut_match_set_name_y = _coconut_match_temp_62[0]  #542 (line in Coconut source)
                            if not _coconut_match_kwargs:  #542 (line in Coconut source)
                                _coconut_match_check_2 = True  #542 (line in Coconut source)
                if _coconut_match_check_2:  #542 (line in Coconut source)
                    self = _coconut_match_set_name_self  #542 (line in Coconut source)
                    x = _coconut_match_set_name_x  #542 (line in Coconut source)
                    y = _coconut_match_set_name_y  #542 (line in Coconut source)

                    return _coconut_tail_call_of(self.same_arrays)(x, y)  #542 (line in Coconut source)


            if _coconut_match_check_2 is False:  #528 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def same', _coconut_match_args, _coconut_match_kwargs)  #528 (line in Coconut source)




    @_coconut_tco  #544 (line in Coconut source)
    def has_tag(self, tag: Word, number: int) -> int:  #544 (line in Coconut source)
        return _coconut_tail_call_of(self.same_bits)(tag, _bits_of(number, len(tag)))  #545 (line in Coconut source)


    if TYPE_CHECKING:  #547 (line in Coconut source)
        @_coconut_tco  #547 (line in Coconut source)
        def chosen(self, test: int, yes: T.Any, no: T.Any) -> T.Any:  #547 (line in Coconut source)
            """One of two values, by a literal."""  #547 (line in Coconut source)

            if _coconut.isinstance(yes, int):  #550 (line in Coconut source)
                _coconut_case_yes_0 = yes  #550 (line in Coconut source)
                return self.mux(test, _coconut_case_yes_0, no)  #550 (line in Coconut source)
            if _coconut.isinstance(yes, list):  #551 (line in Coconut source)
                _coconut_case_yes_1 = yes  #552 (line in Coconut source)
                return [self.chosen(test, x, y) for x, y in zip(_coconut_case_yes_1, no)]  #552 (line in Coconut source)
            if test == 1:  #554 (line in Coconut source)
                return yes  #554 (line in Coconut source)
            if test == -1:  #555 (line in Coconut source)
                return no  #555 (line in Coconut source)
            if _coconut.isinstance(yes, Sum):  #556 (line in Coconut source)
                _coconut_case_yes_2 = yes  #556 (line in Coconut source)
                return self.pick(test, _coconut_case_yes_2, no)  #556 (line in Coconut source)
            _coconut_case_item_5 = yes  #557 (line in Coconut source)
            _coconut_case_item_6 = no  #557 (line in Coconut source)
            if _coconut.bool():  #557 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_5, Parts)  #557 (line in Coconut source)
                assert _coconut.isinstance(_coconut_case_item_6, Parts)  #557 (line in Coconut source)
                tag = _coconut_case_item_5.tag  #557 (line in Coconut source)
                fields = _coconut_case_item_5.fields  #557 (line in Coconut source)
                tag_ = _coconut_case_item_6.tag  #557 (line in Coconut source)
                fields_ = _coconut_case_item_6.fields  #557 (line in Coconut source)
                return Parts(  #557 (line in Coconut source)
                    self.chosen(test, tag, tag_),  #558 (line in Coconut source)
                    [self.chosen(test, xs, ys) for xs, ys in zip(fields, fields_)])  #559 (line in Coconut source)
            return _unsupported("these arrays")  #561 (line in Coconut source)

    else:  #547 (line in Coconut source)
        @_coconut_tco  #547 (line in Coconut source)
        @_coconut_match_params('0 self, test, yes, no', {"test": 'int', "yes": 'T.Any', "no": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #547 (line in Coconut source)
        def chosen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #547 (line in Coconut source)
            """One of two values, by a literal."""  #547 (line in Coconut source)

            _coconut_match_check_3 = False  # type: _coconut.bool  #547 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #547 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #547 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #547 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #547 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #547 (line in Coconut source)
            if not _coconut_match_check_3:  #550 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #550 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("test" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("yes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("no" in _coconut_match_kwargs)):  #550 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #550 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("test")  #550 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("yes")  #550 (line in Coconut source)
                    _coconut_match_temp_66 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("no")  #550 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_63  #550 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_temp_64  #550 (line in Coconut source)
                    _coconut_match_set_name_no = _coconut_match_temp_66  #550 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_65, int):  #550 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_65  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_3 = True  #550 (line in Coconut source)
                if _coconut_match_check_3:  #550 (line in Coconut source)
                    self = _coconut_match_set_name_self  #550 (line in Coconut source)
                    test = _coconut_match_set_name_test  #550 (line in Coconut source)
                    yes = _coconut_match_set_name_yes  #550 (line in Coconut source)
                    no = _coconut_match_set_name_no  #550 (line in Coconut source)

                    return _coconut_tail_call_of(self.mux)(test, yes, no)  #550 (line in Coconut source)

            if not _coconut_match_check_3:  #551 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #551 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("test" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("yes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("no" in _coconut_match_kwargs)):  #551 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #551 (line in Coconut source)
                    _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("test")  #551 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("yes")  #551 (line in Coconut source)
                    _coconut_match_temp_70 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("no")  #551 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_temp_67  #551 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_temp_68  #551 (line in Coconut source)
                    _coconut_match_set_name_no = _coconut_match_temp_70  #551 (line in Coconut source)
                    if (_coconut.isinstance)(_coconut_match_temp_69, list):  #551 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_69  #551 (line in Coconut source)
                        if not _coconut_match_kwargs:  #551 (line in Coconut source)
                            _coconut_match_check_3 = True  #551 (line in Coconut source)
                if _coconut_match_check_3:  #551 (line in Coconut source)
                    self = _coconut_match_set_name_self  #551 (line in Coconut source)
                    test = _coconut_match_set_name_test  #551 (line in Coconut source)
                    yes = _coconut_match_set_name_yes  #551 (line in Coconut source)
                    no = _coconut_match_set_name_no  #551 (line in Coconut source)

                    return [self.chosen(test, x, y) for x, y in zip(yes, no)]  #552 (line in Coconut source)

            if not _coconut_match_check_3:  #554 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #554 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("yes" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                    if _coconut_match_args[1] == 1:  #554 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_args[2]  #554 (line in Coconut source)
                        if not _coconut_match_kwargs:  #554 (line in Coconut source)
                            _coconut_match_check_3 = True  #554 (line in Coconut source)
                if _coconut_match_check_3:  #554 (line in Coconut source)
                    yes = _coconut_match_set_name_yes  #554 (line in Coconut source)

                    return yes  #554 (line in Coconut source)

            if not _coconut_match_check_3:  #555 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #555 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("no" in _coconut_match_kwargs)):  #555 (line in Coconut source)
                    if _coconut_match_args[1] == -1:  #555 (line in Coconut source)
                        _coconut_match_temp_71 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("no")  #555 (line in Coconut source)
                        _coconut_match_set_name_no = _coconut_match_temp_71  #555 (line in Coconut source)
                        if not _coconut_match_kwargs:  #555 (line in Coconut source)
                            _coconut_match_check_3 = True  #555 (line in Coconut source)
                if _coconut_match_check_3:  #555 (line in Coconut source)
                    no = _coconut_match_set_name_no  #555 (line in Coconut source)

                    return no  #555 (line in Coconut source)

            if not _coconut_match_check_3:  #556 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #556 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("self" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("test" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("yes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("no" in _coconut_match_kwargs)):  #556 (line in Coconut source)
                    _coconut_match_temp_72 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("self")  #556 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("test")  #556 (line in Coconut source)
                    _coconut_match_temp_74 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("yes")  #556 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("no")  #556 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_74, Sum):  #556 (line in Coconut source)
                        _coconut_match_set_name_self = _coconut_match_temp_72  #556 (line in Coconut source)
                        _coconut_match_set_name_test = _coconut_match_temp_73  #556 (line in Coconut source)
                        _coconut_match_set_name_yes = _coconut_match_temp_74  #556 (line in Coconut source)
                        _coconut_match_temp_76 = _coconut_match_temp_74 if _coconut_type(_coconut_match_temp_74) is Sum and _coconut.len(_coconut_match_temp_74) == 2 else _coconut_match_data_fields(_coconut_match_temp_74, Sum, 'Sum', 2)  #556 (line in Coconut source)
                        _coconut_match_set_name_no = _coconut_match_temp_75  #556 (line in Coconut source)
                        if _coconut_match_temp_76 is not None:  #556 (line in Coconut source)
                            if not _coconut_match_kwargs:  #556 (line in Coconut source)
                                _coconut_match_check_3 = True  #556 (line in Coconut source)
                if _coconut_match_check_3:  #556 (line in Coconut source)
                    self = _coconut_match_set_name_self  #556 (line in Coconut source)
                    test = _coconut_match_set_name_test  #556 (line in Coconut source)
                    yes = _coconut_match_set_name_yes  #556 (line in Coconut source)
                    no = _coconut_match_set_name_no  #556 (line in Coconut source)

                    return _coconut_tail_call_of(self.pick)(test, yes, no)  #556 (line in Coconut source)

            if not _coconut_match_check_3:  #557 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #557 (line in Coconut source)
                if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("self" not in _coconut_match_kwargs) and ("test" not in _coconut_match_kwargs):  #557 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #557 (line in Coconut source)
                    _coconut_match_set_name_test = _coconut_match_args[1]  #557 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_args[2]  #557 (line in Coconut source)
                    _coconut_match_temp_78 = _coconut_match_args[3]  #557 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_77, Parts)) and (_coconut.isinstance(_coconut_match_temp_78, Parts)):  #557 (line in Coconut source)
                        _coconut_match_temp_79 = _coconut_match_temp_77 if _coconut_type(_coconut_match_temp_77) is Parts and _coconut.len(_coconut_match_temp_77) == 2 else _coconut_match_data_fields(_coconut_match_temp_77, Parts, 'Parts', 2)  #557 (line in Coconut source)
                        _coconut_match_temp_80 = _coconut_match_temp_78 if _coconut_type(_coconut_match_temp_78) is Parts and _coconut.len(_coconut_match_temp_78) == 2 else _coconut_match_data_fields(_coconut_match_temp_78, Parts, 'Parts', 2)  #557 (line in Coconut source)
                        if (_coconut_match_temp_79 is not None) and (_coconut_match_temp_80 is not None):  #557 (line in Coconut source)
                            _coconut_match_set_name_tag = _coconut_match_temp_79[0]  #557 (line in Coconut source)
                            _coconut_match_set_name_fields = _coconut_match_temp_79[1]  #557 (line in Coconut source)
                            _coconut_match_set_name_tag_ = _coconut_match_temp_80[0]  #557 (line in Coconut source)
                            _coconut_match_set_name_fields_ = _coconut_match_temp_80[1]  #557 (line in Coconut source)
                            if not _coconut_match_kwargs:  #557 (line in Coconut source)
                                _coconut_match_check_3 = True  #557 (line in Coconut source)
                if _coconut_match_check_3:  #557 (line in Coconut source)
                    self = _coconut_match_set_name_self  #557 (line in Coconut source)
                    test = _coconut_match_set_name_test  #557 (line in Coconut source)
                    tag = _coconut_match_set_name_tag  #557 (line in Coconut source)
                    fields = _coconut_match_set_name_fields  #557 (line in Coconut source)
                    tag_ = _coconut_match_set_name_tag_  #557 (line in Coconut source)
                    fields_ = _coconut_match_set_name_fields_  #557 (line in Coconut source)

                    return Parts(  #557 (line in Coconut source)
                        self.chosen(test, tag, tag_),  #558 (line in Coconut source)
                        [self.chosen(test, xs, ys) for xs, ys in zip(fields, fields_)])  #559 (line in Coconut source)

            if not _coconut_match_check_3:  #561 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #561 (line in Coconut source)
                if _coconut_match_args_len == 4:  #561 (line in Coconut source)
                    if not _coconut_match_kwargs:  #561 (line in Coconut source)
                        _coconut_match_check_3 = True  #561 (line in Coconut source)
                if _coconut_match_check_3:  #561 (line in Coconut source)

                    return _coconut_tail_call_of(_unsupported)("these arrays")  #561 (line in Coconut source)


            if _coconut_match_check_3 is False:  #547 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def chosen', _coconut_match_args, _coconut_match_kwargs)  #547 (line in Coconut source)




    def encode(self, x: SBV[T.Any]) -> T.Any:  #563 (line in Coconut source)
        """What a value is for the search."""  #564 (line in Coconut source)
        consume(map(self.encode_one, inOrder([x,], BINDERS)))  #565 (line in Coconut source)
        return self.known[x]  #566 (line in Coconut source)


    def encode_one(self, x: SBV[T.Any]) -> None:  #568 (line in Coconut source)
        if x not in self.known:  #569 (line in Coconut source)
            found = (  #570 (line in Coconut source)
                Opaque(x) if (isinstance)(x.kind, (KArray, KSet))  #571 (line in Coconut source)
                else self.operation(x, [self.known.get(y) for y in x.args]))  #572 (line in Coconut source)
            self.known[x] = found  # NOQA (a cache)  #574 (line in Coconut source)


    @_coconut_tco  #576 (line in Coconut source)
    def operation(self, x: SBV[T.Any], args: T.List[T.Any]) -> T.Any:  #576 (line in Coconut source)
        special = _OPERATIONS.get(x.op)  #577 (line in Coconut source)
        if special is None:  #578 (line in Coconut source)
            return _coconut_tail_call_of(_unsupported)(f"the operation {x.op}")  #579 (line in Coconut source)
        return _coconut_tail_call_of(special)(self, x, *args)  #580 (line in Coconut source)

    # Functions and arrays:


    def apply(self, key: T.Any, x: SBV[T.Any], args: T.List[T.Any]) -> T.Any:  #584 (line in Coconut source)
        """What a function gives: the same whenever the arguments are."""  #585 (line in Coconut source)
        result = self.fresh(x.kind)  #586 (line in Coconut source)
        others = self.applied.setdefault(key, [])  # NOQA (an encoder's state)  #587 (line in Coconut source)
        consume(  #588 (line in Coconut source)
            (self.search.clause([  #589 (line in Coconut source)
                -self.all_of(map(self.same, args, other.args)),  #590 (line in Coconut source)
                self.same(result, other.result)])  #591 (line in Coconut source)
            for other in others))  #593 (line in Coconut source)
        others.append(Applied(args, result, x))  # NOQA (an encoder's state)  #595 (line in Coconut source)
        return result  #596 (line in Coconut source)


    def read(self, x: SBV[T.Any]) -> T.Any:  #598 (line in Coconut source)
        """Something that's read from an array that's not known."""  #599 (line in Coconut source)
        array, key = x.args  #600 (line in Coconut source)
        result = self.apply(array, x, [self.encode(key),])  #601 (line in Coconut source)
        self.key_used(key)  #602 (line in Coconut source)
        return result  #603 (line in Coconut source)


    def key_used(self, key: SBV[T.Any]) -> None:  #605 (line in Coconut source)
        """Equal arrays have the same wherever one is looked at."""  #606 (line in Coconut source)
        keys = self.keys.setdefault(key.kind, [])  # NOQA (an encoder's state)  #607 (line in Coconut source)
        if not any((key is other for other in keys)):  #608 (line in Coconut source)
            keys.append(key)  # NOQA (an encoder's state)  #609 (line in Coconut source)
            if key.kind in self.elsewhere:  #610 (line in Coconut source)
                self.keep_apart(key)  #611 (line in Coconut source)
            consume(  #612 (line in Coconut source)
                (self.agree(holds, x, y, key) for holds, x, y in list(self.equalities)  #613 (line in Coconut source)
                if x.kind.key == key.kind))  #614 (line in Coconut source)


    def keep_apart(self, key: SBV[T.Any]) -> None:  #617 (line in Coconut source)
        """Nobody looks elsewhere, which is possible as long as there are more keys than that."""  #618 (line in Coconut source)
        other = self.elsewhere[key.kind]  #619 (line in Coconut source)
        size = sizeOf(key.kind)  #620 (line in Coconut source)
        self.apart.setdefault(key.kind, 1)  # NOQA (an encoder's state)  #621 (line in Coconut source)
        if key is not other and (size is None or self.apart[key.kind] < size):  #622 (line in Coconut source)
            self.apart[key.kind] += 1  # NOQA (an encoder's state)  #623 (line in Coconut source)
            self.search.clause([-self.encode(sameAs(key, other)),])  #624 (line in Coconut source)


    def look_elsewhere(self, kind: Kind) -> None:  #626 (line in Coconut source)
        """
        Compare arrays at a key that stands for all of those that nobody has looked at, whose value
        becomes the default of arrays in solutions.
        """  #630 (line in Coconut source)
        if kind not in self.elsewhere:  #631 (line in Coconut source)
            self.elsewhere[kind] = variable(kind, f"elsewhere!{len(self.elsewhere)}")  # NOQA (an encoder's state)  #632 (line in Coconut source)
            (  #633 (line in Coconut source)
                (consume)(  #637 (line in Coconut source)
                (map)(self.keep_apart,  #636 (line in Coconut source)
                (list)(  #635 (line in Coconut source)
                self.keys.get(kind, [])))))  #634 (line in Coconut source)
            self.key_used(self.elsewhere[kind])  #639 (line in Coconut source)


    def agree(self, holds: int, x: SBV[T.Any], y: SBV[T.Any], key: SBV[T.Any]) -> None:  #641 (line in Coconut source)
        self.search.clause([-holds, self.encode(sameAs(_read(x, key), _read(y, key)))])  #642 (line in Coconut source)


    def same_arrays(self, x: SBV[T.Any], y: SBV[T.Any]) -> int:  #644 (line in Coconut source)
        """Whether arrays are equal: if they aren't, they differ somewhere."""  #645 (line in Coconut source)
        holds = self.search.literal()  #646 (line in Coconut source)
        kind = x.kind.key  #647 (line in Coconut source)
        self.equalities.append((holds, x, y))  # NOQA (an encoder's state)  #648 (line in Coconut source)
        consume((self.agree(holds, x, y, key) for key in list(self.keys.get(kind, []))))  #649 (line in Coconut source)
        places = [  #650 (line in Coconut source)
            key  #651 (line in Coconut source)
            for z in inOrder([x, y], BINDERS)  #652 (line in Coconut source)
            if z.kind == x.kind and z.op in ("store", "literal")  #653 (line in Coconut source)
            for key in (  #654 (line in Coconut source)
                [z.args[1],]  #655 (line in Coconut source)
                if z.op == "store"  #656 (line in Coconut source)
                else [literalOf(kind, k) for k, _ in asArray(z.info).assocs])]  #657 (line in Coconut source)
        consume(map(self.key_used, places))  #660 (line in Coconut source)
        self.look_elsewhere(kind)  #661 (line in Coconut source)
        somewhere = variable(kind, f"somewhere!{holds}")  #662 (line in Coconut source)
        self.search.clause([holds, -self.encode(  #663 (line in Coconut source)
            sameAs(_read(x, somewhere), _read(y, somewhere)))])  #664 (line in Coconut source)
        return holds  #666 (line in Coconut source)

    # Quantifiers:


    @_coconut_tco  #670 (line in Coconut source)
    def for_all(self, x: SBV[T.Any]) -> int:  #670 (line in Coconut source)
        """Whether something is true of everything, for which there can be many examples to check."""  #671 (line in Coconut source)
        variables, body = x.info, x.args[0]  #672 (line in Coconut source)
        size = sizeOf(KTuple(tuple((y.kind for y in variables))))  #673 (line in Coconut source)
        if size is not None and size <= _FEW:  #674 (line in Coconut source)
            return _coconut_tail_call_of(self.encode)(reduce((_coconut.operator.and_), [  #675 (line in Coconut source)
                substitute(dict(zip(variables, values)), body)  #676 (line in Coconut source)
                for values in cartesian_product(  #677 (line in Coconut source)
                    *(_all_values(y.kind) for y in variables))]))  #678 (line in Coconut source)
        holds = self.search.literal()  #681 (line in Coconut source)
        new = {y: variable(y.kind, f"{y.info}!{holds}") for y in variables}  #682 (line in Coconut source)
        self.search.clause([holds, -self.encode(substitute(new, body))])  #683 (line in Coconut source)
        self.quantified.append(Quantified(holds, variables, body))  # NOQA (an encoder's state)  #684 (line in Coconut source)
        consume(  #685 (line in Coconut source)
            (self.instance(holds, dict(zip(variables, values)), body)  #686 (line in Coconut source)
            for values in _coconut_iter_getitem(cartesian_product(  #687 (line in Coconut source)
                *(_candidates(y, variables, body) for y in variables)), _coconut.slice(None, 60))))  #688 (line in Coconut source)
        return holds  #691 (line in Coconut source)


    def instance(  #693 (line in Coconut source)
        self,  #694 (line in Coconut source)
        holds: int,  #695 (line in Coconut source)
        values: T.Dict[SBV[T.Any], SBV[T.Any]],  #696 (line in Coconut source)
        body: SBV[T.Any]  #697 (line in Coconut source)
        ) -> None:  #698 (line in Coconut source)
        """What's true of everything is true of this."""  #699 (line in Coconut source)
        self.search.clause([-holds, self.encode(substitute(values, body))])  #700 (line in Coconut source)


    def match(self, x: Quantified) -> bool:  #702 (line in Coconut source)
        """
        Learn what's true of everything for what functions have been applied to, if the body applies
        the same functions to the variables; and whether there was anything new.
        """  #706 (line in Coconut source)
        found = [  #707 (line in Coconut source)
            (x.holds, values) for values in (  #708 (line in Coconut source)
                dict(zip(y.args, use.node.args))  #709 (line in Coconut source)
                for y in inOrder([x.body,], BINDERS)  #710 (line in Coconut source)
                if y.op == "app" and set(x.variables) <= set(y.args)  #711 (line in Coconut source)
                for use in self.applied.get(y.info, [])  #712 (line in Coconut source)
                if all((a is b or a in x.variables for a, b in zip(y.args, use.node.args))))]  #713 (line in Coconut source)
        new = [  #716 (line in Coconut source)
            values for holds, values in found  #717 (line in Coconut source)
            if (holds, *(values[v] for v in x.variables)) not in self.matched]  #718 (line in Coconut source)
        self.matched.update(((x.holds, *(values[v] for v in x.variables)) for values in new))  # NOQA (an encoder's state)  #720 (line in Coconut source)
        consume((self.instance(x.holds, values, x.body) for values in new))  #723 (line in Coconut source)
        return bool(new)  #724 (line in Coconut source)


    @_coconut_tco  #726 (line in Coconut source)
    def at_most_weighed(self, pairs: _coconut.typing.Sequence[(_coconut.typing.Tuple[int, int])], limit: int) -> int:  #726 (line in Coconut source)
        """Whether the weights of the literals that are true add up to at most so much."""  #727 (line in Coconut source)
        known: T.Dict[(_coconut.typing.Tuple[int, int]), int] = {}  #728 (line in Coconut source)
        rest = list(scan(lambda total, pair: total + pair[0], pairs[::-1], 0))[::-1]  #729 (line in Coconut source)

        def go(i: int, left: int) -> int:  #731 (line in Coconut source)
            if left < 0:  #732 (line in Coconut source)
                return -1  #733 (line in Coconut source)
            if rest[i] <= left:  #734 (line in Coconut source)
                return 1  #735 (line in Coconut source)
            if (i, left) not in known:  #736 (line in Coconut source)
                weight, literal = pairs[i]  #737 (line in Coconut source)
                yes = go(i + 1, left - weight)  #738 (line in Coconut source)
                known[i, left] = self.mux(literal, yes, go(i + 1, left))  # NOQA (a cache)  #739 (line in Coconut source)
            return known[i, left]  #740 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int})  #731 (line in Coconut source)


        return _coconut_tail_call_of(go)(0, limit)  #742 (line in Coconut source)


    #: how many literals are too many to keep the set of them

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #742 (line in Coconut source)

_MANY = 64  #746 (line in Coconut source)

#: how many values are few enough to go through all of them
_FEW = 64  #749 (line in Coconut source)


if TYPE_CHECKING:  #752 (line in Coconut source)
    def _all_values(kind: Kind) -> T.List[SBV[T.Any]]:  #752 (line in Coconut source)
        """Every value of a kind that only has a few."""  #752 (line in Coconut source)

        _coconut_case_fields_16 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #755 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #756 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #757 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #755 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_9):  #755 (line in Coconut source)
            return [literalOf(KBool(), x) for x in (False, True)]  #755 (line in Coconut source)
        if _coconut.isinstance(kind, KBounded):  #756 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #756 (line in Coconut source)
            _coconut_case_kind_4 = kind  #756 (line in Coconut source)
            return [literalOf(_coconut_case_kind_4, x) for x in range(2**size)]  #756 (line in Coconut source)
        if _coconut.isinstance(kind, KTuple):  #757 (line in Coconut source)
            parts = _coconut.data_fields_tuple(_coconut.fields_of(KTuple)(kind))[0]  #757 (line in Coconut source)
            _coconut_case_kind_5 = kind  #758 (line in Coconut source)
            return [construct(_coconut_case_kind_5, 0, xs) for xs in cartesian_product(*map(_all_values, parts))]  #758 (line in Coconut source)
        return [  #760 (line in Coconut source)
            construct(kind, i, xs)  #761 (line in Coconut source)
            for i, con in enumerate(constructors(kind))  #762 (line in Coconut source)
            for xs in cartesian_product(*(_all_values(field) for _, field in con.fields))]  #763 (line in Coconut source)


else:  #752 (line in Coconut source)
    @_coconut_match_params('0 kind', {"kind": 'Kind', "return": 'T.List[SBV[T.Any]]'})  #752 (line in Coconut source)
    def _all_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #752 (line in Coconut source)
        """Every value of a kind that only has a few."""  #752 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #752 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #752 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #752 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #752 (line in Coconut source)
        if not _coconut_match_check_4:  #755 (line in Coconut source)
            if _coconut_match_args_len == 1:  #755 (line in Coconut source)
                _coconut_match_temp_81 = _coconut_match_args[0]  #755 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_81, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #755 (line in Coconut source)
                    _coconut_match_temp_82 = _coconut_match_fields(_coconut_match_temp_81, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #755 (line in Coconut source)
                    if _coconut_match_temp_82 is not None:  #755 (line in Coconut source)
                        if not _coconut_match_kwargs:  #755 (line in Coconut source)
                            _coconut_match_check_4 = True  #755 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_82 is None:  #755 (line in Coconut source)
                        _coconut_match_check_4 = None  #755 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_81, KBool, 'KBool', 0, ())  #755 (line in Coconut source)
            if _coconut_match_check_4:  #755 (line in Coconut source)

                return [literalOf(KBool(), x) for x in (False, True)]  #755 (line in Coconut source)

        if not _coconut_match_check_4:  #756 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #756 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #756 (line in Coconut source)
                _coconut_match_temp_83 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #756 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_83, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #756 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_83  #756 (line in Coconut source)
                    _coconut_match_temp_84 = _coconut_match_fields(_coconut_match_temp_83, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #756 (line in Coconut source)
                    if _coconut_match_temp_84 is not None:  #756 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_84[1]  #756 (line in Coconut source)
                        if not _coconut_match_kwargs:  #756 (line in Coconut source)
                            _coconut_match_check_4 = True  #756 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_84 is None:  #756 (line in Coconut source)
                        _coconut_match_check_4 = None  #756 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_83, KBounded, 'KBounded', 2, ())  #756 (line in Coconut source)
            if _coconut_match_check_4:  #756 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #756 (line in Coconut source)
                size = _coconut_match_set_name_size  #756 (line in Coconut source)

                return [literalOf(kind, x) for x in range(2**size)]  #756 (line in Coconut source)

        if not _coconut_match_check_4:  #757 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #757 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #757 (line in Coconut source)
                _coconut_match_temp_85 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #757 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_85, KTuple if TYPE_CHECKING or _coconut_type(KTuple) is _coconut_type else _coconut_checkable(KTuple)):  #757 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_85  #757 (line in Coconut source)
                    _coconut_match_temp_86 = _coconut_match_fields(_coconut_match_temp_85, KTuple, 'KTuple', 1)  # type: _coconut_matched_fields  #757 (line in Coconut source)
                    if _coconut_match_temp_86 is not None:  #757 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_86[0]  #757 (line in Coconut source)
                        if not _coconut_match_kwargs:  #757 (line in Coconut source)
                            _coconut_match_check_4 = True  #757 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_86 is None:  #757 (line in Coconut source)
                        _coconut_match_check_4 = None  #757 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_85, KTuple, 'KTuple', 1, ())  #757 (line in Coconut source)
            if _coconut_match_check_4:  #757 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #757 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #757 (line in Coconut source)

                return [construct(kind, 0, xs) for xs in cartesian_product(*map(_all_values, parts))]  #758 (line in Coconut source)

        if not _coconut_match_check_4:  #760 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #760 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #760 (line in Coconut source)
                _coconut_match_temp_87 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #760 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_87  #760 (line in Coconut source)
                if not _coconut_match_kwargs:  #760 (line in Coconut source)
                    _coconut_match_check_4 = True  #760 (line in Coconut source)
            if _coconut_match_check_4:  #760 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #760 (line in Coconut source)

                return [construct(kind, i, xs)  #761 (line in Coconut source)
                    for i, con in enumerate(constructors(kind))  #762 (line in Coconut source)
                    for xs in cartesian_product(*(_all_values(field) for _, field in con.fields))]  #763 (line in Coconut source)



        if not _coconut_match_check_4:  #752 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _all_values', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #752 (line in Coconut source)




@_coconut_tco  #767 (line in Coconut source)
def _read(array: SBV[T.Any], key: SBV[T.Any]) -> SBV[T.Any]:  #767 (line in Coconut source)
    return _coconut_tail_call_of(make)("select", None, (array, key), T.cast(KArray, array.kind).value)  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #767 (line in Coconut source)


def _unsupported(what: str) -> T.Any:  #771 (line in Coconut source)
    raise Undecided(f"the prelude's own solver doesn't know {what}")  #772 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unsupported)  #771 (line in Coconut source)


def _constants(xs: Word) -> int:  #775 (line in Coconut source)
    return sum((1 for x in xs if abs(x) == 1))  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_constants)  #775 (line in Coconut source)


def _shifted(xs: Word, n: int, left: bool, fill: int) -> Word:  #778 (line in Coconut source)
    return ([fill,] * len(xs) if n >= len(xs)  #779 (line in Coconut source)
        else [*([fill,] * n), *xs[:-n]] if left  #780 (line in Coconut source)
        else [*xs[n:], *([fill,] * n)])  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shifted)  #778 (line in Coconut source)


def _bits_of(x: int, size: int) -> Word:  #785 (line in Coconut source)
    return [1 if x >> i & 1 else -1 for i in range(size)]  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bits_of)  #785 (line in Coconut source)


def _floor(x: T.Any) -> int:  #788 (line in Coconut source)
    return x.numerator // x.denominator  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floor)  #788 (line in Coconut source)


def _scaled(factor: T.Any, x: Sum) -> Sum:  #791 (line in Coconut source)
    return (Sum({}, 0) if factor == 0  #792 (line in Coconut source)
        else Sum(  #793 (line in Coconut source)
            {v: exact(factor * c) for v, c in x.parts.items()}, exact(factor * x.constant)))  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scaled)  #791 (line in Coconut source)


def _plus(x: Sum, y: Sum) -> Sum:  #799 (line in Coconut source)
    _coconut_where_parts_0 = {  #801 (line in Coconut source)
        **x.parts,  #802 (line in Coconut source)
        **{v: exact(x.parts.get(v, 0) + c) for v, c in y.parts.items()}}  #803 (line in Coconut source)


    return Sum({v: c for v, c in _coconut_where_parts_0.items() if c}, exact(x.constant + y.constant))  #800 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plus)  #799 (line in Coconut source)


def _is_whole(x: Sum) -> bool:  #807 (line in Coconut source)
    return all((c.denominator == 1 for c in (*x.parts.values(), x.constant)))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_whole)  #807 (line in Coconut source)


def _sum_key(x: Sum) -> T.Any:  #811 (line in Coconut source)
    return (tuple(sorted(x.parts.items())), x.constant)  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sum_key)  #811 (line in Coconut source)


def _candidates(  #814 (line in Coconut source)
    x: SBV[T.Any],  #815 (line in Coconut source)
    variables: T.Tuple[SBV[T.Any], ...],  #816 (line in Coconut source)
    body: SBV[T.Any]  #817 (line in Coconut source)
    ) -> T.List[SBV[T.Any]]:  #818 (line in Coconut source)
    """
    Values for a variable that something is said to be true of everything for: what it's compared
    with, and what's next to that; or all values if there are only a few.
    """  #822 (line in Coconut source)
    every = few_values(x.kind)  #823 (line in Coconut source)
    if every:  #824 (line in Coconut source)
        return every  #825 (line in Coconut source)
    others = [  #826 (line in Coconut source)
        y  #827 (line in Coconut source)
        for z in inOrder([body,], BINDERS) if z.op in ("<", "<=", "=")  #828 (line in Coconut source)
        for y in (z.args[1],) * (z.args[0] is x) + (z.args[0],) * (z.args[1] is x)  #829 (line in Coconut source)
        if not set(variables) & set(inOrder([y,]))]  #830 (line in Coconut source)
    return list(dict.fromkeys([  #832 (line in Coconut source)
        y for other in others for y in (  #833 (line in Coconut source)
            [other, other - 1, other + 1] if (isinstance)(x.kind, (KBounded, KUnbounded, KReal))  #834 (line in Coconut source)
            else [other,])]))  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_candidates)  #814 (line in Coconut source)


if TYPE_CHECKING:  #840 (line in Coconut source)
    def few_values(kind: Kind) -> T.List[SBV[T.Any]]:  #840 (line in Coconut source)
        """All values of a kind, if there aren't more than 16 of them."""  #840 (line in Coconut source)

        _coconut_case_fields_19 = _coconut_match_fields(None, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #843 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #844 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #847 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(KBool, _coconut.typing.cast(KBool, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #843 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_10):  #843 (line in Coconut source)
            return [FALSE, TRUE]  #843 (line in Coconut source)
        if _coconut.isinstance(kind, KBounded):  #844 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #844 (line in Coconut source)
            _coconut_case_kind_6 = kind  #844 (line in Coconut source)
            if size <= 4:  #844 (line in Coconut source)
                return [literalOf(_coconut_case_kind_6, i) for i in range(2**size)]  #845 (line in Coconut source)
        if _coconut.isinstance(kind, KADT):  #848 (line in Coconut source)
            _coconut_case_kind_7 = _coconut_sentinel  #847 (line in Coconut source)
            if not isRecursive(_coconut_case_kind_7) and len(constructors(_coconut_case_kind_7)) <= 16:  #849 (line in Coconut source)
                return [literalOf(_coconut_case_kind_7, con.make) for con in constructors(_coconut_case_kind_7)  #851 (line in Coconut source)
                    ] if all((not con.fields for con in constructors(_coconut_case_kind_7))) else []  #852 (line in Coconut source)
        return []  #853 (line in Coconut source)


# Operations. Each gets the encoder, the value, and what its arguments are:


else:  #840 (line in Coconut source)
    @_coconut_match_params('0 kind', {"kind": 'Kind', "return": 'T.List[SBV[T.Any]]'})  #840 (line in Coconut source)
    def few_values(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #840 (line in Coconut source)
        """All values of a kind, if there aren't more than 16 of them."""  #840 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #840 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #840 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #840 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #840 (line in Coconut source)
        if not _coconut_match_check_5:  #843 (line in Coconut source)
            if _coconut_match_args_len == 1:  #843 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[0]  #843 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, KBool if TYPE_CHECKING or _coconut_type(KBool) is _coconut_type else _coconut_checkable(KBool)):  #843 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, KBool, 'KBool', 0)  # type: _coconut_matched_fields  #843 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #843 (line in Coconut source)
                        if not _coconut_match_kwargs:  #843 (line in Coconut source)
                            _coconut_match_check_5 = True  #843 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #843 (line in Coconut source)
                        _coconut_match_check_5 = None  #843 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_88, KBool, 'KBool', 0, ())  #843 (line in Coconut source)
            if _coconut_match_check_5:  #843 (line in Coconut source)

                return [FALSE, TRUE]  #843 (line in Coconut source)

        if not _coconut_match_check_5:  #844 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #844 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #844 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #844 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #844 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_90  #844 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #844 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #844 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_91[1]  #844 (line in Coconut source)
                        if not _coconut_match_kwargs:  #844 (line in Coconut source)
                            _coconut_match_check_5 = True  #844 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #844 (line in Coconut source)
                        _coconut_match_check_5 = None  #844 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_90, KBounded, 'KBounded', 2, ())  #844 (line in Coconut source)
            if _coconut_match_check_5:  #844 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #844 (line in Coconut source)
                size = _coconut_match_set_name_size  #844 (line in Coconut source)
                if size <= 4:  #844 (line in Coconut source)

                    return [literalOf(kind, i) for i in range(2**size)]  #845 (line in Coconut source)
                else:  #844 (line in Coconut source)
                    _coconut_match_check_5 = False  #844 (line in Coconut source)

        if not _coconut_match_check_5:  #847 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #847 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #847 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #847 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, KADT if TYPE_CHECKING or _coconut_type(  #847 (line in Coconut source)
                    KADT) is _coconut_type else _coconut_checkable(KADT)):  #848 (line in Coconut source)
                    _coconut_match_set_name_kind = _coconut_match_temp_92  #847 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, KADT, 'KADT', 3)  # type: _coconut_matched_fields  #847 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #847 (line in Coconut source)
                        if not _coconut_match_kwargs:  #847 (line in Coconut source)
                            _coconut_match_check_5 = True  #847 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #847 (line in Coconut source)
                        _coconut_match_check_5 = None  #847 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_92, KADT, 'KADT', 3, ())  #847 (line in Coconut source)
            if _coconut_match_check_5:  #847 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #847 (line in Coconut source)
                if not isRecursive(kind) and len(constructors(kind)) <= 16:  #849 (line in Coconut source)

                    return [literalOf(kind, con.make) for con in constructors(kind)  #851 (line in Coconut source)
                        ] if all((not con.fields for con in constructors(kind))) else []  #852 (line in Coconut source)
                else:  #849 (line in Coconut source)
                    _coconut_match_check_5 = False  #847 (line in Coconut source)

        if not _coconut_match_check_5:  #853 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #853 (line in Coconut source)
            if _coconut_match_args_len == 1:  #853 (line in Coconut source)
                if not _coconut_match_kwargs:  #853 (line in Coconut source)
                    _coconut_match_check_5 = True  #853 (line in Coconut source)
            if _coconut_match_check_5:  #853 (line in Coconut source)

                return []  #853 (line in Coconut source)






        if not _coconut_match_check_5:  #840 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def few_values', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #840 (line in Coconut source)




def _is_signed(x: SBV[T.Any]) -> bool:  #859 (line in Coconut source)
    return (isinstance)(x.kind, KBounded) and x.kind.signed  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_signed)  #859 (line in Coconut source)


@_coconut_tco  #862 (line in Coconut source)
def _compare(self: Encoder, node: SBV[T.Any], x: T.Any, y: T.Any) -> int:  #862 (line in Coconut source)
    below = node.op == "<"  #863 (line in Coconut source)
    if (_coconut.isinstance)(x, Sum):  #864 (line in Coconut source)
        return _coconut_tail_call_of(self.is_at_most)(_plus(x, _scaled(-1, y)), below=below)  #865 (line in Coconut source)
    flipped = _is_signed(node.args[0]) or node.args[0].kind == KUnbounded()  #866 (line in Coconut source)
    (a, b) = ([*x[:-1], -x[-1]], [*y[:-1], -y[-1]]) if flipped else (x, y)  #867 (line in Coconut source)
    return _coconut_tail_call_of(self.less)(a, b, -1 if below else 1)  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compare)  #862 (line in Coconut source)


def _by_bits(  #871 (line in Coconut source)
    on_literals: _coconut.typing.Callable[[Encoder, int, int], int]) -> _coconut.typing.Callable[..., T.Any]:  #872 (line in Coconut source)
    return lambda self, _node, x, y: (  #874 (line in Coconut source)
        on_literals(self, x, y) if (_coconut.isinstance)(x, int)  #875 (line in Coconut source)
        else [on_literals(self, a, b) for a, b in zip(x, y)])  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_by_bits)  #871 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def _add(self: Encoder, node: SBV[T.Any], x: T.Any, y: T.Any) -> T.Any:  #880 (line in Coconut source)
    if (_coconut.isinstance)(x, Sum):  #881 (line in Coconut source)
        return _coconut_tail_call_of(_plus)(x, _scaled(1 if node.op == "+" else -1, y))  #882 (line in Coconut source)
    wide = node.kind == KUnbounded()  #883 (line in Coconut source)
    (a, b) = (  #884 (line in Coconut source)
        (self.widened(x, len(x) + 1), self.widened(y, len(y) + 1)) if wide else (x, y))  #885 (line in Coconut source)
    total = self.add(a, b)[0] if node.op == "+" else self.subtract(a, b)  #887 (line in Coconut source)
    if wide:  #888 (line in Coconut source)
        return _coconut_tail_call_of(self.fitting)(total)  #888 (line in Coconut source)
    return total  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add)  #880 (line in Coconut source)


@_coconut_tco  #891 (line in Coconut source)
def _multiply(self: Encoder, node: SBV[T.Any], x: T.Any, y: T.Any) -> T.Any:  #891 (line in Coconut source)
    if (_coconut.isinstance)(x, Sum):  #892 (line in Coconut source)
        if not x.parts or not y.parts:  #893 (line in Coconut source)
            return _coconut_tail_call_of(self.product)(x, y)  #894 (line in Coconut source)
        # (one of a few numbers times something is one of a few multiples of it)
        (few, other) = node.args if _leaves(node.args[0]) else node.args[::-1]  #896 (line in Coconut source)
        if _leaves(few):  #899 (line in Coconut source)
            return _coconut_tail_call_of(self.encode)(choose(few.args[0], few.args[1] * other, few.args[2] * other))  #898 (line in Coconut source)
        return _coconut_tail_call_of(_product_of)(self, x, y, polynomial(node))  #900 (line in Coconut source)
    if node.kind != KUnbounded():  #902 (line in Coconut source)
        return _coconut_tail_call_of(self.multiply)(x, y)  #903 (line in Coconut source)
    size = 2 * len(x)  #904 (line in Coconut source)
    return _coconut_tail_call_of(self.fitting)(self.multiply(self.widened(x, size), self.widened(y, size)))  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_multiply)  #891 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def _product_of(self: Encoder, x: Sum, y: Sum, terms: _coconut.typing.Optional[Polynomial]) -> Sum:  #908 (line in Coconut source)
    """A product as a sum of products of variables, so that the same ones are found again."""  #909 (line in Coconut source)
    if terms is None:  #910 (line in Coconut source)
        return _coconut_tail_call_of(self.product)(x, y)  #911 (line in Coconut source)
    return reduce(_plus, [  #912 (line in Coconut source)
        _scaled(factor, reduce(self.product, map(self.encode, parts), Sum({}, 1)))  #913 (line in Coconut source)
        for parts, factor in terms.items()]  #914 (line in Coconut source)
        , Sum({}, 0))  #915 (line in Coconut source)


#: a sum of products of values that aren't sums or products themselves, with their factors
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_product_of)  #908 (line in Coconut source)


if TYPE_CHECKING:  #919 (line in Coconut source)
    Polynomial = _coconut.TypeAliasType("Polynomial", 'T.Dict[T.Tuple[SBV[T.Any], ...], T.Any]')  # type: _coconut.typing.TypeAlias  #919 (line in Coconut source)
else:  #919 (line in Coconut source)
    Polynomial = _coconut_type_alias('Polynomial', 'T.Dict[T.Tuple[SBV[T.Any], ...], T.Any]', _coconut.globals())  #919 (line in Coconut source)



def polynomial(x: SBV[T.Any]) -> _coconut.typing.Optional[Polynomial]:  #922 (line in Coconut source)
    """A number as a polynomial, if it isn't too long."""  #923 (line in Coconut source)
    known: T.Dict[SBV[T.Any], _coconut.typing.Optional[Polynomial]] = {}  #924 (line in Coconut source)

    def combined(op: str, a: _coconut.typing.Optional[Polynomial], b: _coconut.typing.Optional[Polynomial]) -> _coconut.typing.Optional[Polynomial]:  #926 (line in Coconut source)
        if a is None or b is None or (op == "*" and len(a) * len(b) > _LONG):  #927 (line in Coconut source)
            return None  #928 (line in Coconut source)
        pairs = ([  #929 (line in Coconut source)
                (tuple(sorted((*p, *q), key=id)), c * d)  #931 (line in Coconut source)
                for p, c in a.items()  #932 (line in Coconut source)
                for q, d in b.items()]  #933 (line in Coconut source)
            if op == "*"  #935 (line in Coconut source)
            else [*a.items(), *((q, d if op == "+" else -d) for q, d in b.items())])  #936 (line in Coconut source)
        total = collectby((_coconut.operator.itemgetter((0))), pairs, (_coconut.operator.itemgetter((1))), reduce_func=(_coconut.operator.add))  #938 (line in Coconut source)
        return {p: c for p, c in total.items() if _wrapped(x.kind, c) != 0}  #939 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(combined, None, lambda: {"str": lambda: str, "_coconut": lambda: _coconut, "Polynomial": lambda: Polynomial})  #926 (line in Coconut source)


    def work(y: SBV[T.Any]) -> None:  #941 (line in Coconut source)
        known[y] = (combined(y.op, known[y.args[0]], known[y.args[1]]) if y.op in _POLYNOMIAL else ({(): _plain(y.info)} if y.info else {}) if y.op == "literal" else {(y,): 1})  # NOQA (only used here)  #942 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"SBV": lambda: SBV, "T": lambda: T})  #941 (line in Coconut source)


    (  #948 (line in Coconut source)
        (consume)(  #952 (line in Coconut source)
        (map)(work,  #951 (line in Coconut source)
        (_arithmetic_order)(x))))  #950 (line in Coconut source)
    return known[x]  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(polynomial)  #922 (line in Coconut source)


_POLYNOMIAL = ("+", "-", "*")  #957 (line in Coconut source)
_LONG = 100  #958 (line in Coconut source)


@_coconut_tco  #961 (line in Coconut source)
def _plain(x: T.Any) -> T.Any:  #961 (line in Coconut source)
    if (_coconut.isinstance)(x, int):  #961 (line in Coconut source)
        return int(x)  #961 (line in Coconut source)
    return _coconut_tail_call_of(exact)(x)  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #961 (line in Coconut source)


def _wrapped(kind: Kind, x: T.Any) -> T.Any:  #964 (line in Coconut source)
    return x % 2**kind.size if (isinstance)(kind, KBounded) else x  #965 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wrapped)  #964 (line in Coconut source)


@_coconut_tco  #968 (line in Coconut source)
def _arithmetic_order(x: SBV[T.Any]) -> T.List[SBV[T.Any]]:  #968 (line in Coconut source)
    """What a number is made of with +, -, and *, with the arguments first."""  #969 (line in Coconut source)
    return _coconut_tail_call_of(inOrder)([x,], outside=_POLYNOMIAL)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arithmetic_order)  #968 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def _equal(self: Encoder, node: SBV[T.Any], x: T.Any, y: T.Any) -> int:  #973 (line in Coconut source)
    """Whether two values are equal, which words can be because of the laws of arithmetic."""  #974 (line in Coconut source)
    if (_coconut.isinstance)(x, list) and any((z.op in _POLYNOMIAL for z in node.args)):  #975 (line in Coconut source)
        if polynomial(node.args[0] - node.args[1]) == {}:  #976 (line in Coconut source)
            return 1  #977 (line in Coconut source)
    return _coconut_tail_call_of(self.same)(x, y)  #978 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_equal)  #973 (line in Coconut source)


def _leaves(x: SBV[T.Any]) -> bool:  #981 (line in Coconut source)
    """Whether a value is one of a few that are known."""  #982 (line in Coconut source)
    return x.op == "literal" or (x.op == "ite" and all(map(_leaves, x.args[1:])))  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaves)  #981 (line in Coconut source)


@_coconut_tco  #986 (line in Coconut source)
def _real_division(self: Encoder, _node: SBV[T.Any], x: Sum, y: Sum) -> Sum:  #986 (line in Coconut source)
    if not y.parts:  #987 (line in Coconut source)
        if y.constant == 0:  #988 (line in Coconut source)
            return Sum({}, 0)  #988 (line in Coconut source)
        return _coconut_tail_call_of(_scaled)(Fraction(1) / y.constant, x)  #988 (line in Coconut source)
    quotient = self.new_number(False)  #989 (line in Coconut source)
    self.search.clause([  #990 (line in Coconut source)
        self.is_zero(y), self.is_zero(_plus(x, _scaled(-1, self.product(quotient, y))))])  #991 (line in Coconut source)
    return quotient  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_real_division)  #986 (line in Coconut source)


@_coconut_tco  #996 (line in Coconut source)
def _whole_division(self: Encoder, node: SBV[T.Any], x: T.Any, y: T.Any) -> T.Any:  #996 (line in Coconut source)
    """Division of words that's rounded toward 0, and that of whole numbers with a remainder that isn't negative."""  #997 (line in Coconut source)
    which = 0 if node.op in ("quot", "ediv") else 1  #998 (line in Coconut source)
    if node.op in ("quot", "rem"):  #999 (line in Coconut source)
        return (  #1000 (line in Coconut source)
            self.signed_divide(x, y) if _is_signed(node) else self.divide(x, y)  #1001 (line in Coconut source)
            )[which]  #1002 (line in Coconut source)
    if (_coconut.isinstance)(x, Sum):  #1003 (line in Coconut source)
        if y.parts:  #1004 (line in Coconut source)
            quotient, rest = self.new_number(True), self.new_number(True)  #1005 (line in Coconut source)
            zero = self.is_zero(y)  #1006 (line in Coconut source)
            self.search.clause([zero, self.is_zero(  #1007 (line in Coconut source)
                _plus(x, _scaled(-1, _plus(self.product(quotient, y), rest))))])  #1008 (line in Coconut source)
            self.search.clause([zero, self.is_at_most(_scaled(-1, rest))])  #1010 (line in Coconut source)
            size = self.pick(self.is_at_most(y), _scaled(-1, y), y)  #1011 (line in Coconut source)
            self.search.clause(  #1012 (line in Coconut source)
                [zero, self.is_at_most(_plus(rest, _scaled(-1, size)), below=True)])  #1013 (line in Coconut source)
            self.search.clause([-zero, self.is_zero(quotient)])  #1015 (line in Coconut source)
            self.search.clause([-zero, self.is_zero(_plus(rest, _scaled(-1, x)))])  #1016 (line in Coconut source)
            return (quotient, rest)[which]  #1017 (line in Coconut source)
        return (  #1018 (line in Coconut source)
            (Sum({}, 0), x) if y.constant == 0 else self.divide_number(x, y.constant)  #1019 (line in Coconut source)
            )[which]  #1020 (line in Coconut source)
    (a, b) = (self.widened(x, len(x) + 1), self.widened(y, len(y) + 1))  #1021 (line in Coconut source)
    (quotient_, rest_) = self.signed_divide(a, b)  #1022 (line in Coconut source)
    # (the remainder has the sign of x, so if that's negative one more of y is taken away)
    off = rest_[-1]  #1024 (line in Coconut source)
    positive = self.add(rest_, [self.both(off, z) for z in self.absolute(b)])[0]  #1025 (line in Coconut source)
    one = [off, *([-1,] * (len(a) - 1))]  #1026 (line in Coconut source)
    fixed = [  #1027 (line in Coconut source)
        self.mux(b[-1], p, m)  #1028 (line in Coconut source)
        for p, m in zip(self.add(quotient_, one)[0], self.subtract(quotient_, one))]  #1029 (line in Coconut source)
    none = -self.any_of(b)  #1031 (line in Coconut source)
    zero_ = [-1,] * len(a)  #1032 (line in Coconut source)
    return _coconut_tail_call_of(self.fitting)(  #1033 (line in Coconut source)
        self.chosen(none, zero_, fixed) if which == 0 else self.chosen(none, a, positive))  #1034 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole_division)  #996 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def _shift(self: Encoder, node: SBV[T.Any], x: Word, y: Word) -> Word:  #1038 (line in Coconut source)
    return _coconut_tail_call_of(self.shift)(  #1039 (line in Coconut source)
        x, y, node.op == "shl", x[-1] if node.op == "shr" and _is_signed(node) else -1)  #1040 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shift)  #1038 (line in Coconut source)


@_coconut_tco  #1044 (line in Coconut source)
def _convert(self: Encoder, node: SBV[T.Any], x: T.Any) -> T.Any:  #1044 (line in Coconut source)
    before, after = node.args[0].kind, node.kind  #1045 (line in Coconut source)
    signed = _is_signed(node.args[0]) or before == KUnbounded()  #1046 (line in Coconut source)
    if (_coconut.isinstance)(x, Sum):  #1047 (line in Coconut source)
        if before == KReal():  #1048 (line in Coconut source)
            whole = _floor_of(self, x)  #1049 (line in Coconut source)
            if after == KUnbounded() and self.width is not None:  #1050 (line in Coconut source)
                few = self.fresh(after)  #1051 (line in Coconut source)
                self.require(self.same(self.number_of(few, True), whole))  #1052 (line in Coconut source)
                return few  #1053 (line in Coconut source)
            if after == KUnbounded():  #1055 (line in Coconut source)
                return whole  #1055 (line in Coconut source)
            return _coconut_tail_call_of(self.bits_of)(whole, _size_of(after))  #1055 (line in Coconut source)
        if (isinstance)(after, (KReal, KUnbounded)):  #1059 (line in Coconut source)
            return x  #1059 (line in Coconut source)
        return _coconut_tail_call_of(self.bits_of)(x, _size_of(after))  #1060 (line in Coconut source)
    if after == KUnbounded() and self.width is not None:  #1062 (line in Coconut source)
        wide = [  #1063 (line in Coconut source)
            *x,  #1064 (line in Coconut source)
            *([x[-1] if signed else -1,] * T.cast(int, self.width)),  #1065 (line in Coconut source)
            x[-1] if signed else -1]  #1066 (line in Coconut source)
        return _coconut_tail_call_of(self.fitting)(wide)  #1068 (line in Coconut source)
    if (isinstance)(after, (KUnbounded, KReal)):  #1069 (line in Coconut source)
        return _coconut_tail_call_of(self.number_of)(x, signed)  #1070 (line in Coconut source)
    size = _size_of(after)  #1071 (line in Coconut source)
    return [*x, *([x[-1] if signed else -1,] * size)][:size]  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #1044 (line in Coconut source)


def _floor_of(self: Encoder, x: Sum) -> Sum:  #1075 (line in Coconut source)
    """The whole number below a number."""  #1076 (line in Coconut source)
    if not x.parts:  #1077 (line in Coconut source)
        return Sum({}, _floor(x.constant))  #1078 (line in Coconut source)
    key = ("floor", _sum_key(x))  #1079 (line in Coconut source)
    if key not in self.products:  #1080 (line in Coconut source)
        new = self.new_number(True)  #1081 (line in Coconut source)
        self.products[key] = new  # NOQA (a cache)  #1082 (line in Coconut source)
        gap = _plus(x, _scaled(-1, new))  #1083 (line in Coconut source)
        self.require(self.is_at_most(_scaled(-1, gap)))  #1084 (line in Coconut source)
        self.require(self.is_at_most(_plus(gap, Sum({}, -1)), below=True))  #1085 (line in Coconut source)
    return self.products[key]  #1086 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_floor_of)  #1075 (line in Coconut source)


if TYPE_CHECKING:  #1089 (line in Coconut source)
    @_coconut_tco  #1089 (line in Coconut source)
    def _size_of(kind: Kind) -> int:  #1089 (line in Coconut source)

        _coconut_case_fields_22 = _coconut_match_fields(None, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
        if _coconut.isinstance(kind, KBounded):  #1091 (line in Coconut source)
            size = _coconut.data_fields_tuple(_coconut.fields_of(KBounded)(kind))[1]  #1091 (line in Coconut source)
            return size  #1091 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(KChar, _coconut.typing.cast(KChar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #1092 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_11):  #1092 (line in Coconut source)
            return _CHAR  #1092 (line in Coconut source)
        return _unsupported(f"conversions to {symbolicKind(kind)} values")  #1093 (line in Coconut source)


else:  #1089 (line in Coconut source)
    @_coconut_tco  #1089 (line in Coconut source)
    @_coconut_match_params('0 kind', {"kind": 'Kind', "return": 'int'})  #1089 (line in Coconut source)
    def _size_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1089 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #1089 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1089 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1089 (line in Coconut source)
        if not _coconut_match_check_6:  #1091 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1091 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[0]  #1091 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, KBounded if TYPE_CHECKING or _coconut_type(KBounded) is _coconut_type else _coconut_checkable(KBounded)):  #1091 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, KBounded, 'KBounded', 2)  # type: _coconut_matched_fields  #1091 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #1091 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_95[1]  #1091 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1091 (line in Coconut source)
                            _coconut_match_check_6 = True  #1091 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #1091 (line in Coconut source)
                        _coconut_match_check_6 = None  #1091 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_94, KBounded, 'KBounded', 2, ())  #1091 (line in Coconut source)
            if _coconut_match_check_6:  #1091 (line in Coconut source)
                size = _coconut_match_set_name_size  #1091 (line in Coconut source)

                return size  #1091 (line in Coconut source)

        if not _coconut_match_check_6:  #1092 (line in Coconut source)
            if _coconut_match_args_len == 1:  #1092 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[0]  #1092 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, KChar if TYPE_CHECKING or _coconut_type(KChar) is _coconut_type else _coconut_checkable(KChar)):  #1092 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, KChar, 'KChar', 0)  # type: _coconut_matched_fields  #1092 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #1092 (line in Coconut source)
                        if not _coconut_match_kwargs:  #1092 (line in Coconut source)
                            _coconut_match_check_6 = True  #1092 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #1092 (line in Coconut source)
                        _coconut_match_check_6 = None  #1092 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_96, KChar, 'KChar', 0, ())  #1092 (line in Coconut source)
            if _coconut_match_check_6:  #1092 (line in Coconut source)

                return _CHAR  #1092 (line in Coconut source)

        if not _coconut_match_check_6:  #1093 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("kind" in _coconut_match_kwargs)):  #1093 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("kind")  #1093 (line in Coconut source)
                _coconut_match_set_name_kind = _coconut_match_temp_98  #1093 (line in Coconut source)
                if not _coconut_match_kwargs:  #1093 (line in Coconut source)
                    _coconut_match_check_6 = True  #1093 (line in Coconut source)
            if _coconut_match_check_6:  #1093 (line in Coconut source)
                kind = _coconut_match_set_name_kind  #1093 (line in Coconut source)

                return _coconut_tail_call_of(_unsupported)(f"conversions to {symbolicKind(kind)} values")  #1093 (line in Coconut source)



        if not _coconut_match_check_6:  #1089 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _size_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_4)  #1089 (line in Coconut source)




@_coconut_tco  #1096 (line in Coconut source)
def _make(self: Encoder, node: SBV[T.Any], *args: T.Any) -> Parts:  #1096 (line in Coconut source)
    if (isinstance)(node.kind, KTuple):  #1097 (line in Coconut source)
        return Parts([], [list(args),])  #1098 (line in Coconut source)
    if isRecursive(node.kind):  #1099 (line in Coconut source)
        return _coconut_tail_call_of(_unsupported)(f"{symbolicKind(node.kind)} values")  #1100 (line in Coconut source)
    cons = constructors(node.kind)  #1101 (line in Coconut source)
    return Parts(_bits_of(node.info, (len(cons) - 1).bit_length()), [  #1102 (line in Coconut source)
        list(args) if i == node.info else [self.fresh(field) for _, field in con.fields]  #1103 (line in Coconut source)
        for i, con in enumerate(cons)])  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_make)  #1096 (line in Coconut source)


def _get(self: Encoder, node: SBV[T.Any], x: Parts) -> T.Any:  #1108 (line in Coconut source)
    return x.fields[node.info[0]][node.info[1]]  #1109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #1108 (line in Coconut source)


@_coconut_tco  #1112 (line in Coconut source)
def _weigh(self: Encoder, node: SBV[T.Any], *args: int) -> int:  #1112 (line in Coconut source)
    _coconut_where_op_0, _coconut_where_weights_0, _coconut_where_limit_0 = node.info  #1117 (line in Coconut source)

    # (a condition with a negative weight is its opposite with a positive one)
    @_coconut_tco  #1120 (line in Coconut source)
    def _coconut_where_within_0(sign: int) -> int:  #1120 (line in Coconut source)
        return _coconut_tail_call_of(self.at_most_weighed)(  #1121 (line in Coconut source)
            [(abs(w), x if sign * w > 0 else -x) for w, x in zip(_coconut_where_weights_0, args)],  #1122 (line in Coconut source)
            sign * _coconut_where_limit_0 - sum((min(sign * w, 0) for w in _coconut_where_weights_0)))  #1123 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_within_0, None, lambda: {"int": lambda: int})  #1120 (line in Coconut source)


    _coconut_where_upper_0 = _coconut_partial(_coconut_where_within_0, 1)  #1126 (line in Coconut source)
    _coconut_where_lower_0 = _coconut_partial(_coconut_where_within_0, -1)  #1127 (line in Coconut source)


    if _coconut_where_op_0 == "==":  #1113 (line in Coconut source)
        return _coconut_tail_call_of(self.both)(_coconut_where_upper_0(), _coconut_where_lower_0())  #1113 (line in Coconut source)
    if _coconut_where_op_0 == "<=":  #1114 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_upper_0)()  #1114 (line in Coconut source)
    return _coconut_tail_call_of(_coconut_where_lower_0)()  #1114 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weigh)  #1112 (line in Coconut source)


def _exists(self: Encoder, node: SBV[T.Any], *_args: T.Any) -> int:  #1130 (line in Coconut source)
    return -self.encode(make("forall", node.info, (~node.args[0],), KBool()))  #1131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_exists)  #1130 (line in Coconut source)


_OPERATIONS: T.Mapping[str, T.Any] = _coconut_frozendict({"literal": lambda self, x: self.constant(x.kind, x.info),  #1134 (line in Coconut source)
    "variable": lambda self, x: self.fresh(x.kind),  #1136 (line in Coconut source)
    "unknown": lambda self, x, _: self.fresh(x.kind),  #1137 (line in Coconut source)
    "not": lambda _self, _node, x: -x if (_coconut.isinstance)(x, int) else [-y for y in x],  #1138 (line in Coconut source)
    "and": _by_bits(Encoder.both),  #1139 (line in Coconut source)
    "or": _by_bits(Encoder.either),  #1140 (line in Coconut source)
    "xor": _by_bits(Encoder.differ),  #1141 (line in Coconut source)
    "ite": lambda self, _node, test, yes, no: self.chosen(test, yes, no),  #1142 (line in Coconut source)
    "=": _equal,  #1143 (line in Coconut source)
    "<": _compare,  #1144 (line in Coconut source)
    "<=": _compare,  #1145 (line in Coconut source)
    "+": _add,  #1146 (line in Coconut source)
    "-": _add,  #1147 (line in Coconut source)
    "*": _multiply,  #1148 (line in Coconut source)
    "/": _real_division,  #1149 (line in Coconut source)
    "quot": _whole_division,  #1150 (line in Coconut source)
    "rem": _whole_division,  #1151 (line in Coconut source)
    "ediv": _whole_division,  #1152 (line in Coconut source)
    "emod": _whole_division,  #1153 (line in Coconut source)
    "shl": _shift,  #1154 (line in Coconut source)
    "shr": _shift,  #1155 (line in Coconut source)
    "rotate": lambda _self, node, x: [*x[len(x) - node.info:], *x[:len(x) - node.info]],  #1156 (line in Coconut source)
    "extract": lambda _self, node, x: x[node.info[1]:node.info[0] + 1],  #1157 (line in Coconut source)
    "join": lambda _self, _node, x, y: [*y, *x],  #1158 (line in Coconut source)
    "convert": _convert,  #1159 (line in Coconut source)
    "make": _make,  #1160 (line in Coconut source)
    "get": _get,  #1161 (line in Coconut source)
    "is": lambda self, node, x: self.has_tag(x.tag, node.info),  #1162 (line in Coconut source)
    "app": lambda self, node, *args: self.apply(node.info, node, list(args)),  #1163 (line in Coconut source)
    "select": lambda self, node, *_: self.read(node),  #1164 (line in Coconut source)
    "forall": lambda self, node, *_: self.for_all(node),  #1165 (line in Coconut source)
    "exists": _exists,  #1166 (line in Coconut source)
    "weighed": _weigh,  #1167 (line in Coconut source)
    "label": lambda _self, _node, x: x,  #1168 (line in Coconut source)
    "assert": lambda _self, _node, _test, x: x})  #1169 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #1134 (line in Coconut source)


__all__ = ["Encoder", "Opaque", "Parts", "Quantified", "Sum", "few_values"]  #1173 (line in Coconut source)
