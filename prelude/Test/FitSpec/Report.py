#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x775bcae8

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Test/FitSpec/Report.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.FitSpec.Report: what FitSpec has to say about a set of properties.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Nothing  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.Data.Maybe import maybe  #10 (line in Coconut source)
from prelude.System.IO import IO  #11 (line in Coconut source)
from prelude.System.IO import putStr  #11 (line in Coconut source)
from prelude.Test.FitSpec.Engine import complete  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Conjecture  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import conjectures  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import getResultsExtraTimeout  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import minimal  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Properties  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertiesCE  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import propertiesNTests  #12 (line in Coconut source)
from prelude.Test.FitSpec.Engine import Result  #12 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import beside  #23 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import headToUpper  #23 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import showEach  #23 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import showQuantity  #23 (line in Coconut source)
from prelude.Test.FitSpec.PrettyPrint import table  #23 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantAsTuple  #30 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantBindings  #30 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantDefinition  #30 (line in Coconut source)
from prelude.Test.FitSpec.ShowMutable import showMutantNested  #30 (line in Coconut source)


class _coconut_union_ShowMutantAs(_coconut.union_base):  #38 (line in Coconut source)
    """
    data ShowMutantAs = Tuple | NestedTuple | Definition | Bindings
    """  #41 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Tuple], _coconut.typing.Type[NestedTuple], _coconut.typing.Type[Definition], _coconut.typing.Type[Bindings]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ShowMutantAs]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('Tuple', 'NestedTuple', 'Definition', 'Bindings')  #38 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ShowMutantAs = _coconut.class_named(_coconut_py_str('ShowMutantAs'))(_coconut_union_ShowMutantAs)  #38 (line in Coconut source)
class Tuple(_coconut_union_ShowMutantAs, _coconut.collections.namedtuple("Tuple", ()), _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ()  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)

class NestedTuple(_coconut_union_ShowMutantAs, _coconut.collections.namedtuple("NestedTuple", ()), _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ()  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)

