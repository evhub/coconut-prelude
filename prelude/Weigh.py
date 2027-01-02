#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6b2ac2a

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../prelude-source/Weigh.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Weigh (the weigh package): how much memory functions and actions take, as a
table, with checks that can fail a test run.

    import prelude.Weigh as W

    @do
    async def cases() -> W.Weigh[Unit]:
        await W.func("a list", n => list(range(n)), 100_000)
        await W.func("a range", range, 100_000)
        return W.validateFunc("a sum", sum, range(100_000), W.maxAllocs(10_000))

    unIO(W.mainWith(cases()))

    Case           Max       Live  GCs
    a list   3,992,392  3,991,944    0
    a range        940        160    0
    a sum          940        112    0

Python's tracemalloc module does the measuring. It knows how much memory is in
use, and the most that has been, but not how much was ever allocated, so there's
no Allocated column as in Haskell: Max, the most that a case had in use at once,
takes its place. Each case is run in this process, rather than in one of its
own, and if it's the first to run something, what that caches counts too.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split("."))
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



import gc  #27 (line in Coconut source)
import sys  #28 (line in Coconut source)
import time  #29 (line in Coconut source)
import tracemalloc  #30 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)

from prelude.base.deriving import deriving  #33 (line in Coconut source)
from prelude.base.deriving import Eq  #33 (line in Coconut source)
from prelude.base.deriving import Foldable  #33 (line in Coconut source)
from prelude.base.deriving import Functor  #33 (line in Coconut source)
from prelude.base.deriving import Read  #33 (line in Coconut source)
from prelude.base.deriving import Traversable  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.foldable import toList  #35 (line in Coconut source)
from prelude.base.foldable import traverse  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import putStrLn  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Nothing  #37 (line in Coconut source)
from prelude.base.types import nothing  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.Control.DeepSeq import force  #38 (line in Coconut source)
from prelude.Control.Monad import mapM_  #39 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #40 (line in Coconut source)
from prelude.Control.Monad.State import execState  #41 (line in Coconut source)
from prelude.Control.Monad.State import get  #41 (line in Coconut source)
from prelude.Control.Monad.State import modify  #41 (line in Coconut source)
from prelude.Control.Monad.State import put  #41 (line in Coconut source)
from prelude.Control.Monad.State import State  #41 (line in Coconut source)
from prelude.System.Exit import exitWith  #42 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #42 (line in Coconut source)


@deriving(Read)  #45 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Column'))  #46 (line in Coconut source)
class _coconut_union_Column(_coconut.union_base):  #46 (line in Coconut source)
    """
    data Column = Case | Live | Check | Max | GCs | WallTime
    """  #49 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    if TYPE_CHECKING:  #46 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Case], _coconut.typing.Type[Live], _coconut.typing.Type[Check], _coconut.typing.Type[Max], _coconut.typing.Type[GCs], _coconut.typing.Type[WallTime]], ...]]'  #46 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Column]]'  #46 (line in Coconut source)
    else:  #46 (line in Coconut source)
        _coconut_union_variants = ('Case', 'Live', 'Check', 'Max', 'GCs', 'WallTime')  #46 (line in Coconut source)
class Case(_coconut_union_Column, _coconut.collections.namedtuple("Case", ()), _coconut.union_variant):  #50 (line in Coconut source)
    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ()  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)

class Live(_coconut_union_Column, _coconut.collections.namedtuple("Live", ()), _coconut.union_variant):  #51 (line in Coconut source)
    __slots__ = ()  #51 (line in Coconut source)
    _coconut_is_data = True  #51 (line in Coconut source)
    __match_args__ = ()  #51 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #51 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #51 (line in Coconut source)
    def __eq__(self, other):  #51 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #51 (line in Coconut source)
    def __hash__(self):  #51 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #51 (line in Coconut source)
    if not TYPE_CHECKING:  #51 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #51 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #51 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #51 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #51 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #51 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #51 (line in Coconut source)

