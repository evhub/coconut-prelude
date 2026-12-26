#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ef88fab

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Database/PostgreSQL/Simple/Transaction.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.PostgreSQL.Simple.Transaction: doing several things or none of them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.base.classes import bind  #5 (line in Coconut source)
from prelude.base.classes import fmap  #5 (line in Coconut source)
from prelude.base.classes import pure  #5 (line in Coconut source)
from prelude.base.classes import seqM  #5 (line in Coconut source)
from prelude.base.deriving import Bounded  #6 (line in Coconut source)
from prelude.base.deriving import Enum  #6 (line in Coconut source)
from prelude.base.deriving import Ord  #6 (line in Coconut source)
from prelude.base.deriving import Read  #6 (line in Coconut source)
from prelude.base.deriving import deriving  #6 (line in Coconut source)
from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Unit  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)
from prelude.Control.Exception import catch  #10 (line in Coconut source)
from prelude.Control.Exception import mask  #10 (line in Coconut source)
from prelude.Control.Exception import onException  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #10 (line in Coconut source)
from prelude.Control.Exception import try_  #10 (line in Coconut source)
from prelude.Control.Monad import void  #11 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import isFailedTransactionError  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import isNoActiveTransactionError  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Errors import isSerializationError  #12 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import Connection  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import SqlError  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import execute_  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Internal import newTempName  #15 (line in Coconut source)
from prelude.Database.PostgreSQL.Simple.Types import Savepoint  #18 (line in Coconut source)


@deriving(Ord, Enum, Bounded, Read)  #21 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('IsolationLevel'))  #22 (line in Coconut source)
class _coconut_union_IsolationLevel(_coconut.union_base):  #22 (line in Coconut source)
    """
    data IsolationLevel = DefaultIsolationLevel | ReadCommitted | RepeatableRead | Serializable
    -- what a transaction sees of others: with ReadCommitted, whatever has
    --  been committed before each of its statements; with RepeatableRead,
    --  only what had been when it started; and with Serializable, it's as if
    --  it was the only one, though it can fail, and then has to be tried
    --  again. The default is the database's setting, usually ReadCommitted
    """  #30 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    if TYPE_CHECKING:  #22 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultIsolationLevel], _coconut.typing.Type[ReadCommitted], _coconut.typing.Type[RepeatableRead], _coconut.typing.Type[Serializable]], ...]]'  #22 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IsolationLevel]]'  #22 (line in Coconut source)
    else:  #22 (line in Coconut source)
        _coconut_union_variants = ('DefaultIsolationLevel', 'ReadCommitted', 'RepeatableRead', 'Serializable')  #22 (line in Coconut source)