class Definition(_coconut_union_ShowMutantAs, _coconut.collections.namedtuple("Definition", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Bindings(_coconut_union_ShowMutantAs, _coconut.collections.namedtuple("Bindings", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)



if TYPE_CHECKING:  #38 (line in Coconut source)
    ShowMutantAs: _coconut.typing.TypeAlias = Tuple | NestedTuple | Definition | Bindings  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_ShowMutantAs.__union_variants__ = (Tuple, NestedTuple, Definition, Bindings)  #38 (line in Coconut source)
    _coconut_union_ShowMutantAs.__union__ = _coconut_union_ShowMutantAs  #38 (line in Coconut source)
    ShowMutantAs = _coconut_union_ShowMutantAs  #38 (line in Coconut source)

class Args(_coconut.NamedTuple("Args", [("nMutants", 'int'), ("nTests", 'int'), ("timeout", 'float'), ("names", '_coconut.typing.Sequence[str]'), ("verbose", 'bool'), ("showMutantAs", 'ShowMutantAs'), ("rows", '_coconut.typing.Optional[int]'), ("extra", '_coconut.typing.Sequence[str]')])):  #48 (line in Coconut source)
    """
    data Args = Args { nMutants :: Int, … }
    -- how many mutants and tests to start with, and how many seconds to go on
    --  with more (0 is not at all); names are what functions are called, such
    --  as "sort xs" or "x + y"; rows is how many mutants to show
    """  #63 (line in Coconut source)


    #: args :: Args
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('nMutants', 'nTests', 'timeout', 'names', 'verbose', 'showMutantAs', 'rows', 'extra')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        nMutants: int  #48 (line in Coconut source)
        nTests: int  #48 (line in Coconut source)
        timeout: float  #48 (line in Coconut source)
        names: _coconut.typing.Sequence[str]  #48 (line in Coconut source)
        verbose: bool  #48 (line in Coconut source)
        showMutantAs: ShowMutantAs  #48 (line in Coconut source)
        rows: _coconut.typing.Optional[int]  #48 (line in Coconut source)
        extra: _coconut.typing.Sequence[str]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nMutants, nTests, timeout, names, verbose, showMutantAs, rows, extra,) = _coconut.data_field_getters(8)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        nMutants: int=500,  #49 (line in Coconut source)
        nTests: int=1000,  #50 (line in Coconut source)
        timeout: float=5,  #51 (line in Coconut source)
        names: _coconut.typing.Sequence[str]=(),  #52 (line in Coconut source)
        verbose: bool=False,  #53 (line in Coconut source)
        showMutantAs: ShowMutantAs=Tuple(),  #54 (line in Coconut source)
        rows: _coconut.typing.Optional[int]=None,  #55 (line in Coconut source)
        extra: _coconut.typing.Sequence[str]=()):  #56 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (nMutants, nTests, timeout, names, verbose, showMutantAs, rows, extra))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7]}  #48 (line in Coconut source)
        _field_defaults = {"nMutants": __new__.__defaults__[0], "nTests": __new__.__defaults__[1], "timeout": __new__.__defaults__[2], "names": __new__.__defaults__[3], "verbose": __new__.__defaults__[4], "showMutantAs": __new__.__defaults__[5], "rows": __new__.__defaults__[6], "extra": __new__.__defaults__[7]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nMutants', 'nTests', 'timeout', 'names', 'verbose', 'showMutantAs', 'rows', 'extra'))  #48 (line in Coconut source)

args: Args = Args()  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def fixargs(nMutants: int, nTests: int) -> Args:  #70 (line in Coconut source)
    """
    fixargs :: Int -> Int -> Args
    -- exactly this many mutants and tests
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(args._replace)(nMutants=nMutants, nTests=nTests, timeout=0)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fixargs)  #70 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def report(f: T.Any, properties: Properties, tp: T.Any=None) -> IO[Unit]:  #78 (line in Coconut source)
    """
    report :: (Mutable a, ShowMutable a) => a -> (a -> [Property]) -> IO ()
    -- says which properties are missing or too many. f is a function, or a
    --  tuple of them, whose type is needed if its parameters have none
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(reportWith)(args, f, properties, tp)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #78 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def reportWith(  #87 (line in Coconut source)
    args: Args,  #88 (line in Coconut source)
    f: T.Any,  #89 (line in Coconut source)
    properties: Properties,  #90 (line in Coconut source)
    tp: T.Any=None  #91 (line in Coconut source)
    ) -> IO[Unit]:  #92 (line in Coconut source)
    """
    reportWith :: (Mutable a, ShowMutable a) => Args -> a -> (a -> [Property]) -> IO ()
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(reportWithExtra)([], args, f, properties, tp)  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportWith)  #87 (line in Coconut source)


@do  #99 (line in Coconut source)
@_coconut_lazy_annotated  #100 (line in Coconut source)
async def reportWithExtra(  #100 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #101 (line in Coconut source)
    args: Args,  #102 (line in Coconut source)
    f: T.Any,  #103 (line in Coconut source)
    properties: Properties,  #104 (line in Coconut source)
    tp: T.Any=None  #105 (line in Coconut source)
    ) -> IO[Unit]:  #106 (line in Coconut source)
    """
    reportWithExtra :: (Mutable a, ShowMutable a) => [a] -> Args -> a -> (a -> [Property]) -> IO ()
    -- with these mutants too
    """  #110 (line in Coconut source)
    _coconut_case_match_to_0 = propertiesCE(args.nTests, properties(f))  #111 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #112 (line in Coconut source)
    if TYPE_CHECKING:  #112 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #112 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #112 (line in Coconut source)
        found = _coconut.unmatched  #112 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #112 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #112 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #112 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_0[0]  #112 (line in Coconut source)
            _coconut_case_match_check_0 = True  #112 (line in Coconut source)
    if _coconut_case_match_check_0:  #112 (line in Coconut source)
        found = _coconut_match_set_name_found  #112 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #112 (line in Coconut source)
        await putStr(  #113 (line in Coconut source)
            "ERROR: The original function-set does not follow property set for "  #114 (line in Coconut source)
            + f"{args.nTests} tests\nCounter-example to property {found}\nAborting.\n")  #115 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #117 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #117 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #117 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #117 (line in Coconut source)
                _coconut_case_match_check_0 = True  #117 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #117 (line in Coconut source)
            await putStr(_reported(extra, args, f, properties, tp))  #118 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #111 (line in Coconut source)
        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #111 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #111 (line in Coconut source)
                _coconut.match_already_handled()  #111 (line in Coconut source)
            else:  #111 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #111 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #111 (line in Coconut source)

    return pure(())  #119 (line in Coconut source)



def _reported(  #122 (line in Coconut source)
    extra: _coconut.typing.Sequence[T.Any],  #123 (line in Coconut source)
    args: Args,  #124 (line in Coconut source)
    f: T.Any,  #125 (line in Coconut source)
    properties: Properties,  #126 (line in Coconut source)
    tp: T.Any  #127 (line in Coconut source)
    ) -> str:  #128 (line in Coconut source)
    _coconut_where_results_0 = getResultsExtraTimeout(  #138 (line in Coconut source)
        args.timeout, extra, f, properties, args.nMutants, args.nTests, tp)  #139 (line in Coconut source)
    _coconut_where_most_0 = _coconut_where_results_0[0].maxTests  #141 (line in Coconut source)
    _coconut_where_counts_0 = propertiesNTests(_coconut_where_most_0, properties(f))  #142 (line in Coconut source)
    _coconut_where_tests_end_0 = propertiesNTests(_coconut_where_most_0 + 1, properties(f)) == _coconut_where_counts_0  #143 (line in Coconut source)
    _coconut_where_mutants_end_0 = _coconut_where_results_0[0].mutantsExhausted  #144 (line in Coconut source)
    _coconut_where_apparent_0 = "" if _coconut_where_tests_end_0 and _coconut_where_mutants_end_0 else "apparent "  #145 (line in Coconut source)
    _coconut_where_shown_0 = lambda new: _SHOWN[type(args.showMutantAs)](args.names, f, new, tp)  #146 (line in Coconut source)


    return (  #129 (line in Coconut source)
        headToUpper(f"{_coconut_where_apparent_0}{qualifyCM(_coconut_where_results_0)} specification based on\n")  #130 (line in Coconut source)
        + showNumberOfTestsAndMutants(  #131 (line in Coconut source)
            _coconut_where_tests_end_0, _coconut_where_mutants_end_0, _coconut_where_counts_0, _coconut_where_results_0[0].totalMutants)  #132 (line in Coconut source)
        + "\n"  #134 (line in Coconut source)
        + (_detailed if args.verbose else _summary)(args.rows, _coconut_where_shown_0, _coconut_where_results_0)  #135 (line in Coconut source)
        + "\n")  #136 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reported)  #122 (line in Coconut source)


_SHOWN: T.Mapping[T.Any, _coconut.typing.Callable[..., str]] = {  #149 (line in Coconut source)
    Tuple: showMutantAsTuple,  #150 (line in Coconut source)
    NestedTuple: showMutantNested,  #151 (line in Coconut source)
    Definition: showMutantDefinition,  #152 (line in Coconut source)
    Bindings: showMutantBindings}  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


def _summary(rows: _coconut.typing.Optional[int], shown: _coconut.typing.Callable[[T.Any], str], results: _coconut.typing.Sequence[Result[T.Any]]) -> str:  #157 (line in Coconut source)
    """
    showResults :: Maybe Int -> (a -> String) -> [Result a] -> String
    """  #160 (line in Coconut source)
    _coconut_where_found_0 = showConjectures(False, results)  #168 (line in Coconut source)


    return (  #161 (line in Coconut source)
        f"{results[0].nSurvivors} survivors ({results[0].score}% killed)"  #162 (line in Coconut source)
        + _some_mutants([*map(shown, results[0].survivors[:(1 if rows is None else rows)]),])  #163 (line in Coconut source)
        + "\napparent minimal property subsets:  "  #164 (line in Coconut source)
        + " ".join(map(showPropertySet, results[0].sets)) + "\n"  #165 (line in Coconut source)
        + ((beside)("conjectures:  ", _coconut_where_found_0) if _coconut_where_found_0 else "No conjectures.\n"))  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_summary)  #157 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    def _some_mutants(shown: _coconut.typing.Sequence[str]) -> str:  #171 (line in Coconut source)

        _coconut.must_not_be_text(_coconut.matched_text((shown,)))  #173 (line in Coconut source)
        if _coconut.isinstance(shown, _coconut.abc.Sequence) and not _coconut.isinstance(shown, (_coconut.str, _coconut.bytes)) and _coconut.len(shown) == 0:  #173 (line in Coconut source)
            return ".\n"  #173 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((shown,)))  #174 (line in Coconut source)
        if _coconut.isinstance(shown, _coconut.abc.Sequence) and not _coconut.isinstance(shown, (_coconut.str, _coconut.bytes)) and _coconut.len(shown) == 1:  #174 (line in Coconut source)
            _coconut_case_shown_0 = shown[0]  # pyright: ignore[reportGeneralTypeIssues]  #174 (line in Coconut source)
            return ", smallest:\n" + ((beside)("  ", _coconut_case_shown_0))  #174 (line in Coconut source)
        return f", {len(shown)} smallest:\n" + ((beside)("  ", "\n".join(shown)))  #175 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_match_params('0 shown', {"shown": '_coconut.typing.Sequence[str]', "return": 'str'})  #171 (line in Coconut source)
    def _some_mutants(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if not TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #173 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #173 (line in Coconut source)
                if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #173 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 0):  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
                if _coconut_match_check_0:  #173 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #173 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)

                    return ".\n"  #173 (line in Coconut source)

        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #174 (line in Coconut source)
                if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #174 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 1):  #174 (line in Coconut source)
                        _coconut_match_set_name_shown = _coconut_match_temp_3[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
                if _coconut_match_check_0:  #174 (line in Coconut source)
                    shown = _coconut_match_set_name_shown  #174 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #174 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case([shown])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)

                    return ", smallest:\n" + ((beside)("  ", shown))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("shown" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("shown")  #175 (line in Coconut source)
                _coconut_match_set_name_shown = _coconut_match_temp_4  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                shown = _coconut_match_set_name_shown  #175 (line in Coconut source)

                return f", {len(shown)} smallest:\n" + ((beside)("  ", "\n".join(shown)))  #175 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _some_mutants', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




def _detailed(rows: _coconut.typing.Optional[int], shown: _coconut.typing.Callable[[T.Any], str], results: _coconut.typing.Sequence[Result[T.Any]]) -> str:  #178 (line in Coconut source)
    """
    showDetailedResults :: Maybe Int -> (a -> String) -> [Result a] -> String
    """  #181 (line in Coconut source)
    _coconut_where_found_1 = showConjectures(True, results)  #186 (line in Coconut source)
    _coconut_where_lines_0 = [[  #187 (line in Coconut source)
            "Property\n sets",  #189 (line in Coconut source)
            "#Survivors\n (%Killed)",  #190 (line in Coconut source)
            "Smallest or simplest\n surviving mutant"], *(  #191 (line in Coconut source)
            row  #194 (line in Coconut source)
            for r in _coconut_iter_getitem(results, _coconut.slice(None, rows))  #195 (line in Coconut source)
            for row in (  #196 (line in Coconut source)
                ["\n",], [  #197 (line in Coconut source)
                    " ".join(map(showPropertySet, r.sets)),  #199 (line in Coconut source)
                    f"{r.nSurvivors} ({r.score}%)",  #200 (line in Coconut source)
                    maybe("", shown, r.smallestSurvivor)]))]  #201 (line in Coconut source)


    return (  #182 (line in Coconut source)
        table("   ", _coconut_where_lines_0) + "\n"  #183 (line in Coconut source)
        + (f"Conjectures:\n{_coconut_where_found_1}" if _coconut_where_found_1 else "No conjectures.\n"))  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detailed)  #178 (line in Coconut source)


def showNumberOfTestsAndMutants(  #208 (line in Coconut source)
    testsExhausted: bool,  #209 (line in Coconut source)
    mutantsExhausted: bool,  #210 (line in Coconut source)
    counts: _coconut.typing.Sequence[int],  #211 (line in Coconut source)
    nMutants: int  #212 (line in Coconut source)
    ) -> str:  #213 (line in Coconut source)
    """
    showNumberOfTestsAndMutants :: Bool -> Bool -> [Int] -> Int -> Bool -> String
    """  #216 (line in Coconut source)
    return (  #217 (line in Coconut source)
        "".join(  #218 (line in Coconut source)
            [f"{showQuantity(n, 'test case')} for {showEach('property', numbers)}\n"  #219 (line in Coconut source)
            for n, numbers in sorted(  #220 (line in Coconut source)
                collectby(  #221 (line in Coconut source)
                    _coconut.operator.itemgetter((0)), zip(counts, range(1, len(counts) + 1)), value_func=_coconut.operator.itemgetter((1))  #222 (line in Coconut source)
                ).items())])  #223 (line in Coconut source)
        + ("(test cases exhausted)\n" if testsExhausted else "")  #226 (line in Coconut source)
        + f"for each of {showQuantity(nMutants, 'mutant variation')}"  #227 (line in Coconut source)
        + (" (exhausted).\n" if mutantsExhausted else ".\n"))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showNumberOfTestsAndMutants)  #208 (line in Coconut source)


def showPropertySet(numbers: _coconut.typing.Sequence[int]) -> str:  #232 (line in Coconut source)
    """
    showPropertySet :: Show i => [i] -> String
    """  #235 (line in Coconut source)
    return "{" + ",".join(_coconut.map(str, numbers)) + "}"  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showPropertySet)  #232 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def showConjectures(veryWeak: bool, results: _coconut.typing.Sequence[Result[T.Any]]) -> str:  #239 (line in Coconut source)
    """
    showConjectures :: Bool -> [Result a] -> String
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(table)(  #243 (line in Coconut source)
        " ", [  #244 (line in Coconut source)
            showConjecture(c) for c in conjectures(results)  #246 (line in Coconut source)
            if veryWeak or c.cnKilled != 0 and c.cnSurvivors != 0])  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showConjectures)  #239 (line in Coconut source)