class Check(_coconut_union_Column, _coconut.collections.namedtuple("Check", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Max(_coconut_union_Column, _coconut.collections.namedtuple("Max", ()), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ()  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

class GCs(_coconut_union_Column, _coconut.collections.namedtuple("GCs", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class WallTime(_coconut_union_Column, _coconut.collections.namedtuple("WallTime", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #46 (line in Coconut source)
    Column: _coconut.typing.TypeAlias = Case | Live | Check | Max | GCs | WallTime  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    _coconut_union_Column.__union_variants__ = (Case, Live, Check, Max, GCs, WallTime)  #46 (line in Coconut source)
    _coconut_union_Column.__union__ = _coconut_union_Column  #46 (line in Coconut source)
    Column = _coconut_union_Column  #46 (line in Coconut source)

@deriving(Read)  #58 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Format'))  #59 (line in Coconut source)
class _coconut_union_Format(_coconut.union_base):  #59 (line in Coconut source)
    """
    data Format = Plain | Markdown
    """  #62 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    if TYPE_CHECKING:  #59 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Plain], _coconut.typing.Type[Markdown]], ...]]'  #59 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Format]]'  #59 (line in Coconut source)
    else:  #59 (line in Coconut source)
        _coconut_union_variants = ('Plain', 'Markdown')  #59 (line in Coconut source)
class Plain(_coconut_union_Format, _coconut.collections.namedtuple("Plain", ()), _coconut.union_variant):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ()  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

class Markdown(_coconut_union_Format, _coconut.collections.namedtuple("Markdown", ()), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ()  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)



if TYPE_CHECKING:  #59 (line in Coconut source)
    Format: _coconut.typing.TypeAlias = Plain | Markdown  #59 (line in Coconut source)
else:  #59 (line in Coconut source)
    _coconut_union_Format.__union_variants__ = (Plain, Markdown)  #59 (line in Coconut source)
    _coconut_union_Format.__union__ = _coconut_union_Format  #59 (line in Coconut source)
    Format = _coconut_union_Format  #59 (line in Coconut source)

class Config(_coconut.NamedTuple("Config", [("configColumns", '_coconut.typing.Sequence[Column]'), ("configPrefix", 'str'), ("configFormat", 'Format')])):  #67 (line in Coconut source)
    """
    data Config = Config
      { configColumns :: [Column], configPrefix :: String, configFormat :: Format }
    """  #71 (line in Coconut source)
    __slots__ = ()  #67 (line in Coconut source)
    _coconut_is_data = True  #67 (line in Coconut source)
    __match_args__ = ('configColumns', 'configPrefix', 'configFormat')  #67 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #67 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #67 (line in Coconut source)
    def __eq__(self, other):  #67 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #67 (line in Coconut source)
    def __hash__(self):  #67 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #67 (line in Coconut source)
    if not TYPE_CHECKING:  #67 (line in Coconut source)
        configColumns: _coconut.typing.Sequence[Column]  #67 (line in Coconut source)
        configPrefix: str  #67 (line in Coconut source)
        configFormat: Format  #67 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #67 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #67 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #67 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #67 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #67 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (configColumns, configPrefix, configFormat,) = _coconut.data_field_getters(3)  #67 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #67 (line in Coconut source)
    __record_syntax__ = True  #72 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('configColumns', 'configPrefix', 'configFormat'))  #72 (line in Coconut source)

@deriving(Read)  #75 (line in Coconut source)
class Weight(_coconut.NamedTuple("Weight", [("weightLabel", 'str'), ("weightGCs", 'int'), ("weightLiveBytes", 'int'), ("weightMaxBytes", 'int'), ("weightWallTime", 'float')])):  #76 (line in Coconut source)
    """
    data Weight = Weight
      { weightLabel :: String, weightGCs :: Int, weightLiveBytes :: Int
      , weightMaxBytes :: Int, weightWallTime :: Double }
    """  #87 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('weightLabel', 'weightGCs', 'weightLiveBytes', 'weightMaxBytes', 'weightWallTime')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        weightLabel: str  #76 (line in Coconut source)
        weightGCs: int  #76 (line in Coconut source)
        weightLiveBytes: int  #76 (line in Coconut source)
        weightMaxBytes: int  #76 (line in Coconut source)
        weightWallTime: float  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (weightLabel, weightGCs, weightLiveBytes, weightMaxBytes, weightWallTime,) = _coconut.data_field_getters(5)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    __record_syntax__ = True  #88 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('weightLabel', 'weightGCs', 'weightLiveBytes', 'weightMaxBytes', 'weightWallTime'))  #88 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #92 (line in Coconut source)
if TYPE_CHECKING:  #92 (line in Coconut source)
    class _coconut_type_first_Grouped(_coconut.type_first['Grouped']): pass  # pyright: ignore[reportMissingTypeArgument]  #92 (line in Coconut source)
@deriving(Eq, Functor, Foldable, Traversable)  #91 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Grouped'))  #92 (line in Coconut source)
class _coconut_union_Grouped(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #92 (line in Coconut source)
    """
    data Grouped a = Grouped String [Grouped a] | Singleton a
    """  #95 (line in Coconut source)
    __slots__ = ()  #92 (line in Coconut source)
    if TYPE_CHECKING:  #92 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Grouped[_coconut.typing.Any]], ...]]'  #92 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Grouped[_coconut.typing.Any]]]'  #92 (line in Coconut source)
    else:  #92 (line in Coconut source)
        _coconut_union_variants = ('Group', 'Singleton')  #92 (line in Coconut source)
if TYPE_CHECKING:  #96 (line in Coconut source)
    class _coconut_data_tuple_Group(_coconut.typing.Tuple['str', '_coconut.typing.Sequence[Grouped[_coconut_typevar_A_0]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        pass  #96 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut_type_first_Grouped, _coconut_data_tuple_Group[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __match_args__ = ('title', 'members')  #96 (line in Coconut source)
        def __new__(cls, title: 'str', members: '_coconut.typing.Sequence[Grouped[_coconut_typevar_A_0]]'):  #96 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def title(self) -> 'str':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
        @_coconut.property  #96 (line in Coconut source)
        def members(self) -> '_coconut.typing.Sequence[Grouped[_coconut_typevar_A_0]]':  #96 (line in Coconut source)
            raise _coconut.NotImplementedError()  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    class _coconut_data_fields_Group(_coconut.NamedTuple("Group", [("title", 'str'), ("members", '_coconut.typing.Sequence[Grouped[_coconut_typevar_A_0]]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #96 (line in Coconut source)
        __slots__ = ()  #96 (line in Coconut source)
class Group(_coconut_union_Grouped[_coconut_typevar_A_0], _coconut_data_fields_Group[_coconut_typevar_A_0], _coconut.union_variant):  #96 (line in Coconut source)
    __slots__ = ()  #96 (line in Coconut source)
    _coconut_is_data = True  #96 (line in Coconut source)
    __match_args__ = ('title', 'members')  #96 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #96 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #96 (line in Coconut source)
    def __eq__(self, other):  #96 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #96 (line in Coconut source)
    def __hash__(self):  #96 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #96 (line in Coconut source)
    if not TYPE_CHECKING:  #96 (line in Coconut source)
        title: str  #96 (line in Coconut source)
        members: _coconut.typing.Sequence[Grouped[_coconut_typevar_A_0]]  #96 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #96 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #96 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #96 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #96 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #96 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #96 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (title, members,) = _coconut.data_field_getters(2)  #96 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('title', 'members'))  #96 (line in Coconut source)
if TYPE_CHECKING:  #97 (line in Coconut source)
    class _coconut_data_tuple_Singleton(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        pass  #97 (line in Coconut source)
    class _coconut_data_fields_Singleton(_coconut_type_first_Grouped, _coconut_data_tuple_Singleton[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __match_args__ = ('member',)  #97 (line in Coconut source)
        def __new__(cls, member: '_coconut_typevar_A_0'):  #97 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #97 (line in Coconut source)
        @_coconut.property  #97 (line in Coconut source)
        def member(self) -> '_coconut_typevar_A_0':  #97 (line in Coconut source)
            raise _coconut.NotImplementedError()  #97 (line in Coconut source)
else:  #97 (line in Coconut source)
    class _coconut_data_fields_Singleton(_coconut.NamedTuple("Singleton", [("member", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #97 (line in Coconut source)
        __slots__ = ()  #97 (line in Coconut source)
class Singleton(_coconut_union_Grouped[_coconut_typevar_A_0], _coconut_data_fields_Singleton[_coconut_typevar_A_0], _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('member',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        member: _coconut_typevar_A_0  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (member,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('member',))  #97 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    _coconut_never_type_Grouped: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Group[_coconut.typing.Any], _coconut_data_tuple_Singleton[_coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #92 (line in Coconut source)
    Grouped: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_Grouped, Group[_coconut_typevar_A_0], Singleton[_coconut_typevar_A_0]]  #92 (line in Coconut source)
else:  #92 (line in Coconut source)
    _coconut_union_Grouped.__union_variants__ = (Group, Singleton)  #92 (line in Coconut source)
    _coconut_union_Grouped.__union__ = _coconut_union_Grouped  #92 (line in Coconut source)
    Grouped = _coconut_union_Grouped  #92 (line in Coconut source)

class Action(_coconut.NamedTuple("Action", [("actionRun", '_coconut.typing.Callable[[], IO[T.Any]]'), ("actionName", 'str'), ("actionCheck", '_coconut.typing.Callable[[Weight], Maybe[str]]')])):  #100 (line in Coconut source)
    """
    data Action -- something to measure, and what has to be true of its weight
    """  #107 (line in Coconut source)


    #: type Result = (Weight, Maybe String)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('actionRun', 'actionName', 'actionCheck')  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        actionRun: _coconut.typing.Callable[[], IO[T.Any]]  #100 (line in Coconut source)
        actionName: str  #100 (line in Coconut source)
        actionCheck: _coconut.typing.Callable[[Weight], Maybe[str]]  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (actionRun, actionName, actionCheck,) = _coconut.data_field_getters(3)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('actionRun', 'actionName', 'actionCheck'))  #100 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    Result = _coconut.TypeAliasType("Result", '(_coconut.typing.Tuple[Weight, Maybe[str]])')  # type: _coconut.typing.TypeAlias  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    Result = _coconut_type_alias('Result', '(_coconut.typing.Tuple[Weight, Maybe[str]])', _coconut.globals())  #111 (line in Coconut source)


if TYPE_CHECKING:  #113 (line in Coconut source)
    _Cases = _coconut.TypeAliasType("_Cases", '(_coconut.typing.Tuple[Config, _coconut.typing.Sequence[Grouped[Action]]])')  # type: _coconut.typing.TypeAlias  #113 (line in Coconut source)
else:  #113 (line in Coconut source)
    _Cases = _coconut_type_alias('_Cases', '(_coconut.typing.Tuple[Config, _coconut.typing.Sequence[Grouped[Action]]])', _coconut.globals())  #113 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #116 (line in Coconut source)
if TYPE_CHECKING:  #116 (line in Coconut source)
    class _coconut_data_fields_Weigh(_coconut.typing.Tuple['State[_Cases, _coconut_typevar_A_1]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #116 (line in Coconut source)
        __match_args__ = ('runWeigh',)  #116 (line in Coconut source)
        def __new__(cls, runWeigh: 'State[_Cases, _coconut_typevar_A_1]'):  #116 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #116 (line in Coconut source)
        @_coconut.property  #116 (line in Coconut source)
        def runWeigh(self) -> 'State[_Cases, _coconut_typevar_A_1]':  #116 (line in Coconut source)
            raise _coconut.NotImplementedError()  #116 (line in Coconut source)
else:  #116 (line in Coconut source)
    class _coconut_data_fields_Weigh(_coconut.NamedTuple("Weigh", [("runWeigh", 'State[_Cases, _coconut_typevar_A_1]')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #116 (line in Coconut source)
        __slots__ = ()  #116 (line in Coconut source)
class Weigh(_coconut_data_fields_Weigh[_coconut_typevar_A_1], MonadNewtype[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #116 (line in Coconut source)
    """
    newtype Weigh a = Weigh {runWeigh :: State (Config, [Grouped Action]) a}
    """  #119 (line in Coconut source)


    #: defaultConfig :: Config
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('runWeigh',)  #116 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        runWeigh: State[_Cases, _coconut_typevar_A_1]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runWeigh,) = _coconut.data_field_getters(1)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #116 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #116 (line in Coconut source)
        __iter_getitem__ = None  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runWeigh',))  #116 (line in Coconut source)

defaultConfig: Config = Config([Case(), Max(), Live(), GCs()], "", Plain())  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)


# Running them:


@do  #129 (line in Coconut source)
@_coconut_lazy_annotated  #130 (line in Coconut source)
async def mainWith(m: T.Any) -> IO[Unit]:  #130 (line in Coconut source)
    """
    mainWith :: Weigh a -> IO ()
    -- weigh the cases and print a table of them, and fail if one isn't valid
    """  #134 (line in Coconut source)
    results, config = await weighResults(m)  #135 (line in Coconut source)
    if results:  #136 (line in Coconut source)
        await putStrLn(report(config, results))  #137 (line in Coconut source)
    problems = [  #138 (line in Coconut source)
        (weight.weightLabel, found.x)  #139 (line in Coconut source)
        for weight, found in flatten(map(_members, results))  #140 (line in Coconut source)
        if (isinstance)(found, Just)]  #141 (line in Coconut source)
    if not problems:  #143 (line in Coconut source)
        return IO.__pure__(())  #144 (line in Coconut source)
    await putStrLn("\nCheck problems:")  #145 (line in Coconut source)
    if TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(putStrLn(f"  {label}\n    {problem}")) for [label, problem] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
    else:  #146 (line in Coconut source)
        @_coconut_tco  #146 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #146 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_set_name_label = _coconut.unmatched  #146 (line in Coconut source)
                _coconut_match_set_name_problem = _coconut.unmatched  #146 (line in Coconut source)
                label = _coconut.unmatched  #147 (line in Coconut source)
                problem = _coconut.unmatched  #147 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #146 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, problem))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #146 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, problem))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            _coconut_match_set_name_label = _coconut_match_temp_0[0]  #146 (line in Coconut source)
            _coconut_match_set_name_problem = _coconut_match_temp_0[1]  #146 (line in Coconut source)
            if _coconut_match_kwargs:  #146 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((label, problem))', _coconut_match_args, _coconut_match_kwargs)  #146 (line in Coconut source)
            label = _coconut_match_set_name_label  #146 (line in Coconut source)
            problem = _coconut_match_set_name_problem  #146 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #146 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((label, problem))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #146 (line in Coconut source)
            return _coconut_tail_call_of(putStrLn)(f"  {label}\n    {problem}")  #147 (line in Coconut source)

    await mapM_(  #146 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(putStrLn(f"  {label}\n    {problem}")) for [label, problem] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), problems)  #147 (line in Coconut source)
    return exitWith(ExitFailure(1))  #149 (line in Coconut source)



@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def weighResults(m: T.Any) -> IO[(_coconut.typing.Tuple[_coconut.typing.Sequence[Grouped[Result]], Config])]:  #153 (line in Coconut source)
    """
    weighResults :: Weigh a -> IO ([Grouped (Weight, Maybe String)], Config)
    -- (in Markdown if --markdown is among the program's arguments)
    """  #157 (line in Coconut source)
    config, cases = execState(Weigh.resolve(m).runWeigh, (defaultConfig, ()))  #158 (line in Coconut source)
    results = await traverse(_coconut_partial(traverse, _weighed), list(cases))  #159 (line in Coconut source)
    chosen = Markdown() if "--markdown" in sys.argv[1:] else config.configFormat  #160 (line in Coconut source)
    return IO.__pure__((results, config._replace(configFormat=chosen)))  #161 (line in Coconut source)



_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #164 (line in Coconut source)

def _members(grouped: Grouped[_coconut_typevar_A_2]) -> _coconut.typing.Sequence[_coconut_typevar_A_2]:  #164 (line in Coconut source)
    return T.cast(T.Any, toList(grouped))  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #164 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _weighed(act: Action) -> IO[Result]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(weighActionResult(lambda _: act.actionRun(), ()).__fmap__)(_coconut_partial(_checked, act))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_weighed)  #167 (line in Coconut source)


def _checked(act: Action, result: (_coconut.typing.Tuple[T.Any, Weight])) -> Result:  #171 (line in Coconut source)
    _coconut_where_weight_0 = result[1]._replace(weightLabel=act.actionName)  #173 (line in Coconut source)


    return (_coconut_where_weight_0, act.actionCheck(_coconut_where_weight_0))  #172 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #171 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #176 (line in Coconut source)

@_coconut_tco  #179 (line in Coconut source)
def weighFunc(run: _coconut.typing.Callable[[_coconut_typevar_A_3], T.Any], arg: _coconut_typevar_A_3) -> IO[Weight]:  #176 (line in Coconut source)
    """
    weighFunc :: NFData a => (b -> a) -> b -> IO Weight
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of(weighFuncResult(run, arg).__fmap__)(_coconut.operator.itemgetter((1)))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighFunc)  #176 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #183 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #187 (line in Coconut source)
def weighFuncResult(run: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_0], arg: _coconut_typevar_A_4) -> IO[(_coconut.typing.Tuple[_coconut_typevar_B_0, Weight])]:  #183 (line in Coconut source)
    """
    weighFuncResult :: NFData a => (b -> a) -> b -> IO (a, Weight)
    -- what the function gives, all of it evaluated, and what that took
    """  #187 (line in Coconut source)
    # (in one step, so that nothing of what IO does itself is weighed)
    return _coconut_tail_call_of(IO)(_coconut_partial(_measured, run, arg))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighFuncResult)  #183 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #192 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def weighAction(run: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[T.Any]], arg: _coconut_typevar_A_5) -> IO[Weight]:  #192 (line in Coconut source)
    """
    weighAction :: NFData a => (b -> IO a) -> b -> IO Weight
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(weighActionResult(run, arg).__fmap__)(_coconut.operator.itemgetter((1)))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighAction)  #192 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #199 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #202 (line in Coconut source)
def weighActionResult(run: _coconut.typing.Callable[[_coconut_typevar_A_6], IO[_coconut_typevar_B_1]], arg: _coconut_typevar_A_6) -> IO[(_coconut.typing.Tuple[_coconut_typevar_B_1, Weight])]:  #199 (line in Coconut source)
    """
    weighActionResult :: NFData a => (b -> IO a) -> b -> IO (a, Weight)
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(weighFuncResult)(lambda x: unIO(run(x)), arg)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(weighActionResult)  #199 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #206 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #206 (line in Coconut source)

def _measured(run: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_2], arg: _coconut_typevar_A_7) -> (_coconut.typing.Tuple[_coconut_typevar_B_2, Weight]):  #206 (line in Coconut source)
    was_tracing = tracemalloc.is_tracing()  #207 (line in Coconut source)
    gc.collect()  #208 (line in Coconut source)
    if not was_tracing:  #209 (line in Coconut source)
        tracemalloc.start()  #210 (line in Coconut source)
    try:  #211 (line in Coconut source)
        # (once for nothing, since the first call of these remembers things)
        force((_collections(), object(), range(0)))  #213 (line in Coconut source)
        tracemalloc.clear_traces()  #214 (line in Coconut source)
        before, _ = tracemalloc.get_traced_memory()  #215 (line in Coconut source)
        collections = _collections()  #216 (line in Coconut source)
        start = time.perf_counter()  #217 (line in Coconut source)
        result = force(run(arg))  #218 (line in Coconut source)
        end = time.perf_counter()  #219 (line in Coconut source)
        _, peak = tracemalloc.get_traced_memory()  #220 (line in Coconut source)
        collected = _collections() - collections  #221 (line in Coconut source)
        gc.collect()  #222 (line in Coconut source)
        live, _ = tracemalloc.get_traced_memory()  #223 (line in Coconut source)
        return result, Weight(  #224 (line in Coconut source)
            "", collected, max(0, live - before), max(0, peak - before), end - start)  #225 (line in Coconut source)
    finally:  #227 (line in Coconut source)
        if not was_tracing:  #228 (line in Coconut source)
            tracemalloc.stop()  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_measured)  #206 (line in Coconut source)


def _collections() -> int:  #232 (line in Coconut source)
    return sum(_coconut_obj["collections"] for _coconut_obj in gc.get_stats())  #232 (line in Coconut source)


# What to weigh:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collections)  #232 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def setColumns(cs: _coconut.typing.Sequence[Column]) -> Weigh[Unit]:  #238 (line in Coconut source)
    """
    setColumns :: [Column] -> Weigh ()
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(_configure)(_coconut.operator.methodcaller("_replace", configColumns=cs))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setColumns)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def setFormat(fm: Format) -> Weigh[Unit]:  #245 (line in Coconut source)
    """
    setFormat :: Format -> Weigh ()
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(_configure)(_coconut.operator.methodcaller("_replace", configFormat=fm))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setFormat)  #245 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def setConfig(config: Config) -> Weigh[Unit]:  #252 (line in Coconut source)
    """
    setConfig :: Config -> Weigh ()
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_configure)(lambda _: config)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setConfig)  #252 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _configure(f: _coconut.typing.Callable[[Config], Config]) -> Weigh[Unit]:  #259 (line in Coconut source)
    if TYPE_CHECKING:  #260 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([((f(config), cases)) for [config, cases] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #260 (line in Coconut source)
    else:  #260 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #260 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #260 (line in Coconut source)
            if TYPE_CHECKING:  #260 (line in Coconut source)
                _coconut_match_set_name_config = _coconut.unmatched  #260 (line in Coconut source)
                _coconut_match_set_name_cases = _coconut.unmatched  #260 (line in Coconut source)
                config = _coconut.unmatched  #260 (line in Coconut source)
                cases = _coconut.unmatched  #260 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #260 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #260 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #260 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_temp_1[0]  #260 (line in Coconut source)
            _coconut_match_set_name_cases = _coconut_match_temp_1[1]  #260 (line in Coconut source)
            if _coconut_match_kwargs:  #260 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #260 (line in Coconut source)
            config = _coconut_match_set_name_config  #260 (line in Coconut source)
            cases = _coconut_match_set_name_cases  #260 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #260 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((config, cases))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #260 (line in Coconut source)
            return (f(config), cases)  #260 (line in Coconut source)

    return _coconut_tail_call_of(Weigh.over)(modify(((lambda _coconut_lambda_arg_0: ([((f(config), cases)) for [config, cases] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_configure)  #259 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #263 (line in Coconut source)

@_coconut_tco  #266 (line in Coconut source)
def func(name: str, f: _coconut.typing.Callable[[_coconut_typevar_A_8], T.Any], x: _coconut_typevar_A_8) -> Weigh[Unit]:  #263 (line in Coconut source)
    """
    func :: NFData a => String -> (b -> a) -> b -> Weigh ()
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(validateFunc)(name, f, x, lambda _: nothing)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(func)  #263 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #270 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def func_(name: str, f: _coconut.typing.Callable[[_coconut_typevar_A_9], T.Any], x: _coconut_typevar_A_9) -> Weigh[Unit]:  #270 (line in Coconut source)
    """
    func' :: (NFData a, NFData b) => String -> (b -> a) -> b -> Weigh ()
    -- whose argument is evaluated first, and so isn't weighed
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(func)(name, f, force(x))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(func_)  #270 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #278 (line in Coconut source)

@_coconut_tco  #281 (line in Coconut source)
def io(name: str, f: _coconut.typing.Callable[[_coconut_typevar_A_10], IO[T.Any]], x: _coconut_typevar_A_10) -> Weigh[Unit]:  #278 (line in Coconut source)
    """
    io :: NFData a => String -> (b -> IO a) -> b -> Weigh ()
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(validateAction)(name, f, x, lambda _: nothing)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(io)  #278 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def value(name: str, v: T.Any) -> Weigh[Unit]:  #285 (line in Coconut source)
    """
    value :: NFData a => String -> a -> Weigh ()
    -- (which is only what evaluating it takes: anything else is there already)
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(func)(name, ident, v)  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(value)  #285 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def action(name: str, m: IO[T.Any]) -> Weigh[Unit]:  #293 (line in Coconut source)
    """
    action :: NFData a => String -> IO a -> Weigh ()
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(io)(name, lambda _: m, ())  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(action)  #293 (line in Coconut source)


def maxAllocs(n: int) -> _coconut.typing.Callable[[Weight], Maybe[str]]:  #300 (line in Coconut source)
    """
    maxAllocs :: Int -> Weight -> Maybe String
    -- a check that a case never has more than n bytes in use
    """  #304 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def checked(w: Weight) -> Maybe[str]:  #306 (line in Coconut source)
        if w.weightMaxBytes > n:  #308 (line in Coconut source)
            return _coconut_tail_call_of(Just)(f"Bytes in use exceed {commas(n)}: {commas(w.weightMaxBytes)}")  #307 (line in Coconut source)
        return nothing  #309 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None, lambda: {"Weight": lambda: Weight, "Maybe": lambda: Maybe, "str": lambda: str})  #306 (line in Coconut source)


    return checked  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxAllocs)  #300 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #315 (line in Coconut source)

@_coconut_tco  #325 (line in Coconut source)
def validateAction(  #315 (line in Coconut source)
    name: str,  #316 (line in Coconut source)
    m: _coconut.typing.Callable[[_coconut_typevar_A_11], IO[T.Any]],  #317 (line in Coconut source)
    arg: _coconut_typevar_A_11,  #318 (line in Coconut source)
    validate: _coconut.typing.Callable[[Weight], Maybe[str]]  #319 (line in Coconut source)
    ) -> Weigh[Unit]:  #320 (line in Coconut source)
    """
    validateAction :: NFData a =>
        String -> (b -> IO a) -> b -> (Weight -> Maybe String) -> Weigh ()
    -- a case whose weight has to pass a check, which gives what's wrong with it
    """  #325 (line in Coconut source)
    if TYPE_CHECKING:  #326 (line in Coconut source)
        _coconut_lambda_2 = (  #327 (line in Coconut source)
            lambda _coconut_lambda_arg_0: ([((  #326 (line in Coconut source)
            config, (  #327 (line in Coconut source)
                *cases,  #329 (line in Coconut source)
                Singleton(Action(lambda: m(arg), f"{config.configPrefix}/{name}", validate))))) for  #330 (line in Coconut source)
            [config, cases] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #326 (line in Coconut source)
    else:  #326 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #326 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)
            if TYPE_CHECKING:  #326 (line in Coconut source)
                _coconut_match_set_name_config = _coconut.unmatched  #326 (line in Coconut source)
                _coconut_match_set_name_cases = _coconut.unmatched  #326 (line in Coconut source)
                config = _coconut.unmatched  #326 (line in Coconut source)
                cases = _coconut.unmatched  #326 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #327 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #326 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            _coconut_match_set_name_config = _coconut_match_temp_2[0]  #326 (line in Coconut source)
            _coconut_match_set_name_cases = _coconut_match_temp_2[1]  #326 (line in Coconut source)
            if _coconut_match_kwargs:  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((config, cases))', _coconut_match_args, _coconut_match_kwargs)  #326 (line in Coconut source)
            config = _coconut_match_set_name_config  #326 (line in Coconut source)
            cases = _coconut_match_set_name_cases  #326 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #326 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((config, cases))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #326 (line in Coconut source)
            return (config, (  #327 (line in Coconut source)
                    *cases,  #329 (line in Coconut source)
                    Singleton(Action(lambda: m(arg), f"{config.configPrefix}/{name}", validate))))  #330 (line in Coconut source)

    return _coconut_tail_call_of(Weigh.over)(modify(((lambda _coconut_lambda_arg_0: ([((  #326 (line in Coconut source)
        config, (  #327 (line in Coconut source)
            *cases,  #329 (line in Coconut source)
            Singleton(Action(lambda: m(arg), f"{config.configPrefix}/{name}", validate))))) for  #330 (line in Coconut source)
        [config, cases] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)))  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateAction)  #315 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #335 (line in Coconut source)

@_coconut_tco  #344 (line in Coconut source)
def validateFunc(  #335 (line in Coconut source)
    name: str,  #336 (line in Coconut source)
    f: _coconut.typing.Callable[[_coconut_typevar_A_12], T.Any],  #337 (line in Coconut source)
    x: _coconut_typevar_A_12,  #338 (line in Coconut source)
    validate: _coconut.typing.Callable[[Weight], Maybe[str]]  #339 (line in Coconut source)
    ) -> Weigh[Unit]:  #340 (line in Coconut source)
    """
    validateFunc :: NFData a =>
        String -> (b -> a) -> b -> (Weight -> Maybe String) -> Weigh ()
    """  #344 (line in Coconut source)
    # (forced while it's being measured, so that the evaluated result is all that's kept)
    return _coconut_tail_call_of(validateAction)(name, lambda y: IO(lambda: f(y)), x, validate)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateFunc)  #335 (line in Coconut source)


@do  #349 (line in Coconut source)
@_coconut_lazy_annotated  #350 (line in Coconut source)
async def wgroup(name: str, m: T.Any) -> Weigh[Unit]:  #350 (line in Coconut source)
    """
    wgroup :: String -> Weigh () -> Weigh ()
    -- cases under a heading, whose changes to the settings go on after it
    """  #354 (line in Coconut source)
    config, cases = await Weigh.over(get)  #355 (line in Coconut source)
    prefix = config.configPrefix  #356 (line in Coconut source)
    await Weigh.over(put((config._replace(configPrefix=f"{prefix}/{name}"), ())))  #357 (line in Coconut source)
    await Weigh.resolve(m)  #358 (line in Coconut source)
    changed, members = await Weigh.over(get)  #359 (line in Coconut source)
    return Weigh.over(put(  #360 (line in Coconut source)
        (changed._replace(configPrefix=prefix), (*cases, Group(name, members)))))  #361 (line in Coconut source)


# Reports:



def report(config: Config, gs: _coconut.typing.Sequence[Grouped[Result]]) -> str:  #368 (line in Coconut source)
    """
    report :: Config -> [Grouped (Weight, Maybe String)] -> String
    """  #371 (line in Coconut source)
    singles = [g.member for g in gs if (_coconut.isinstance)(g, Singleton)]  #372 (line in Coconut source)
    groups = [  #373 (line in Coconut source)
        reportGroup(config, g.title, g.members) for g in gs if (_coconut.isinstance)(g, Group)]  #374 (line in Coconut source)
    return "\n\n".join([*([_table(config, singles),] if singles else []), *groups])  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(report)  #368 (line in Coconut source)


def reportGroup(config: Config, title: str, gs: _coconut.typing.Sequence[Grouped[Result]]) -> str:  #379 (line in Coconut source)
    """
    reportGroup :: Config -> String -> [Grouped (Weight, Maybe String)] -> String
    """  #382 (line in Coconut source)
    _coconut_case_match_to_0 = config.configFormat  #383 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #384 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #384 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Markdown):  #384 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_case_match_to_0, Markdown, 'Markdown', 0)  #384 (line in Coconut source)
        if _coconut_match_temp_3 is not None:  #384 (line in Coconut source)
            _coconut_case_match_check_0 = True  #384 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #384 (line in Coconut source)
        return f"#{title}\n\n{report(config, gs)}"  #384 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #385 (line in Coconut source)
        if TYPE_CHECKING:  #385 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #385 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Plain):  #385 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_case_match_to_0, Plain, 'Plain', 0)  #385 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #385 (line in Coconut source)
                _coconut_case_match_check_0 = True  #385 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #385 (line in Coconut source)
            return f"{title}\n\n" + "\n".join(  #385 (line in Coconut source)
                [line and "  " + line for line in report(config, gs).split("\n")])  #386 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #383 (line in Coconut source)
        if TYPE_CHECKING:  #383 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #383 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Markdown) or _coconut.isinstance(_coconut_case_match_to_0, Plain):  #383 (line in Coconut source)
                _coconut.match_already_handled()  #383 (line in Coconut source)
            else:  #383 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #383 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #383 (line in Coconut source)

    raise _coconut_MatchError('match config.configFormat:', _coconut_case_match_to_0)  #383 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(reportGroup)  #379 (line in Coconut source)


if TYPE_CHECKING:  #390 (line in Coconut source)
    def _heading(column: Column) -> (_coconut.typing.Tuple[str, bool]):  #390 (line in Coconut source)
        """A column's heading, and whether what's in it is text."""  #390 (line in Coconut source)

        if _coconut.isinstance(column, Case):  #393 (line in Coconut source)
            return ("Case", True)  #393 (line in Coconut source)
        if _coconut.isinstance(column, Check):  #394 (line in Coconut source)
            return ("Check", True)  #394 (line in Coconut source)
        if _coconut.isinstance(column, WallTime):  #395 (line in Coconut source)
            return ("Wall Time", False)  #395 (line in Coconut source)
        return (type(column).__name__, False)  #396 (line in Coconut source)


else:  #390 (line in Coconut source)
    @_coconut_match_params('0 column', {"column": 'Column', "return": '(_coconut.typing.Tuple[str, bool])'})  #390 (line in Coconut source)
    def _heading(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #390 (line in Coconut source)
        """A column's heading, and whether what's in it is text."""  #390 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #390 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #390 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #390 (line in Coconut source)
        if not _coconut_match_check_0:  #393 (line in Coconut source)
            if _coconut_match_args_len == 1:  #393 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #393 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Case):  #393 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, Case, 'Case', 0)  #393 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #393 (line in Coconut source)
                        if not _coconut_match_kwargs:  #393 (line in Coconut source)
                            _coconut_match_check_0 = True  #393 (line in Coconut source)
            if _coconut_match_check_0:  #393 (line in Coconut source)

                return ("Case", True)  #393 (line in Coconut source)

        if not _coconut_match_check_0:  #394 (line in Coconut source)
            if _coconut_match_args_len == 1:  #394 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Check):  #394 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Check, 'Check', 0)  #394 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_0 = True  #394 (line in Coconut source)
            if _coconut_match_check_0:  #394 (line in Coconut source)

                return ("Check", True)  #394 (line in Coconut source)

        if not _coconut_match_check_0:  #395 (line in Coconut source)
            if _coconut_match_args_len == 1:  #395 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, WallTime):  #395 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, WallTime, 'WallTime', 0)  #395 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_0 = True  #395 (line in Coconut source)
            if _coconut_match_check_0:  #395 (line in Coconut source)

                return ("Wall Time", False)  #395 (line in Coconut source)

        if not _coconut_match_check_0:  #396 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("column" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("column")  #396 (line in Coconut source)
                _coconut_match_set_name_column = _coconut_match_temp_11  #396 (line in Coconut source)
                if not _coconut_match_kwargs:  #396 (line in Coconut source)
                    _coconut_match_check_0 = True  #396 (line in Coconut source)
            if _coconut_match_check_0:  #396 (line in Coconut source)
                column = _coconut_match_set_name_column  #396 (line in Coconut source)

                return (type(column).__name__, False)  #396 (line in Coconut source)



        if _coconut_match_check_0 is False:  #390 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _heading', _coconut_match_args, _coconut_match_kwargs)  #390 (line in Coconut source)




if TYPE_CHECKING:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    def _cell(column: Column, weight: Weight, problem: Maybe[str]) -> str:  #399 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #399 (line in Coconut source)
            if _coconut.isinstance(column, Case) or _coconut.isinstance(column, Live) or _coconut.isinstance(column, Max) or _coconut.isinstance(column, GCs) or _coconut.isinstance(column, WallTime):  #399 (line in Coconut source)
                pass  #399 (line in Coconut source)
            elif _coconut.isinstance(column, Check):  #399 (line in Coconut source)
                _coconut.match_unhandled(column)  #399 (line in Coconut source)
                if _coconut.isinstance(problem, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(problem, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #399 (line in Coconut source)
                    pass  #399 (line in Coconut source)
                else:  #399 (line in Coconut source)
                    _coconut.match_must_be_total(problem)  #399 (line in Coconut source)
            else:  #399 (line in Coconut source)
                _coconut.match_must_be_total(column)  #399 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #406 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
        if _coconut.isinstance(column, Case):  #401 (line in Coconut source)
            _coconut_case_w_0 = weight  #401 (line in Coconut source)
            return _coconut_case_w_0.weightLabel.rpartition("/")[2]  #401 (line in Coconut source)
        if _coconut.isinstance(column, Live):  #402 (line in Coconut source)
            _coconut_case_w_1 = weight  #402 (line in Coconut source)
            return commas(_coconut_case_w_1.weightLiveBytes)  #402 (line in Coconut source)
        if _coconut.isinstance(column, Max):  #403 (line in Coconut source)
            _coconut_case_w_2 = weight  #403 (line in Coconut source)
            return commas(_coconut_case_w_2.weightMaxBytes)  #403 (line in Coconut source)
        if _coconut.isinstance(column, GCs):  #404 (line in Coconut source)
            _coconut_case_w_3 = weight  #404 (line in Coconut source)
            return commas(_coconut_case_w_3.weightGCs)  #404 (line in Coconut source)
        if _coconut.isinstance(column, WallTime):  #405 (line in Coconut source)
            _coconut_case_w_4 = weight  #405 (line in Coconut source)
            return f"{_coconut_case_w_4.weightWallTime:.3f}s"  #405 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #406 (line in Coconut source)
        if _coconut.isinstance(column, Check) and _coconut.is_instance(problem, _coconut_case_instance_0):  #406 (line in Coconut source)
            return "OK"  #406 (line in Coconut source)
        if _coconut.isinstance(column, Check) and _coconut.isinstance(problem, Just):  #407 (line in Coconut source)
            return "INVALID"  #407 (line in Coconut source)


        raise _coconut.NotImplementedError  #399 (line in Coconut source)
else:  #399 (line in Coconut source)
    @_coconut_tco  #399 (line in Coconut source)
    @_coconut_match_params('3 column, weight, problem', {"column": 'Column', "weight": 'Weight', "problem": 'Maybe[str]', "return": 'str'})  #399 (line in Coconut source)
    def _cell(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #399 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #399 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #399 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #399 (line in Coconut source)
        if not _coconut_match_check_1:  #401 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("w" not in _coconut_match_kwargs):  #401 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #401 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #401 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Case):  #401 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, Case, 'Case', 0)  #401 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #401 (line in Coconut source)
                        if not _coconut_match_kwargs:  #401 (line in Coconut source)
                            _coconut_match_check_1 = True  #401 (line in Coconut source)
            if _coconut_match_check_1:  #401 (line in Coconut source)
                w = _coconut_match_set_name_w  #401 (line in Coconut source)

                return w.weightLabel.rpartition("/")[2]  #401 (line in Coconut source)

        if not _coconut_match_check_1:  #402 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("w" not in _coconut_match_kwargs):  #402 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #402 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #402 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Live):  #402 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_data_fields(_coconut_match_temp_14, Live, 'Live', 0)  #402 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #402 (line in Coconut source)
                        if not _coconut_match_kwargs:  #402 (line in Coconut source)
                            _coconut_match_check_1 = True  #402 (line in Coconut source)
            if _coconut_match_check_1:  #402 (line in Coconut source)
                w = _coconut_match_set_name_w  #402 (line in Coconut source)

                return _coconut_tail_call_of(commas)(w.weightLiveBytes)  #402 (line in Coconut source)

        if not _coconut_match_check_1:  #403 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("w" not in _coconut_match_kwargs):  #403 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, Max):  #403 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_data_fields(_coconut_match_temp_16, Max, 'Max', 0)  #403 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_1 = True  #403 (line in Coconut source)
            if _coconut_match_check_1:  #403 (line in Coconut source)
                w = _coconut_match_set_name_w  #403 (line in Coconut source)

                return _coconut_tail_call_of(commas)(w.weightMaxBytes)  #403 (line in Coconut source)

        if not _coconut_match_check_1:  #404 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("w" not in _coconut_match_kwargs):  #404 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, GCs):  #404 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_data_fields(_coconut_match_temp_18, GCs, 'GCs', 0)  #404 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_1 = True  #404 (line in Coconut source)
            if _coconut_match_check_1:  #404 (line in Coconut source)
                w = _coconut_match_set_name_w  #404 (line in Coconut source)

                return _coconut_tail_call_of(commas)(w.weightGCs)  #404 (line in Coconut source)

        if not _coconut_match_check_1:  #405 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("w" not in _coconut_match_kwargs):  #405 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #405 (line in Coconut source)
                _coconut_match_set_name_w = _coconut_match_args[1]  #405 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, WallTime):  #405 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_data_fields(_coconut_match_temp_20, WallTime, 'WallTime', 0)  #405 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #405 (line in Coconut source)
                        if not _coconut_match_kwargs:  #405 (line in Coconut source)
                            _coconut_match_check_1 = True  #405 (line in Coconut source)
            if _coconut_match_check_1:  #405 (line in Coconut source)
                w = _coconut_match_set_name_w  #405 (line in Coconut source)

                return f"{w.weightWallTime:.3f}s"  #405 (line in Coconut source)

        if not _coconut_match_check_1:  #406 (line in Coconut source)
            if not TYPE_CHECKING:  #406 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[0], Check)) if _coconut_match_args_len == 3 else False  #406 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #406 (line in Coconut source)
                if _coconut_match_args_len == 3:  #406 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[0]  #406 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_args[2]  #406 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_22, Check))) and (_coconut.isinstance(_coconut_match_temp_23, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #406 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_data_fields(_coconut_match_temp_22, Check, 'Check', 0)  #406 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #406 (line in Coconut source)
                        if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #406 (line in Coconut source)
                            if not _coconut_match_kwargs:  #406 (line in Coconut source)
                                _coconut_match_check_1 = True  #406 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #406 (line in Coconut source)
                            _coconut_match_check_1 = None  #406 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_23, Nothing, 'Nothing', 0, ())  #406 (line in Coconut source)
                if _coconut_match_check_1:  #406 (line in Coconut source)

                    return "OK"  #406 (line in Coconut source)

        if not _coconut_match_check_1:  #407 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #407 (line in Coconut source)
                if _coconut_match_args_len == 3:  #407 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_args[0]  #407 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[2]  #407 (line in Coconut source)
                    if ((not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_26, Check))) and (_coconut.isinstance(_coconut_match_temp_27, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #407 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut_match_data_fields(_coconut_match_temp_26, Check, 'Check', 0)  #407 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Just, 'Just', 1)  # type: _coconut_matched_fields  #407 (line in Coconut source)
                        if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_29 is not None):  #407 (line in Coconut source)
                            if not _coconut_match_kwargs:  #407 (line in Coconut source)
                                _coconut_match_check_1 = True  #407 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #407 (line in Coconut source)
                            _coconut_match_check_1 = None  #407 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, Just, 'Just', 1, ())  #407 (line in Coconut source)
                if _coconut_match_check_1:  #407 (line in Coconut source)

                    return "INVALID"  #407 (line in Coconut source)



        if not _coconut_match_check_1:  #399 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _cell', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #399 (line in Coconut source)




def _table(config: Config, results: _coconut.typing.Sequence[Result]) -> str:  #410 (line in Coconut source)
    columns = config.configColumns  #411 (line in Coconut source)
    headings = (list)(map(_heading, columns))  #412 (line in Coconut source)
    rows = [  #413 (line in Coconut source)
        [text for text, _ in headings],  #414 (line in Coconut source)
        *([_cell(c, w, problem) for c in columns] for w, problem in results)]  #415 (line in Coconut source)
    lefts = [left for _, left in headings]  #417 (line in Coconut source)
    _coconut_case_match_to_1 = config.configFormat  #418 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #419 (line in Coconut source)
    if TYPE_CHECKING:  #419 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #419 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Markdown):  #419 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_case_match_to_1, Markdown, 'Markdown', 0)  #419 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #419 (line in Coconut source)
            _coconut_case_match_check_1 = True  #419 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #419 (line in Coconut source)
        marks = [":---" if left else "---:" for left in lefts]  #420 (line in Coconut source)
        return "\n".join(  #421 (line in Coconut source)
            ["|" + "|".join(row) + "|" for row in (rows[0], marks, *rows[1:])])  #422 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #424 (line in Coconut source)
        if TYPE_CHECKING:  #424 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #424 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Plain):  #424 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_data_fields(_coconut_case_match_to_1, Plain, 'Plain', 0)  #424 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #424 (line in Coconut source)
                _coconut_case_match_check_1 = True  #424 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #424 (line in Coconut source)
            widths = [max(_coconut.map(len, column)) for column in zip(*rows)]  #425 (line in Coconut source)
            return "\n".join(  #426 (line in Coconut source)
                ["  ".join(  #427 (line in Coconut source)
                    [_coconut_comp_text.ljust(width) if _coconut_comp_left else _coconut_comp_text.rjust(width)  #428 (line in Coconut source)
                    for _coconut_comp_text, width, _coconut_comp_left in zip(row, widths, lefts)]  #429 (line in Coconut source)
                ).rstrip()  #430 (line in Coconut source)
                for row in rows])  #431 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #418 (line in Coconut source)
        if TYPE_CHECKING:  #418 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #418 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Markdown) or _coconut.isinstance(_coconut_case_match_to_1, Plain):  #418 (line in Coconut source)
                _coconut.match_already_handled()  #418 (line in Coconut source)
            else:  #418 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #418 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #418 (line in Coconut source)
            assert not _coconut.isinstance(config.configFormat, (Markdown, Plain))  #418 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_table)  #410 (line in Coconut source)


def commas(n: int) -> str:  #435 (line in Coconut source)
    """
    commas :: Int -> String
    """  #438 (line in Coconut source)
    return f"{n:,}"  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commas)  #435 (line in Coconut source)


__all__ = [  #442 (line in Coconut source)
    "mainWith",  #443 (line in Coconut source)
    "weighResults",  #444 (line in Coconut source)
    "setColumns",  #445 (line in Coconut source)
    "Column",  #446 (line in Coconut source)
    "Case",  #447 (line in Coconut source)
    "Live",  #448 (line in Coconut source)
    "Check",  #449 (line in Coconut source)
    "Max",  #450 (line in Coconut source)
    "GCs",  #451 (line in Coconut source)
    "WallTime",  #452 (line in Coconut source)
    "setFormat",  #453 (line in Coconut source)
    "Format",  #454 (line in Coconut source)
    "Plain",  #455 (line in Coconut source)
    "Markdown",  #456 (line in Coconut source)
    "setConfig",  #457 (line in Coconut source)
    "Config",  #458 (line in Coconut source)
    "defaultConfig",  #459 (line in Coconut source)
    "func",  #460 (line in Coconut source)
    "func_",  #461 (line in Coconut source)
    "io",  #462 (line in Coconut source)
    "value",  #463 (line in Coconut source)
    "action",  #464 (line in Coconut source)
    "wgroup",  #465 (line in Coconut source)
    "validateAction",  #466 (line in Coconut source)
    "validateFunc",  #467 (line in Coconut source)
    "maxAllocs",  #468 (line in Coconut source)
    "Weigh",  #469 (line in Coconut source)
    "Weight",  #470 (line in Coconut source)
    "Action",  #471 (line in Coconut source)
    "Result",  #472 (line in Coconut source)
    "commas",  #473 (line in Coconut source)
    "report",  #474 (line in Coconut source)
    "reportGroup",  #475 (line in Coconut source)
    "weighFunc",  #476 (line in Coconut source)
    "weighFuncResult",  #477 (line in Coconut source)
    "weighAction",  #478 (line in Coconut source)
    "weighActionResult",  #479 (line in Coconut source)
    "Grouped",  #480 (line in Coconut source)
    "Group",  #481 (line in Coconut source)
    "Singleton"]  #482 (line in Coconut source)