class DefaultIsolationLevel(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("DefaultIsolationLevel", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class ReadCommitted(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("ReadCommitted", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class RepeatableRead(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("RepeatableRead", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class Serializable(_coconut_union_IsolationLevel, _coconut.collections.namedtuple("Serializable", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)



if TYPE_CHECKING:  #22 (line in Coconut source)
    IsolationLevel = DefaultIsolationLevel | ReadCommitted | RepeatableRead | Serializable  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    _coconut_union_IsolationLevel.__union_variants__ = (DefaultIsolationLevel, ReadCommitted, RepeatableRead, Serializable)  #22 (line in Coconut source)
    _coconut_union_IsolationLevel.__union__ = _coconut_union_IsolationLevel  #22 (line in Coconut source)
    IsolationLevel = _coconut_union_IsolationLevel  #22 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #37 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ReadWriteMode'))  #38 (line in Coconut source)
class _coconut_union_ReadWriteMode(_coconut.union_base):  #38 (line in Coconut source)
    """
    data ReadWriteMode = DefaultReadWriteMode | ReadWrite | ReadOnly
    """  #41 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    if TYPE_CHECKING:  #38 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DefaultReadWriteMode], _coconut.typing.Type[ReadWrite], _coconut.typing.Type[ReadOnly]], ...]]'  #38 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ReadWriteMode]]'  #38 (line in Coconut source)
    else:  #38 (line in Coconut source)
        _coconut_union_variants = ('DefaultReadWriteMode', 'ReadWrite', 'ReadOnly')  #38 (line in Coconut source)
class DefaultReadWriteMode(_coconut_union_ReadWriteMode, _coconut.collections.namedtuple("DefaultReadWriteMode", ()), _coconut.union_variant):  #42 (line in Coconut source)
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

class ReadWrite(_coconut_union_ReadWriteMode, _coconut.collections.namedtuple("ReadWrite", ()), _coconut.union_variant):  #43 (line in Coconut source)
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

class ReadOnly(_coconut_union_ReadWriteMode, _coconut.collections.namedtuple("ReadOnly", ()), _coconut.union_variant):  #44 (line in Coconut source)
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



if TYPE_CHECKING:  #38 (line in Coconut source)
    ReadWriteMode = DefaultReadWriteMode | ReadWrite | ReadOnly  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    _coconut_union_ReadWriteMode.__union_variants__ = (DefaultReadWriteMode, ReadWrite, ReadOnly)  #38 (line in Coconut source)
    _coconut_union_ReadWriteMode.__union__ = _coconut_union_ReadWriteMode  #38 (line in Coconut source)
    ReadWriteMode = _coconut_union_ReadWriteMode  #38 (line in Coconut source)

@deriving(Read)  #47 (line in Coconut source)
class TransactionMode(_coconut.NamedTuple("TransactionMode", [("isolationLevel", 'IsolationLevel'), ("readWriteMode", 'ReadWriteMode')])):  #48 (line in Coconut source)
    """
    data TransactionMode = TransactionMode { isolationLevel :: IsolationLevel, readWriteMode :: ReadWriteMode }
    """  #54 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('isolationLevel', 'readWriteMode')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        isolationLevel: IsolationLevel  #48 (line in Coconut source)
        readWriteMode: ReadWriteMode  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (isolationLevel, readWriteMode,) = _coconut.data_field_getters(2)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        isolationLevel: IsolationLevel=DefaultIsolationLevel(),  #49 (line in Coconut source)
        readWriteMode: ReadWriteMode=DefaultReadWriteMode()):  #50 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (isolationLevel, readWriteMode))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #48 (line in Coconut source)
        _field_defaults = {"isolationLevel": __new__.__defaults__[0], "readWriteMode": __new__.__defaults__[1]}  #48 (line in Coconut source)
    __record_syntax__ = True  #55 (line in Coconut source)


    #: defaultTransactionMode :: TransactionMode
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('isolationLevel', 'readWriteMode'))  #55 (line in Coconut source)

defaultTransactionMode: TransactionMode = TransactionMode()  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)

#: defaultIsolationLevel :: IsolationLevel
defaultIsolationLevel: IsolationLevel = DefaultIsolationLevel()  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)

#: defaultReadWriteMode :: ReadWriteMode
defaultReadWriteMode: ReadWriteMode = DefaultReadWriteMode()  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


# Transactions:


_LEVELS = {  #71 (line in Coconut source)
    DefaultIsolationLevel(): "",  #72 (line in Coconut source)
    ReadCommitted(): " ISOLATION LEVEL READ COMMITTED",  #73 (line in Coconut source)
    RepeatableRead(): " ISOLATION LEVEL REPEATABLE READ",  #74 (line in Coconut source)
    Serializable(): " ISOLATION LEVEL SERIALIZABLE"}  #75 (line in Coconut source)

_MODES = {  #78 (line in Coconut source)
    DefaultReadWriteMode(): "", ReadWrite(): " READ WRITE", ReadOnly(): " READ ONLY"}  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def beginMode(mode: TransactionMode, conn: Connection) -> IO[Unit]:  #83 (line in Coconut source)
    """
    beginMode :: TransactionMode -> Connection -> IO ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(void)(  #87 (line in Coconut source)
        execute_(  #88 (line in Coconut source)
            conn, "BEGIN" + _LEVELS[mode.isolationLevel] + _MODES[mode.readWriteMode]))  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beginMode)  #83 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def beginLevel(level: IsolationLevel, conn: Connection) -> IO[Unit]:  #94 (line in Coconut source)
    """
    beginLevel :: IsolationLevel -> Connection -> IO ()
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(beginMode)(TransactionMode(isolationLevel=level), conn)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(beginLevel)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def begin(conn: Connection) -> IO[Unit]:  #101 (line in Coconut source)
    """
    begin :: Connection -> IO ()
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(beginMode)(defaultTransactionMode, conn)  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(begin)  #101 (line in Coconut source)


@_coconut_tco  #108 (line in Coconut source)
def commit(conn: Connection) -> IO[Unit]:  #108 (line in Coconut source)
    """
    commit :: Connection -> IO ()
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(void)(execute_(conn, "COMMIT"))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(commit)  #108 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def rollback(conn: Connection) -> IO[Unit]:  #115 (line in Coconut source)
    """
    rollback :: Connection -> IO ()
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(void)(execute_(conn, "ROLLBACK"))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rollback)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _undo(conn: Connection) -> IO[Unit]:  #122 (line in Coconut source)
    """Roll back, unless the connection is gone (which does that by itself)."""  #123 (line in Coconut source)
    @_coconut_tco  #124 (line in Coconut source)
    def _coconut_lambda_0(_: _coconut.typing.Union[OSError, SqlError]):  #124 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #124 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"_coconut": lambda: _coconut, "OSError": lambda: OSError, "SqlError": lambda: SqlError})  #124 (line in Coconut source)



    return _coconut_tail_call_of(catch)(rollback(conn), _coconut_lambda_0)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_undo)  #122 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #134 (line in Coconut source)
def withTransactionMode(  #127 (line in Coconut source)
    mode: TransactionMode,  #128 (line in Coconut source)
    conn: Connection,  #129 (line in Coconut source)
    action: IO[_coconut_typevar_A_0]  #130 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #131 (line in Coconut source)
    """
    withTransactionMode :: TransactionMode -> Connection -> IO a -> IO a
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: (seqM)(beginMode(mode, conn), _finished(conn, restore(action))))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransactionMode)  #127 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def _finished(conn: Connection, action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #138 (line in Coconut source)
    return _coconut_tail_call_of((bind))(((onException)(action, _undo(conn))), (lambda x: (fmap)(const(x), commit(conn))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #138 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #147 (line in Coconut source)
def withTransaction(conn: Connection, action: IO[_coconut_typevar_A_2]) -> IO[_coconut_typevar_A_2]:  #142 (line in Coconut source)
    """
    withTransaction :: Connection -> IO a -> IO a
    -- does all of action or, if it raises an exception, none of it; for one
    --  inside of another, use withSavepoint
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(withTransactionMode)(defaultTransactionMode, conn, action)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransaction)  #142 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #151 (line in Coconut source)

@_coconut_tco  #158 (line in Coconut source)
def withTransactionLevel(  #151 (line in Coconut source)
    level: IsolationLevel,  #152 (line in Coconut source)
    conn: Connection,  #153 (line in Coconut source)
    action: IO[_coconut_typevar_A_3]  #154 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_3]:  #155 (line in Coconut source)
    """
    withTransactionLevel :: IsolationLevel -> Connection -> IO a -> IO a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(withTransactionMode)(TransactionMode(isolationLevel=level), conn, action)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransactionLevel)  #151 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #162 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def withTransactionSerializable(conn: Connection, action: IO[_coconut_typevar_A_4]) -> IO[_coconut_typevar_A_4]:  #162 (line in Coconut source)
    """
    withTransactionSerializable :: Connection -> IO a -> IO a
    -- does action again as long as another transaction gets in its way, so it
    --  shouldn't do anything outside of the database
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(withTransactionModeRetry)(  #168 (line in Coconut source)
        TransactionMode(Serializable(), ReadWrite()), isSerializationError, conn, action)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransactionSerializable)  #162 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def withTransactionModeRetry(  #173 (line in Coconut source)
    mode: TransactionMode,  #174 (line in Coconut source)
    shouldRetry: _coconut.typing.Callable[[SqlError], bool],  #175 (line in Coconut source)
    conn: Connection,  #176 (line in Coconut source)
    action: IO[_coconut_typevar_A_5]  #177 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_5]:  #178 (line in Coconut source)
    """
    withTransactionModeRetry :: TransactionMode -> (SqlError -> Bool) -> Connection -> IO a -> IO a
    -- does action again after the errors that should be
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(withTransactionModeRetry_)(SqlError, mode, shouldRetry, conn, action)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransactionModeRetry)  #173 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #186 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", bound='BaseException', infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #196 (line in Coconut source)
def withTransactionModeRetry_(  #186 (line in Coconut source)
    exc_type: type[_coconut_typevar_E_0],  #187 (line in Coconut source)
    mode: TransactionMode,  #188 (line in Coconut source)
    shouldRetry: _coconut.typing.Callable[[_coconut_typevar_E_0], bool],  #189 (line in Coconut source)
    conn: Connection,  #190 (line in Coconut source)
    action: IO[_coconut_typevar_A_6]  #191 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #192 (line in Coconut source)
    """
    withTransactionModeRetry' :: Exception e => TransactionMode -> (e -> Bool) -> Connection -> IO a -> IO a
    -- the same, for any type of exception
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(mask)(lambda restore: _retrying(exc_type, mode, shouldRetry, conn, restore(action)))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTransactionModeRetry_)  #186 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #201 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", bound='BaseException', infer_variance=True)  #201 (line in Coconut source)

@do  #200 (line in Coconut source)
async def _retrying(  #201 (line in Coconut source)
    exc_type: type[_coconut_typevar_E_1],  #202 (line in Coconut source)
    mode: TransactionMode,  #203 (line in Coconut source)
    shouldRetry: _coconut.typing.Callable[[_coconut_typevar_E_1], bool],  #204 (line in Coconut source)
    conn: Connection,  #205 (line in Coconut source)
    action: IO[_coconut_typevar_A_7]  #206 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_7]:  #207 (line in Coconut source)
    await beginMode(mode, conn)  #208 (line in Coconut source)
    # (committing can be what fails, after which there's nothing to roll back)
    result: Either[_coconut_typevar_E_1, _coconut_typevar_A_7] = await try_(_finished(conn, action), exc_type)  #210 (line in Coconut source)
    return either(  #211 (line in Coconut source)
        lambda err: (  #212 (line in Coconut source)
            _retrying(exc_type, mode, shouldRetry, conn, action)  #213 (line in Coconut source)
            if shouldRetry(err)  #214 (line in Coconut source)
            else throwIO(err)),  #215 (line in Coconut source)
        pure,  #217 (line in Coconut source)
        result)  #218 (line in Coconut source)


# Savepoints:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_retrying)  #200 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def newSavepoint(conn: Connection) -> IO[Savepoint]:  #225 (line in Coconut source)
    """
    newSavepoint :: Connection -> IO Savepoint
    """  #228 (line in Coconut source)
    return _coconut_tail_call_of((bind))(newTempName(conn),  #229 (line in Coconut source)
        (lambda name: (fmap)(const(Savepoint(name)), execute_(conn, f"SAVEPOINT {name}"))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newSavepoint)  #225 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def releaseSavepoint(conn: Connection, savepoint: Savepoint) -> IO[Unit]:  #234 (line in Coconut source)
    """
    releaseSavepoint :: Connection -> Savepoint -> IO ()
    -- forgets it, and keeps what was done since
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(void)(execute_(conn, f"RELEASE SAVEPOINT {savepoint.name}"))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(releaseSavepoint)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def rollbackToSavepoint(conn: Connection, savepoint: Savepoint) -> IO[Unit]:  #242 (line in Coconut source)
    """
    rollbackToSavepoint :: Connection -> Savepoint -> IO ()
    -- undoes what was done since, and keeps the savepoint
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(void)(execute_(conn, f"ROLLBACK TO SAVEPOINT {savepoint.name}"))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rollbackToSavepoint)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def rollbackToAndReleaseSavepoint(conn: Connection, savepoint: Savepoint) -> IO[Unit]:  #250 (line in Coconut source)
    """
    rollbackToAndReleaseSavepoint :: Connection -> Savepoint -> IO ()
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(void)(execute_(  #254 (line in Coconut source)
        conn,  #255 (line in Coconut source)
        f"ROLLBACK TO SAVEPOINT {savepoint.name}; RELEASE SAVEPOINT {savepoint.name}"))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rollbackToAndReleaseSavepoint)  #250 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def withSavepoint(conn: Connection, action: IO[_coconut_typevar_A_8]) -> IO[_coconut_typevar_A_8]:  #260 (line in Coconut source)
    """
    withSavepoint :: Connection -> IO a -> IO a
    -- does all of action or none of it, within a transaction. (If something in
    --  it went wrong and was caught, it's none of it)
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #266 (line in Coconut source)
        lambda restore: (bind)(newSavepoint(conn),  #267 (line in Coconut source)
            (lambda savepoint: _saved(conn, savepoint, restore(action)))))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withSavepoint)  #260 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #274 (line in Coconut source)

@do  #273 (line in Coconut source)
async def _saved(conn: Connection, savepoint: Savepoint, action: IO[_coconut_typevar_A_9]) -> IO[_coconut_typevar_A_9]:  #274 (line in Coconut source)
    undo = rollbackToAndReleaseSavepoint(conn, savepoint)  #275 (line in Coconut source)
    result = await ((onException)(action, undo))  #276 (line in Coconut source)
    @_coconut_tco  #277 (line in Coconut source)
    def _coconut_lambda_1(err: SqlError):  #277 (line in Coconut source)
        if isFailedTransactionError(err):  #278 (line in Coconut source)
            return undo  #278 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(err)  #278 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"SqlError": lambda: SqlError})  #277 (line in Coconut source)



    await catch(releaseSavepoint(conn, savepoint), _coconut_lambda_1)  #277 (line in Coconut source)
    return pure(result)  #280 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_saved)  #273 (line in Coconut source)


__all__ = [  #283 (line in Coconut source)
    "Savepoint",  #284 (line in Coconut source)
    "isSerializationError",  #285 (line in Coconut source)
    "isNoActiveTransactionError",  #286 (line in Coconut source)
    "isFailedTransactionError",  #287 (line in Coconut source)
    "IsolationLevel",  #288 (line in Coconut source)
    "DefaultIsolationLevel",  #289 (line in Coconut source)
    "ReadCommitted",  #290 (line in Coconut source)
    "RepeatableRead",  #291 (line in Coconut source)
    "Serializable",  #292 (line in Coconut source)
    "ReadWriteMode",  #293 (line in Coconut source)
    "DefaultReadWriteMode",  #294 (line in Coconut source)
    "ReadWrite",  #295 (line in Coconut source)
    "ReadOnly",  #296 (line in Coconut source)
    "TransactionMode",  #297 (line in Coconut source)
    "defaultTransactionMode",  #298 (line in Coconut source)
    "defaultIsolationLevel",  #299 (line in Coconut source)
    "defaultReadWriteMode",  #300 (line in Coconut source)
    "beginMode",  #301 (line in Coconut source)
    "beginLevel",  #302 (line in Coconut source)
    "begin",  #303 (line in Coconut source)
    "commit",  #304 (line in Coconut source)
    "rollback",  #305 (line in Coconut source)
    "withTransactionMode",  #306 (line in Coconut source)
    "withTransaction",  #307 (line in Coconut source)
    "withTransactionLevel",  #308 (line in Coconut source)
    "withTransactionSerializable",  #309 (line in Coconut source)
    "withTransactionModeRetry",  #310 (line in Coconut source)
    "withTransactionModeRetry_",  #311 (line in Coconut source)
    "newSavepoint",  #312 (line in Coconut source)
    "releaseSavepoint",  #313 (line in Coconut source)
    "rollbackToSavepoint",  #314 (line in Coconut source)
    "rollbackToAndReleaseSavepoint",  #315 (line in Coconut source)
    "withSavepoint"]  #316 (line in Coconut source)