def showConjecture(c: Conjecture) -> _coconut.typing.Sequence[str]:  #252 (line in Coconut source)
    """
    showConjecture :: Conjecture -> [String]
    """  #255 (line in Coconut source)
    return [  #256 (line in Coconut source)
        showPropertySet(c.cleft),  #257 (line in Coconut source)
        " = " if c.isEq else "==>",  #258 (line in Coconut source)
        showPropertySet(c.cright),  #259 (line in Coconut source)
        "   ",  #260 (line in Coconut source)
        f"{c.cscore}% killed",  #261 (line in Coconut source)
        _meaning(min(c.cscore, 100 - c.cscore))]  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(showConjecture)  #252 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    def _meaning(distance: int) -> str:  #266 (line in Coconut source)
        """How likely a conjecture is, by how far it is from 0% or 100%."""  #266 (line in Coconut source)

        if distance < 1:  #269 (line in Coconut source)
            _coconut_case_n_0 = distance  #269 (line in Coconut source)
            return "(very weak)"  #269 (line in Coconut source)
        if distance < 11:  #270 (line in Coconut source)
            _coconut_case_n_1 = distance  #270 (line in Coconut source)
            return "(weak)"  #270 (line in Coconut source)
        if distance < 33:  #271 (line in Coconut source)
            _coconut_case_n_2 = distance  #271 (line in Coconut source)
            return "(mild)"  #271 (line in Coconut source)
        return "(strong)"  #272 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_match_params('1 distance', {"distance": 'int', "return": 'str'})  #266 (line in Coconut source)
    def _meaning(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """How likely a conjecture is, by how far it is from 0% or 100%."""  #266 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #266 (line in Coconut source)
        if not _coconut_match_check_1:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #269 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_5  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                n = _coconut_match_set_name_n  #269 (line in Coconut source)
                if n < 1:  #269 (line in Coconut source)

                    return "(very weak)"  #269 (line in Coconut source)
                else:  #269 (line in Coconut source)
                    _coconut_match_check_1 = False  #269 (line in Coconut source)

        if not _coconut_match_check_1:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #270 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #270 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_6  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_1 = True  #270 (line in Coconut source)
            if _coconut_match_check_1:  #270 (line in Coconut source)
                n = _coconut_match_set_name_n  #270 (line in Coconut source)
                if n < 11:  #270 (line in Coconut source)

                    return "(weak)"  #270 (line in Coconut source)
                else:  #270 (line in Coconut source)
                    _coconut_match_check_1 = False  #270 (line in Coconut source)

        if not _coconut_match_check_1:  #271 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #271 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)):  #271 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #271 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_7  #271 (line in Coconut source)
                if not _coconut_match_kwargs:  #271 (line in Coconut source)
                    _coconut_match_check_1 = True  #271 (line in Coconut source)
            if _coconut_match_check_1:  #271 (line in Coconut source)
                n = _coconut_match_set_name_n  #271 (line in Coconut source)
                if n < 33:  #271 (line in Coconut source)

                    return "(mild)"  #271 (line in Coconut source)
                else:  #271 (line in Coconut source)
                    _coconut_match_check_1 = False  #271 (line in Coconut source)

        if not _coconut_match_check_1:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 1:  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_1 = True  #272 (line in Coconut source)
            if _coconut_match_check_1:  #272 (line in Coconut source)

                return "(strong)"  #272 (line in Coconut source)



        if _coconut_match_check_1 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _meaning', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




if TYPE_CHECKING:  #275 (line in Coconut source)
    def _qualified(isComplete: bool, isMinimal: bool) -> str:  #275 (line in Coconut source)

        if _coconut.isinstance(isComplete, _coconut.bool) and isComplete is True and _coconut.isinstance(isMinimal, _coconut.bool) and isMinimal is True:  #277 (line in Coconut source)
            return "complete and minimal"  #277 (line in Coconut source)
        if _coconut.isinstance(isComplete, _coconut.bool) and isComplete is True and _coconut.isinstance(isMinimal, _coconut.bool) and isMinimal is False:  #278 (line in Coconut source)
            return "complete but non-minimal"  #278 (line in Coconut source)
        if _coconut.isinstance(isComplete, _coconut.bool) and isComplete is False and _coconut.isinstance(isMinimal, _coconut.bool) and isMinimal is True:  #279 (line in Coconut source)
            return "minimal but incomplete"  #279 (line in Coconut source)
        return "incomplete and non-minimal"  #280 (line in Coconut source)


else:  #275 (line in Coconut source)
    @_coconut_match_params('2 isComplete, isMinimal', {"isComplete": 'bool', "isMinimal": 'bool', "return": 'str'})  #275 (line in Coconut source)
    def _qualified(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_2:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2:  #277 (line in Coconut source)
                if (_coconut_match_args[0] is True) and (_coconut_match_args[1] is True):  #277 (line in Coconut source)
                    if not _coconut_match_kwargs:  #277 (line in Coconut source)
                        _coconut_match_check_2 = True  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)

                return "complete and minimal"  #277 (line in Coconut source)

        if not _coconut_match_check_2:  #278 (line in Coconut source)
            if _coconut_match_args_len == 2:  #278 (line in Coconut source)
                if (_coconut_match_args[0] is True) and (_coconut_match_args[1] is False):  #278 (line in Coconut source)
                    if not _coconut_match_kwargs:  #278 (line in Coconut source)
                        _coconut_match_check_2 = True  #278 (line in Coconut source)
            if _coconut_match_check_2:  #278 (line in Coconut source)

                return "complete but non-minimal"  #278 (line in Coconut source)

        if not _coconut_match_check_2:  #279 (line in Coconut source)
            if _coconut_match_args_len == 2:  #279 (line in Coconut source)
                if (_coconut_match_args[0] is False) and (_coconut_match_args[1] is True):  #279 (line in Coconut source)
                    if not _coconut_match_kwargs:  #279 (line in Coconut source)
                        _coconut_match_check_2 = True  #279 (line in Coconut source)
            if _coconut_match_check_2:  #279 (line in Coconut source)

                return "minimal but incomplete"  #279 (line in Coconut source)

        if not _coconut_match_check_2:  #280 (line in Coconut source)
            if _coconut_match_args_len == 2:  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_match_check_2:  #280 (line in Coconut source)

                return "incomplete and non-minimal"  #280 (line in Coconut source)



        if _coconut_match_check_2 is False:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _qualified', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)




@_coconut_tco  #283 (line in Coconut source)
def qualifyCM(results: _coconut.typing.Sequence[Result[T.Any]]) -> str:  #283 (line in Coconut source)
    """
    qualifyCM :: Results a -> String
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_qualified)(complete(results), minimal(results))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualifyCM)  #283 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "args",  #291 (line in Coconut source)
    "Args",  #292 (line in Coconut source)
    "Bindings",  #293 (line in Coconut source)
    "Definition",  #294 (line in Coconut source)
    "fixargs",  #295 (line in Coconut source)
    "NestedTuple",  #296 (line in Coconut source)
    "qualifyCM",  #297 (line in Coconut source)
    "report",  #298 (line in Coconut source)
    "reportWith",  #299 (line in Coconut source)
    "reportWithExtra",  #300 (line in Coconut source)
    "showConjecture",  #301 (line in Coconut source)
    "showConjectures",  #302 (line in Coconut source)
    "ShowMutantAs",  #303 (line in Coconut source)
    "showNumberOfTestsAndMutants",  #304 (line in Coconut source)
    "showPropertySet",  #305 (line in Coconut source)
    "Tuple"]  #306 (line in Coconut source)
