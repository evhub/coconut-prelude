#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4e246684

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Test/DejaFu/Conc/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Test.DejaFu.Conc.Internal: running an IO action whose threads take turns.

The primitives that threads interact by, like takeMVar, are each an IO of a
named function with its arguments given to it by $ (see base/io). Here, _MODELS
has what each of those functions does to a _Context, which holds the threads as
values instead of running them. Any other primitive is just called, as a single
step that no other thread can interrupt.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
import functools as _functools  #12 (line in Coconut source)

import prelude.Control.Concurrent as _threads  #14 (line in Coconut source)
import prelude.Control.Exception as _exceptions  #15 (line in Coconut source)
import prelude.Control.Monad.STM as _stm  #16 (line in Coconut source)
import prelude.Data.IORef as _iorefs  #17 (line in Coconut source)
from prelude.base.classes import bind  #18 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.io import asIO  #19 (line in Coconut source)
from prelude.base.io import unIO  #19 (line in Coconut source)
from prelude.base.masking import MaskingState  #20 (line in Coconut source)
from prelude.base.masking import Unmasked  #20 (line in Coconut source)
from prelude.base.masking import MaskedInterruptible  #20 (line in Coconut source)
from prelude.base.masking import _masking_state  #20 (line in Coconut source)
from prelude.base.masking import _stronger  #20 (line in Coconut source)
from prelude.base.trampoline import Bind  #27 (line in Coconut source)
from prelude.base.types import Either  #28 (line in Coconut source)
from prelude.base.types import Just  #28 (line in Coconut source)
from prelude.base.types import Left  #28 (line in Coconut source)
from prelude.base.types import Maybe  #28 (line in Coconut source)
from prelude.base.types import Nothing  #28 (line in Coconut source)
from prelude.base.types import Right  #28 (line in Coconut source)
from prelude.base.types import Unit  #28 (line in Coconut source)
from prelude.base.types import nothing  #28 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _is_empty  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _new_full  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _put  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _read  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _take  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _try_put  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _try_read  #29 (line in Coconut source)
from prelude.Control.Concurrent.MVar import _try_take  #29 (line in Coconut source)
from prelude.Test.DejaFu.Internal import ConcurrencyState  #40 (line in Coconut source)
from prelude.Test.DejaFu.Internal import commitThreadId  #40 (line in Coconut source)
from prelude.Test.DejaFu.Internal import decisionOf  #40 (line in Coconut source)
from prelude.Test.DejaFu.Internal import initialCState  #40 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Prior  #46 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import Scheduler  #46 (line in Coconut source)
from prelude.Test.DejaFu.Schedule import roundRobinSchedNP  #46 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Test.DejaFu.Types")  # NOQA (all of the actions)  #47 (line in Coconut source)
from prelude.Test.DejaFu.Types import *  # NOQA (all of the actions)  #47 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of the actions)  #47 (line in Coconut source)


# Threads:


class _Op(_coconut.NamedTuple("_Op", [("lookahead", 'Lookahead'), ("step", '_coconut.typing.Callable[[T.Any, int], _Stepped]')])):  #53 (line in Coconut source)
    """What a thread will do next: step(context, thread) does it."""  #54 (line in Coconut source)


    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('lookahead', 'step')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        lookahead: Lookahead  #53 (line in Coconut source)
        step: _coconut.typing.Callable[[T.Any, int], _Stepped]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (lookahead, step,) = _coconut.data_field_getters(2)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('lookahead', 'step'))  #53 (line in Coconut source)

class _Handler(_coconut.NamedTuple("_Handler", [("recover", '_coconut.typing.Callable[[BaseException], Maybe[T.Any]]'), ("done", '_coconut.typing.Callable[[T.Any], T.Any]'), ("masking", 'MaskingState')])):  #57 (line in Coconut source)
    """
    A frame for catching exceptions: recover(exc) is just an action that handles
    exc, if it does, and done(x) is the result if there was no exception but x.
    """  #65 (line in Coconut source)


    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ('recover', 'done', 'masking')  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        recover: _coconut.typing.Callable[[BaseException], Maybe[T.Any]]  #57 (line in Coconut source)
        done: _coconut.typing.Callable[[T.Any], T.Any]  #57 (line in Coconut source)
        masking: MaskingState  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (recover, done, masking,) = _coconut.data_field_getters(3)  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('recover', 'done', 'masking'))  #57 (line in Coconut source)

class _Restore(_coconut.NamedTuple("_Restore", [("restoring", 'bool'), ("masking", 'MaskingState')])):  #68 (line in Coconut source)
    """A frame for going back to a masking state."""  #69 (line in Coconut source)


    #: what's left to do with a result, innermost first: functions, _Handlers, and _Restores
    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('restoring', 'masking')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        restoring: bool  #68 (line in Coconut source)
        masking: MaskingState  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (restoring, masking,) = _coconut.data_field_getters(2)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('restoring', 'masking'))  #68 (line in Coconut source)

if TYPE_CHECKING:  #73 (line in Coconut source)
    _Frames = _coconut.TypeAliasType("_Frames", 'T.Tuple[T.Any, ...]')  # type: _coconut.typing.TypeAlias  #73 (line in Coconut source)
else:  #73 (line in Coconut source)
    _Frames = _coconut_type_alias('_Frames', 'T.Tuple[T.Any, ...]', _coconut.globals())  #73 (line in Coconut source)



class _coconut_union__Blocked(_coconut.union_base):  #76 (line in Coconut source)
    """What a thread is waiting for."""  #77 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    if TYPE_CHECKING:  #76 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_OnFull], _coconut.typing.Type[_OnEmpty], _coconut.typing.Type[_OnTVars], _coconut.typing.Type[_OnMask], _coconut.typing.Type[_OnEnd]], ...]]'  #76 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Blocked]]'  #76 (line in Coconut source)
    else:  #76 (line in Coconut source)
        _coconut_union_variants = ('_OnFull', '_OnEmpty', '_OnTVars', '_OnMask', '_OnEnd')  #76 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Blocked = _coconut.class_named(_coconut_py_str('_Blocked'))(_coconut_union__Blocked)  #76 (line in Coconut source)
class _OnFull(_coconut_union__Blocked, _coconut.NamedTuple("_OnFull", [("mvar", 'int')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('mvar',)  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        mvar: int  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mvar,) = _coconut.data_field_getters(1)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mvar',))  #78 (line in Coconut source)
class _OnEmpty(_coconut_union__Blocked, _coconut.NamedTuple("_OnEmpty", [("mvar", 'int')]), _coconut.union_variant):  #79 (line in Coconut source)
    __slots__ = ()  #79 (line in Coconut source)
    _coconut_is_data = True  #79 (line in Coconut source)
    __match_args__ = ('mvar',)  #79 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #79 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #79 (line in Coconut source)
    def __eq__(self, other):  #79 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #79 (line in Coconut source)
    def __hash__(self):  #79 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #79 (line in Coconut source)
    if not TYPE_CHECKING:  #79 (line in Coconut source)
        mvar: int  #79 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #79 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #79 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #79 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #79 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #79 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (mvar,) = _coconut.data_field_getters(1)  #79 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('mvar',))  #79 (line in Coconut source)
class _OnTVars(_coconut_union__Blocked, _coconut.NamedTuple("_OnTVars", [("tvars", 'frozenset[int]')]), _coconut.union_variant):  #80 (line in Coconut source)
    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('tvars',)  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        tvars: frozenset[int]  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tvars,) = _coconut.data_field_getters(1)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tvars',))  #80 (line in Coconut source)
class _OnMask(_coconut_union__Blocked, _coconut.NamedTuple("_OnMask", [("thread", 'int')]), _coconut.union_variant):  #81 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    _coconut_is_data = True  #81 (line in Coconut source)
    __match_args__ = ('thread',)  #81 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #81 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #81 (line in Coconut source)
    def __eq__(self, other):  #81 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #81 (line in Coconut source)
    def __hash__(self):  #81 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #81 (line in Coconut source)
    if not TYPE_CHECKING:  #81 (line in Coconut source)
        thread: int  #81 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #81 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #81 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #81 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #81 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #81 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thread,) = _coconut.data_field_getters(1)  #81 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #81 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thread',))  #81 (line in Coconut source)
class _OnEnd(_coconut_union__Blocked, _coconut.NamedTuple("_OnEnd", [("thread", 'int')]), _coconut.union_variant):  #82 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    _coconut_is_data = True  #82 (line in Coconut source)
    __match_args__ = ('thread',)  #82 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #82 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #82 (line in Coconut source)
    def __eq__(self, other):  #82 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #82 (line in Coconut source)
    def __hash__(self):  #82 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #82 (line in Coconut source)
    if not TYPE_CHECKING:  #82 (line in Coconut source)
        thread: int  #82 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #82 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #82 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #82 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #82 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #82 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (thread,) = _coconut.data_field_getters(1)  #82 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #82 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('thread',))  #82 (line in Coconut source)


if TYPE_CHECKING:  #76 (line in Coconut source)
    _Blocked: _coconut.typing.TypeAlias = _OnFull | _OnEmpty | _OnTVars | _OnMask | _OnEnd  #76 (line in Coconut source)
else:  #76 (line in Coconut source)
    _coconut_union__Blocked.__union_variants__ = (_OnFull, _OnEmpty, _OnTVars, _OnMask, _OnEnd)  #76 (line in Coconut source)
    _coconut_union__Blocked.__union__ = _coconut_union__Blocked  #76 (line in Coconut source)
    _Blocked = _coconut_union__Blocked  #76 (line in Coconut source)

class _Thread(_coconut.NamedTuple("_Thread", [("op", '_Op'), ("frames", '_Frames'), ("masking", 'MaskingState'), ("blocked", '_coconut.typing.Optional[_Blocked]')])):  #85 (line in Coconut source)
    """A thread, which starts with the masking state of the one that forked it."""  #86 (line in Coconut source)

    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('op', 'frames', 'masking', 'blocked')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        op: _Op  #85 (line in Coconut source)
        frames: _Frames  #85 (line in Coconut source)
        masking: MaskingState  #85 (line in Coconut source)
        blocked: _coconut.typing.Optional[_Blocked]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (op, frames, masking, blocked,) = _coconut.data_field_getters(4)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    def __new__(cls, op: _Op, frames: _Frames, masking: MaskingState, blocked: _coconut.typing.Optional[_Blocked]=None):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (op, frames, masking, blocked))  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #85 (line in Coconut source)
        _field_defaults = {"blocked": __new__.__defaults__[0]}  #85 (line in Coconut source)

    @property  #88 (line in Coconut source)
    def interruptible(self) -> bool:  #89 (line in Coconut source)
        """Whether an exception that's thrown to it arrives at once."""  #90 (line in Coconut source)
        return (isinstance)(self.masking, Unmasked) or (  #91 (line in Coconut source)
            (isinstance)(self.masking, MaskedInterruptible) and self.blocked is not None)  #92 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('op', 'frames', 'masking', 'blocked'))  #91 (line in Coconut source)

class _Names():  #96 (line in Coconut source)
    """
    The numbers of what a program has made, of each kind, which it gets when
    it's first seen (so that something that was made outside of the program can
    be used in it).
    """  #101 (line in Coconut source)
    __slots__ = ("_numbers",)  #102 (line in Coconut source)

    def __init__(self) -> None:  #104 (line in Coconut source)
        self._numbers: T.Dict[str, T.Dict[T.Any, int]] = {}  # NOQA (setting the fields of a new object)  #105 (line in Coconut source)


    @_coconut_tco  #107 (line in Coconut source)
    def of(self, kind: str, x: T.Any) -> int:  #107 (line in Coconut source)
        known = self._numbers.setdefault(kind, {})  #108 (line in Coconut source)
        return _coconut_tail_call_of(known.setdefault)(x, len(known))  # NOQA (naming x if it's new)  #109 (line in Coconut source)


    @_coconut_tco  #111 (line in Coconut source)
    def count(self, kind: str) -> int:  #111 (line in Coconut source)
        return _coconut_tail_call_of(len)(self._numbers.get(kind, ()))  #111 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #111 (line in Coconut source)

class _Context(_coconut.NamedTuple("_Context", [("names", '_Names'), ("memtype", 'MemType'), ("threads", 'T.Mapping[int, _Thread]'), ("forked", 'int'), ("result", 'Maybe[T.Any]'), ("buffers", 'T.Mapping[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]]), T.Tuple[(_coconut.typing.Tuple[int, T.Any, T.Any]), ...]]'), ("invariants", 'T.Tuple[IO[T.Any], ...]'), ("cstate", 'ConcurrencyState')])):  #114 (line in Coconut source)
    """
    The state of an execution: the threads, how many have been forked, the main
    one's result once it has ended, and the writes that each thread has made to
    IORefs but that others can't see yet, as (its number, the IORef, what was
    written), either all in one order or for one IORef.
    """  #129 (line in Coconut source)

    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('names', 'memtype', 'threads', 'forked', 'result', 'buffers', 'invariants', 'cstate')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        names: _Names  #114 (line in Coconut source)
        memtype: MemType  #114 (line in Coconut source)
        threads: T.Mapping[int, _Thread]  #114 (line in Coconut source)
        forked: int  #114 (line in Coconut source)
        result: Maybe[T.Any]  #114 (line in Coconut source)
        buffers: T.Mapping[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]]), T.Tuple[(_coconut.typing.Tuple[int, T.Any, T.Any]), ...]]  #114 (line in Coconut source)
        invariants: T.Tuple[IO[T.Any], ...]  #114 (line in Coconut source)
        cstate: ConcurrencyState  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (names, memtype, threads, forked, result, buffers, invariants, cstate,) = _coconut.data_field_getters(8)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    def __new__(cls,  #114 (line in Coconut source)
        names: _Names,  #115 (line in Coconut source)
        memtype: MemType,  #116 (line in Coconut source)
        threads: T.Mapping[int, _Thread]={},  #117 (line in Coconut source)
        forked: int=0,  #118 (line in Coconut source)
        result: Maybe[T.Any]=nothing,  #119 (line in Coconut source)
        buffers: T.Mapping[(_coconut.typing.Tuple[int, _coconut.typing.Optional[int]]), T.Tuple[(_coconut.typing.Tuple[int, T.Any, T.Any]), ...]]={},  #120 (line in Coconut source)
        invariants: T.Tuple[IO[T.Any], ...]=(),  #121 (line in Coconut source)
        cstate: ConcurrencyState=initialCState):  #122 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (names, memtype, threads, forked, result, buffers, invariants, cstate))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2], 5: __new__.__defaults__[3], 6: __new__.__defaults__[4], 7: __new__.__defaults__[5]}  #114 (line in Coconut source)
        _field_defaults = {"threads": __new__.__defaults__[0], "forked": __new__.__defaults__[1], "result": __new__.__defaults__[2], "buffers": __new__.__defaults__[3], "invariants": __new__.__defaults__[4], "cstate": __new__.__defaults__[5]}  #114 (line in Coconut source)

    @_coconut_tco  #131 (line in Coconut source)
    def with_thread(self, tid: int, thread: _Thread) -> _Context:  #131 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(threads={**self.threads, tid: thread})  #132 (line in Coconut source)


    def without(self, tid: int) -> _Context:  #134 (line in Coconut source)
        """Without a thread, which has ended."""  #135 (line in Coconut source)
        return self._replace(  #136 (line in Coconut source)
            threads={t: thread for t, thread in self.threads.items() if t != tid}  #137 (line in Coconut source)
            ).woken(_OnEnd(tid))[0].woken(_OnMask(tid))[0]  #138 (line in Coconut source)


    @_coconut_tco  #140 (line in Coconut source)
    def going_on(  #140 (line in Coconut source)
        self,  #141 (line in Coconut source)
        tid: int,  #142 (line in Coconut source)
        op: _Op,  #143 (line in Coconut source)
        frames: _Frames,  #144 (line in Coconut source)
        masking: _coconut.typing.Optional[MaskingState]=None  #145 (line in Coconut source)
        ) -> _Context:  #146 (line in Coconut source)
        """With what a thread will do next, and maybe a new masking state."""  #147 (line in Coconut source)
        return _coconut_tail_call_of(self.with_thread)(  #148 (line in Coconut source)
            tid, _Thread(op, frames, (self.threads[tid].masking if masking is None else masking)))  #149 (line in Coconut source)


    @_coconut_tco  #152 (line in Coconut source)
    def running(  #152 (line in Coconut source)
        self,  #153 (line in Coconut source)
        tid: int,  #154 (line in Coconut source)
        io: T.Any,  #155 (line in Coconut source)
        frames: _coconut.typing.Optional[_Frames]=None,  #156 (line in Coconut source)
        masking: _coconut.typing.Optional[MaskingState]=None  #157 (line in Coconut source)
        ) -> _Context:  #158 (line in Coconut source)
        """With a thread about to run io, and then its frames, or some others."""  #159 (line in Coconut source)
        return _coconut_tail_call_of(self.going_on)(  #160 (line in Coconut source)
            tid,  #161 (line in Coconut source)
            *_settle(  #162 (line in Coconut source)
                self.names, io, self.threads[tid].frames if frames is None else frames),  #163 (line in Coconut source)
            masking=masking)  #165 (line in Coconut source)


    @_coconut_tco  #168 (line in Coconut source)
    def giving(self, tid: int, result: Expected) -> _Context:  #168 (line in Coconut source)
        """With the result of what a thread did given to its frames."""  #169 (line in Coconut source)
        frames = self.threads[tid].frames  #170 (line in Coconut source)
        return _coconut_tail_call_of(self.going_on)(tid, *(  #171 (line in Coconut source)
            _give(self.names, result.result, frames) if result  #172 (line in Coconut source)
            else (_throwing(result.error), frames)))  #173 (line in Coconut source)


    @_coconut_tco  #176 (line in Coconut source)
    def returning(self, tid: int, x: T.Any) -> _Context:  #176 (line in Coconut source)
        return _coconut_tail_call_of(self.giving)(tid, Expected(x))  #176 (line in Coconut source)


    @_coconut_tco  #178 (line in Coconut source)
    def blocking(self, tid: int, blocked: _Blocked) -> _Context:  #178 (line in Coconut source)
        return _coconut_tail_call_of(self.with_thread)(tid, self.threads[tid]._replace(blocked=blocked))  #179 (line in Coconut source)


    def woken(self, reason: _Blocked) -> (_coconut.typing.Tuple[_Context, T.Tuple[int, ...]]):  #181 (line in Coconut source)
        """With the threads that were waiting for something woken, and which those were."""  #182 (line in Coconut source)
        waiting = tuple(  #183 (line in Coconut source)
            (t for t, thread in self.threads.items()  #184 (line in Coconut source)
            if thread.blocked is not None and _ends_wait(reason, thread.blocked)))  #185 (line in Coconut source)
        threads = {  #187 (line in Coconut source)
            t: thread._replace(blocked=None) if t in waiting else thread  #188 (line in Coconut source)
            for t, thread in self.threads.items()}  #189 (line in Coconut source)
        return (self._replace(threads=threads) if waiting else self, waiting)  #191 (line in Coconut source)


    def seen(self, tid: int, r: int, ref: T.Any) -> T.Any:  #193 (line in Coconut source)
        """What a thread sees in an IORef: the last thing that it wrote itself, if others can't see that yet."""  #194 (line in Coconut source)
        written = [  #195 (line in Coconut source)
            x  #196 (line in Coconut source)
            for (t, _), writes in self.buffers.items() if t == tid  #197 (line in Coconut source)
            for number, _, x in writes if number == r]  #198 (line in Coconut source)
        return written[-1] if written else ref._value  #200 (line in Coconut source)


    @_coconut_tco  #202 (line in Coconut source)
    def flushed(self) -> _Context:  #202 (line in Coconut source)
        """With every write visible to all threads."""  #203 (line in Coconut source)
        if not self.buffers:  #204 (line in Coconut source)
            return self  #205 (line in Coconut source)
        consume(  #206 (line in Coconut source)
            (_iorefs._set(ref, x)  #207 (line in Coconut source)
            for writes in self.buffers.values()  #208 (line in Coconut source)
            for _, ref, x in writes))  #209 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(buffers={})  #211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('names', 'memtype', 'threads', 'forked', 'result', 'buffers', 'invariants', 'cstate'))  #211 (line in Coconut source)

if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _ends_wait(happened: _Blocked, waiting: _Blocked) -> bool:  #214 (line in Coconut source)
        """Whether something that happened is what a thread is waiting for."""  #214 (line in Coconut source)

        if _coconut.isinstance(happened, _OnTVars) and _coconut.isinstance(waiting, _OnTVars):  #217 (line in Coconut source)
            written = happened.tvars  #217 (line in Coconut source)
            read = waiting.tvars  #217 (line in Coconut source)
            return bool(written & read)  #217 (line in Coconut source)
        return happened == waiting  #218 (line in Coconut source)


else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 happened, waiting', {"happened": '_Blocked', "waiting": '_Blocked', "return": 'bool'})  #214 (line in Coconut source)
    def _ends_wait(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """Whether something that happened is what a thread is waiting for."""  #214 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            if _coconut_match_args_len == 2:  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #217 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #217 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_0, _OnTVars if TYPE_CHECKING or _coconut_type(_OnTVars) is _coconut_type else _coconut_checkable(_OnTVars))) and (_coconut.isinstance(_coconut_match_temp_1, _OnTVars if TYPE_CHECKING or _coconut_type(_OnTVars) is _coconut_type else _coconut_checkable(_OnTVars))):  #217 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is _OnTVars and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, _OnTVars, '_OnTVars', 1)  #217 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _OnTVars and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _OnTVars, '_OnTVars', 1)  #217 (line in Coconut source)
                    if (_coconut_match_temp_2 is not None) and (_coconut_match_temp_3 is not None):  #217 (line in Coconut source)
                        _coconut_match_set_name_written = _coconut_match_temp_2[0]  #217 (line in Coconut source)
                        _coconut_match_set_name_read = _coconut_match_temp_3[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                written = _coconut_match_set_name_written  #217 (line in Coconut source)
                read = _coconut_match_set_name_read  #217 (line in Coconut source)

                return _coconut_tail_call_of(bool)(written & read)  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("happened" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("waiting" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("happened")  #218 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("waiting")  #218 (line in Coconut source)
                _coconut_match_set_name_happened = _coconut_match_temp_4  #218 (line in Coconut source)
                _coconut_match_set_name_waiting = _coconut_match_temp_5  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                happened = _coconut_match_set_name_happened  #218 (line in Coconut source)
                waiting = _coconut_match_set_name_waiting  #218 (line in Coconut source)

                return happened == waiting  #218 (line in Coconut source)



        if _coconut_match_check_0 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _ends_wait', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




class _Stepped(_coconut.NamedTuple("_Stepped", [("action", 'ThreadAction'), ("context", '_Context'), ("failure", '_coconut.typing.Optional[Condition]')])):  #221 (line in Coconut source)
    """What a step did, the context after it, and why it ended the program, if it did."""  #222 (line in Coconut source)


    __slots__ = ()  #221 (line in Coconut source)
    _coconut_is_data = True  #221 (line in Coconut source)
    __match_args__ = ('action', 'context', 'failure')  #221 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #221 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #221 (line in Coconut source)
    def __eq__(self, other):  #221 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #221 (line in Coconut source)
    def __hash__(self):  #221 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        action: ThreadAction  #221 (line in Coconut source)
        context: _Context  #221 (line in Coconut source)
        failure: _coconut.typing.Optional[Condition]  #221 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #221 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #221 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #221 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #221 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #221 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action, context, failure,) = _coconut.data_field_getters(3)  #221 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #221 (line in Coconut source)
    def __new__(cls, action: ThreadAction, context: _Context, failure: _coconut.typing.Optional[Condition]=None):  #221 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (action, context, failure))  #221 (line in Coconut source)
    if not TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #221 (line in Coconut source)
        _field_defaults = {"failure": __new__.__defaults__[0]}  #221 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action', 'context', 'failure'))  #221 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def _calling(func: _coconut.typing.Callable[..., T.Any], *args: T.Any) -> Expected:  #225 (line in Coconut source)
    """
    safe_call(func, *args) for any exception, except that the user can still
    interrupt it.
    """  #229 (line in Coconut source)
    try:  #230 (line in Coconut source)
        return Expected(func(*args))  #231 (line in Coconut source)
    except KeyboardInterrupt:  #232 (line in Coconut source)
        raise  #233 (line in Coconut source)
    except BaseException as err:  #234 (line in Coconut source)
        return _coconut_tail_call_of(Expected)(error=err)  # type: ignore  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calling)  #225 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def _settle(names: _Names, io: T.Any, frames: _Frames) -> (_coconut.typing.Tuple[_Op, _Frames]):  #238 (line in Coconut source)
    """
    The next step of io and then frames. Binds and pure results aren't steps,
    since no other thread could tell.
    """  #242 (line in Coconut source)
    while True:  #238 (line in Coconut source)
        action = _calling(asIO, io)  #243 (line in Coconut source)
        if not action:  #244 (line in Coconut source)
            return (_throwing(action.error), frames)  #245 (line in Coconut source)
        func = T.cast(T.Any, action.result)[0]  #246 (line in Coconut source)
        _coconut_case_match_to_0 = func  #247 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #248 (line in Coconut source)
            _coconut_match_set_name_inner = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_cont = _coconut_sentinel  #248 (line in Coconut source)
            inner = _coconut_sentinel  #248 (line in Coconut source)
            cont = _coconut_sentinel  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Bind if TYPE_CHECKING or _coconut_type(Bind) is _coconut_type else _coconut_checkable(Bind)):  #248 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Bind, 'Bind', 2)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #248 (line in Coconut source)
                _coconut_match_set_name_inner = _coconut_match_temp_6[0]  #248 (line in Coconut source)
                _coconut_match_set_name_cont = _coconut_match_temp_6[1]  #248 (line in Coconut source)
                _coconut_case_match_check_0 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_0:  #248 (line in Coconut source)
            inner = _coconut_match_set_name_inner  #248 (line in Coconut source)
            cont = _coconut_match_set_name_cont  #248 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #248 (line in Coconut source)
            try:  #249 (line in Coconut source)
                _coconut_tre_check_0 = _settle is _coconut_recursive_func_0  #249 (line in Coconut source)
            except _coconut.NameError:  #249 (line in Coconut source)
                _coconut_tre_check_0 = False  #249 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #249 (line in Coconut source)
                (names, io, frames,) = (names, inner, (cont, frames),)  #249 (line in Coconut source)
                continue  #249 (line in Coconut source)
            else:  #249 (line in Coconut source)
                return _coconut_tail_call_of(_settle)(names, inner, (cont, frames))  #249 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #247 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Bind, 2)[0] or Bind):  #247 (line in Coconut source)
                    _coconut.match_already_handled()  #247 (line in Coconut source)
                else:  #247 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #247 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #247 (line in Coconut source)
                assert not _coconut.isinstance(func, _coconut.unhandled_data_type(Bind, 2)[0] or Bind)  #247 (line in Coconut source)

        if (isinstance)(func, const):  #250 (line in Coconut source)
            return _coconut_tail_call_of(_give)(names, func.value, frames)  #251 (line in Coconut source)
        return _coconut_tail_call_of(_modelled)(names, func, frames)  #252 (line in Coconut source)
        return None  #238 (line in Coconut source)


_coconut_recursive_func_0 = _settle  #238 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_settle)  #238 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _modelled(names: _Names, func: T.Any, frames: _Frames) -> (_coconut.typing.Tuple[_Op, _Frames]):  #255 (line in Coconut source)
    """The next step for a primitive, or for the action that it's made from."""  #256 (line in Coconut source)
    name, args = (  #257 (line in Coconut source)
        (func.func, func.args) if (isinstance)(func, _functools.partial) else (func, ()))  #258 (line in Coconut source)
    # (by identity, since func can be anything that's callable)
    made_from = _DERIVED.get(id(name))  #261 (line in Coconut source)
    if made_from is not None:  #262 (line in Coconut source)
        return _coconut_tail_call_of(_settle)(names, made_from(*args), frames)  #263 (line in Coconut source)
    model = _MODELS.get(id(name))  #264 (line in Coconut source)
    return (_calls(func) if model is None else model(names, *args), frames)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modelled)  #255 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def _give(names: _Names, x: T.Any, frames: _Frames) -> (_coconut.typing.Tuple[_Op, _Frames]):  #268 (line in Coconut source)
    """The next step once there's a result."""  #269 (line in Coconut source)
    if not frames:  #270 (line in Coconut source)
        return (_stopping(x), ())  #271 (line in Coconut source)
    frame, rest = frames  #272 (line in Coconut source)
    if (isinstance)(frame, (_Handler, _Restore)):  #273 (line in Coconut source)
        return (_leaving(frame, x), rest)  #274 (line in Coconut source)
    following = _calling(frame, x)  #275 (line in Coconut source)
    if not following:  #276 (line in Coconut source)
        return (_throwing(following.error), rest)  #277 (line in Coconut source)
    return _coconut_tail_call_of(_settle)(names, following.result, rest)  #278 (line in Coconut source)


# Steps:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_give)  #268 (line in Coconut source)


def _calls(func: _coconut.typing.Callable[[], T.Any]) -> _Op:  #284 (line in Coconut source)
    """A primitive that isn't modelled."""  #285 (line in Coconut source)
    return _Op(WillLiftIO(), lambda ctx, tid: _Stepped(LiftIO(), ctx.giving(tid, _calling(func))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_calls)  #284 (line in Coconut source)


def _stopping(x: T.Any) -> _Op:  #289 (line in Coconut source)
    """The end of a thread, whose result only matters if it's the main one."""  #290 (line in Coconut source)
    return _Op(WillStop(), lambda ctx, tid: _Stepped(  #291 (line in Coconut source)
        Stop(),  #292 (line in Coconut source)
        ctx.without(tid)._replace(  #293 (line in Coconut source)
            result=Just(x) if tid == initialThread else ctx.result)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stopping)  #289 (line in Coconut source)


if TYPE_CHECKING:  #299 (line in Coconut source)
    def _leaving(frame: _coconut.typing.Union[_Handler, _Restore], x: T.Any) -> _Op:  #299 (line in Coconut source)
        """Leaving a catch or a mask, with a result."""  #299 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #299 (line in Coconut source)
            if _coconut.isinstance(frame, _Handler) or _coconut.isinstance(frame, _Restore):  #299 (line in Coconut source)
                pass  #299 (line in Coconut source)
            else:  #299 (line in Coconut source)
                _coconut.match_must_be_total(frame)  #299 (line in Coconut source)
        if _coconut.isinstance(frame, _Handler):  #302 (line in Coconut source)
            done = frame.done  #302 (line in Coconut source)
            return _Op(  #302 (line in Coconut source)
                WillPopCatching(),  #303 (line in Coconut source)
                lambda ctx, tid: _Stepped(PopCatching(), ctx.returning(tid, done(x))))  #304 (line in Coconut source)
        if _coconut.isinstance(frame, _Restore):  #306 (line in Coconut source)
            restoring = frame.restoring  #306 (line in Coconut source)
            masking = frame.masking  #306 (line in Coconut source)
            return _Op(  #306 (line in Coconut source)
                WillResetMasking(restoring, masking),  #307 (line in Coconut source)
                lambda ctx, tid: _Stepped(  #308 (line in Coconut source)
                    ResetMasking(restoring, masking),  #309 (line in Coconut source)
                    ctx._replace(threads={  #310 (line in Coconut source)
                        **ctx.threads, tid: ctx.threads[tid]._replace(masking=masking)  #311 (line in Coconut source)
                    }).returning(tid, x)))  #312 (line in Coconut source)


        raise _coconut.NotImplementedError  #299 (line in Coconut source)
else:  #299 (line in Coconut source)
    @_coconut_match_params('1 frame, x', {"frame": '_coconut.typing.Union[_Handler, _Restore]', "x": 'T.Any', "return": '_Op'})  #299 (line in Coconut source)
    def _leaving(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)
        """Leaving a catch or a mask, with a result."""  #299 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #299 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #299 (line in Coconut source)
        if not _coconut_match_check_1:  #302 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #302 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #302 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, _Handler if TYPE_CHECKING or _coconut_type(_Handler) is _coconut_type else _coconut_checkable(_Handler)):  #302 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is _Handler and _coconut.len(_coconut_match_temp_7) == 3 else _coconut_match_data_fields(_coconut_match_temp_7, _Handler, '_Handler', 3)  #302 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_8  #302 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_done = _coconut_match_temp_9[1]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                done = _coconut_match_set_name_done  #302 (line in Coconut source)
                x = _coconut_match_set_name_x  #302 (line in Coconut source)

                return _Op(  #302 (line in Coconut source)
                    WillPopCatching(),  #303 (line in Coconut source)
                    lambda ctx, tid: _Stepped(PopCatching(), ctx.returning(tid, done(x))))  #304 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #306 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #306 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #306 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, _Restore if TYPE_CHECKING or _coconut_type(_Restore) is _coconut_type else _coconut_checkable(_Restore)):  #306 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is _Restore and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, _Restore, '_Restore', 2)  #306 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #306 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_restoring = _coconut_match_temp_12[0]  #306 (line in Coconut source)
                        _coconut_match_set_name_masking = _coconut_match_temp_12[1]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                restoring = _coconut_match_set_name_restoring  #306 (line in Coconut source)
                masking = _coconut_match_set_name_masking  #306 (line in Coconut source)
                x = _coconut_match_set_name_x  #306 (line in Coconut source)

                return _Op(  #306 (line in Coconut source)
                    WillResetMasking(restoring, masking),  #307 (line in Coconut source)
                    lambda ctx, tid: _Stepped(  #308 (line in Coconut source)
                        ResetMasking(restoring, masking),  #309 (line in Coconut source)
                        ctx._replace(threads={  #310 (line in Coconut source)
                            **ctx.threads, tid: ctx.threads[tid]._replace(masking=masking)  #311 (line in Coconut source)
                        }).returning(tid, x)))  #312 (line in Coconut source)



        if _coconut_match_check_1 is False:  #299 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _leaving', _coconut_match_args, _coconut_match_kwargs)  #299 (line in Coconut source)




def _throwing(exc: BaseException) -> _Op:  #317 (line in Coconut source)
    return _Op(WillThrow(), lambda ctx, tid: _arriving(Throw, ctx, tid, exc))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_throwing)  #317 (line in Coconut source)


def _arriving(  #321 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut.typing.Optional[MaskingState]], ThreadAction],  #322 (line in Coconut source)
    ctx: _Context,  #323 (line in Coconut source)
    tid: int,  #324 (line in Coconut source)
    exc: BaseException  #325 (line in Coconut source)
    ) -> _Stepped:  #326 (line in Coconut source)
    """Raises an exception in a thread, which goes to its handler, or else ends it."""  #327 (line in Coconut source)
    caught = _caught(exc, ctx.threads[tid].frames)  #328 (line in Coconut source)
    if caught is not None:  #329 (line in Coconut source)
        io, frames, masking = caught  #330 (line in Coconut source)
        return _Stepped(action(masking), ctx.running(tid, io, frames, masking))  #331 (line in Coconut source)
    if tid == initialThread:  #332 (line in Coconut source)
        return _Stepped(action(None), ctx, UncaughtException(exc))  #333 (line in Coconut source)
    return _Stepped(action(None), ctx.without(tid))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_arriving)  #321 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _caught(exc: BaseException, frames: _Frames) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Frames, MaskingState])]:  #337 (line in Coconut source)
    """How an exception is handled: the action, what's after it, and the masking state that it's in."""  #338 (line in Coconut source)
    while True:  #337 (line in Coconut source)
        if not frames:  #339 (line in Coconut source)
            return None  #340 (line in Coconut source)
        frame, rest = frames  #341 (line in Coconut source)
        _coconut_case_match_to_1 = frame  #342 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #343 (line in Coconut source)
        if TYPE_CHECKING:  #343 (line in Coconut source)
            _coconut_match_set_name_recover = _coconut_sentinel  #343 (line in Coconut source)
            _coconut_match_set_name_masking = _coconut_sentinel  #343 (line in Coconut source)
            recover = _coconut_sentinel  #343 (line in Coconut source)
            masking = _coconut_sentinel  #343 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, _Handler if TYPE_CHECKING or _coconut_type(_Handler) is _coconut_type else _coconut_checkable(_Handler)):  #343 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_case_match_to_1 if _coconut_type(_coconut_case_match_to_1) is _Handler and _coconut.len(_coconut_case_match_to_1) == 3 else _coconut_match_data_fields(_coconut_case_match_to_1, _Handler, '_Handler', 3)  #343 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #343 (line in Coconut source)
                _coconut_match_set_name_recover = _coconut_match_temp_13[0]  #343 (line in Coconut source)
                _coconut_match_set_name_masking = _coconut_match_temp_13[2]  #343 (line in Coconut source)
                _coconut_case_match_check_1 = True  #343 (line in Coconut source)
        if _coconut_case_match_check_1:  #343 (line in Coconut source)
            recover = _coconut_match_set_name_recover  #343 (line in Coconut source)
            masking = _coconut_match_set_name_masking  #343 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #343 (line in Coconut source)
            handled = _calling(recover, exc)  #344 (line in Coconut source)
            if not handled:  #345 (line in Coconut source)
                try:  #346 (line in Coconut source)
                    _coconut_tre_check_0 = _caught is _coconut_recursive_func_1  #346 (line in Coconut source)
                except _coconut.NameError:  #346 (line in Coconut source)
                    _coconut_tre_check_0 = False  #346 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #346 (line in Coconut source)
                    (exc, frames,) = (handled.error, rest,)  #346 (line in Coconut source)
                    continue  #346 (line in Coconut source)
                else:  #346 (line in Coconut source)
                    return _coconut_tail_call_of(_caught)(handled.error, rest)  #346 (line in Coconut source)

            if (isinstance)(handled.result, Just):  #347 (line in Coconut source)
                return (handled.result.x, rest, masking)  #348 (line in Coconut source)
        else:  #349 (line in Coconut source)
            pass  #350 (line in Coconut source)
        try:  #351 (line in Coconut source)
            _coconut_tre_check_0 = _caught is _coconut_recursive_func_1  #351 (line in Coconut source)
        except _coconut.NameError:  #351 (line in Coconut source)
            _coconut_tre_check_0 = False  #351 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #351 (line in Coconut source)
            (exc, frames,) = (exc, rest,)  #351 (line in Coconut source)
            continue  #351 (line in Coconut source)
        else:  #351 (line in Coconut source)
            return _coconut_tail_call_of(_caught)(exc, rest)  #351 (line in Coconut source)
        return None  #337 (line in Coconut source)


_coconut_recursive_func_1 = _caught  #337 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_caught)  #337 (line in Coconut source)


def _synchronised(lookahead: Lookahead, step: _coconut.typing.Callable[[_Context, int], _Stepped]) -> _Op:  #354 (line in Coconut source)
    """A step that makes every write to an IORef visible first."""  #355 (line in Coconut source)
    return _Op(lookahead, lambda ctx, tid: step(ctx.flushed(), tid))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_synchronised)  #354 (line in Coconut source)


def _done(  #359 (line in Coconut source)
    ctx: _Context,  #360 (line in Coconut source)
    tid: int,  #361 (line in Coconut source)
    x: T.Any,  #362 (line in Coconut source)
    action: _coconut.typing.Callable[[T.Tuple[int, ...]], ThreadAction],  #363 (line in Coconut source)
    happened: _Blocked  #364 (line in Coconut source)
    ) -> _Stepped:  #365 (line in Coconut source)
    """A step with the result x, that wakes the threads that were waiting for what happened."""  #366 (line in Coconut source)
    new_ctx, woken = ctx.woken(happened)  #367 (line in Coconut source)
    return _Stepped(action(woken), new_ctx.returning(tid, x))  #368 (line in Coconut source)


# MVars, which are the real ones, but which this never lets a thread wait on:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #359 (line in Coconut source)


def _makes_mvar(_: _Names, *xs: T.Any) -> _Op:  #374 (line in Coconut source)
    return _Op(WillNewMVar(), lambda ctx, tid:  #375 (line in Coconut source)
        ((lambda mvar: _Stepped(  #376 (line in Coconut source)
            NewMVar(ctx.names.of("MVar", mvar), bool(xs)), ctx.returning(tid, mvar))))(  #377 (line in Coconut source)
        (_new_full(*xs) if xs else MVar())))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_makes_mvar)  #374 (line in Coconut source)


@_coconut_tco  #382 (line in Coconut source)
def _puts(names: _Names, mvar: T.Any, x: T.Any) -> _Op:  #382 (line in Coconut source)
    m = names.of("MVar", mvar)  #383 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillPutMVar(m), lambda ctx, tid: (  #384 (line in Coconut source)
        _done(ctx, tid, (), _coconut_partial(PutMVar, m), _OnFull(m))  #385 (line in Coconut source)
        if mvar._put(x, block=False)  #386 (line in Coconut source)
        else _Stepped(BlockedPutMVar(m), ctx.blocking(tid, _OnEmpty(m)))))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_puts)  #382 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _tries_put(names: _Names, mvar: T.Any, x: T.Any) -> _Op:  #391 (line in Coconut source)
    m = names.of("MVar", mvar)  #392 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillTryPutMVar(m), lambda ctx, tid: (  #393 (line in Coconut source)
        _done(ctx, tid, True, _coconut_partial(TryPutMVar, m, True), _OnFull(m))  #394 (line in Coconut source)
        if mvar._put(x, block=False)  #395 (line in Coconut source)
        else _Stepped(TryPutMVar(m, False, ()), ctx.returning(tid, False))))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tries_put)  #391 (line in Coconut source)


if TYPE_CHECKING:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    def _took(taken: Maybe[T.Any], m: int, ctx: _Context, tid: int) -> _Stepped:  #400 (line in Coconut source)
        """What a thread that tried to take from an MVar did, if it can wait."""  #400 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #400 (line in Coconut source)
            if _coconut.isinstance(taken, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(taken, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #400 (line in Coconut source)
                pass  #400 (line in Coconut source)
            else:  #400 (line in Coconut source)
                _coconut.match_must_be_total(taken)  #400 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #403 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(taken))[0]  #403 (line in Coconut source)
            return _done(ctx, tid, x, _coconut_partial(TakeMVar, m), _OnEmpty(m))  #403 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #404 (line in Coconut source)
        if _coconut.is_instance(taken, _coconut_case_instance_0):  #404 (line in Coconut source)
            return _Stepped(  #404 (line in Coconut source)
                BlockedTakeMVar(m), ctx.blocking(tid, _OnFull(m)))  #405 (line in Coconut source)


        raise _coconut.NotImplementedError  #400 (line in Coconut source)
else:  #400 (line in Coconut source)
    @_coconut_tco  #400 (line in Coconut source)
    @_coconut_match_params('1 taken, m, ctx, tid', {"taken": 'Maybe[T.Any]', "m": 'int', "ctx": '_Context', "tid": 'int', "return": '_Stepped'})  #400 (line in Coconut source)
    def _took(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #400 (line in Coconut source)
        """What a thread that tried to take from an MVar did, if it can wait."""  #400 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #400 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #400 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #400 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #400 (line in Coconut source)
        if not _coconut_match_check_2:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #403 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #403 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #403 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #403 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #403 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #403 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_15  #403 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_16  #403 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_17  #403 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #403 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_18[0]  #403 (line in Coconut source)
                        if not _coconut_match_kwargs:  #403 (line in Coconut source)
                            _coconut_match_check_2 = True  #403 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #403 (line in Coconut source)
                        _coconut_match_check_2 = None  #403 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_14, Just, 'Just', 1, ())  #403 (line in Coconut source)
            if _coconut_match_check_2:  #403 (line in Coconut source)
                x = _coconut_match_set_name_x  #403 (line in Coconut source)
                m = _coconut_match_set_name_m  #403 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #403 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #403 (line in Coconut source)

                return _coconut_tail_call_of(_done)(ctx, tid, x, _coconut_partial(TakeMVar, m), _OnEmpty(m))  #403 (line in Coconut source)

        if not _coconut_match_check_2:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #404 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #404 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #404 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #404 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_20  #404 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_21  #404 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_22  #404 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_2 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #404 (line in Coconut source)
                        _coconut_match_check_2 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_19, Nothing, 'Nothing', 0, ())  #404 (line in Coconut source)
            if _coconut_match_check_2:  #404 (line in Coconut source)
                m = _coconut_match_set_name_m  #404 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #404 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #404 (line in Coconut source)

                return _Stepped(  #404 (line in Coconut source)
                    BlockedTakeMVar(m), ctx.blocking(tid, _OnFull(m)))  #405 (line in Coconut source)



        if not _coconut_match_check_2:  #400 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _took', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #400 (line in Coconut source)




@_coconut_tco  #409 (line in Coconut source)
def _takes(names: _Names, mvar: T.Any) -> _Op:  #409 (line in Coconut source)
    m = names.of("MVar", mvar)  #410 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(  #411 (line in Coconut source)
        WillTakeMVar(m), lambda ctx, tid: _took(mvar._take(block=False), m, ctx, tid))  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_takes)  #409 (line in Coconut source)


if TYPE_CHECKING:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    def _tried_to_take(taken: Maybe[T.Any], m: int, ctx: _Context, tid: int) -> _Stepped:  #416 (line in Coconut source)
        """What a thread that tried to take from an MVar did, if it doesn't wait."""  #416 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        if _coconut.isinstance(taken, Just):  #419 (line in Coconut source)
            _coconut_case_taken_0 = taken  #419 (line in Coconut source)
            return _done(ctx, tid, _coconut_case_taken_0, _coconut_partial(TryTakeMVar, m, True), _OnEmpty(m))  #420 (line in Coconut source)
        return _Stepped(  #421 (line in Coconut source)
            TryTakeMVar(m, False, ()), ctx.returning(tid, taken))  #422 (line in Coconut source)


else:  #416 (line in Coconut source)
    @_coconut_tco  #416 (line in Coconut source)
    @_coconut_match_params('0 taken, m, ctx, tid', {"taken": 'Maybe[T.Any]', "m": 'int', "ctx": '_Context', "tid": 'int', "return": '_Stepped'})  #416 (line in Coconut source)
    def _tried_to_take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #416 (line in Coconut source)
        """What a thread that tried to take from an MVar did, if it doesn't wait."""  #416 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #416 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #416 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #416 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #416 (line in Coconut source)
        if not _coconut_match_check_3:  #419 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #419 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("taken" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #419 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("taken")  #419 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #419 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #419 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #419 (line in Coconut source)
                    _coconut_match_set_name_taken = _coconut_match_temp_24  #419 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_24, Just, 'Just', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_25  #419 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_26  #419 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_27  #419 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_3 = True  #419 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #419 (line in Coconut source)
                        _coconut_match_check_3 = None  #419 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_24, Just, 'Just', 1, ())  #419 (line in Coconut source)
            if _coconut_match_check_3:  #419 (line in Coconut source)
                taken = _coconut_match_set_name_taken  #419 (line in Coconut source)
                m = _coconut_match_set_name_m  #419 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #419 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #419 (line in Coconut source)

                return _coconut_tail_call_of(_done)(ctx, tid, taken, _coconut_partial(TryTakeMVar, m, True), _OnEmpty(m))  #420 (line in Coconut source)

        if not _coconut_match_check_3:  #421 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #421 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("taken" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #421 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("taken")  #421 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #421 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #421 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #421 (line in Coconut source)
                _coconut_match_set_name_taken = _coconut_match_temp_29  #421 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_30  #421 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_temp_31  #421 (line in Coconut source)
                _coconut_match_set_name_tid = _coconut_match_temp_32  #421 (line in Coconut source)
                if not _coconut_match_kwargs:  #421 (line in Coconut source)
                    _coconut_match_check_3 = True  #421 (line in Coconut source)
            if _coconut_match_check_3:  #421 (line in Coconut source)
                taken = _coconut_match_set_name_taken  #421 (line in Coconut source)
                m = _coconut_match_set_name_m  #421 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #421 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #421 (line in Coconut source)

                return _Stepped(  #421 (line in Coconut source)
                    TryTakeMVar(m, False, ()), ctx.returning(tid, taken))  #422 (line in Coconut source)



        if not _coconut_match_check_3:  #416 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _tried_to_take', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #416 (line in Coconut source)




@_coconut_tco  #426 (line in Coconut source)
def _tries_take(names: _Names, mvar: T.Any) -> _Op:  #426 (line in Coconut source)
    m = names.of("MVar", mvar)  #427 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(  #428 (line in Coconut source)
        WillTryTakeMVar(m),  #429 (line in Coconut source)
        lambda ctx, tid: _tried_to_take(mvar._take(block=False), m, ctx, tid))  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tries_take)  #426 (line in Coconut source)


if TYPE_CHECKING:  #434 (line in Coconut source)
    def _saw(found: Maybe[T.Any], m: int, ctx: _Context, tid: int) -> _Stepped:  #434 (line in Coconut source)
        """What a thread that tried to read an MVar did, if it can wait."""  #434 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #434 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #434 (line in Coconut source)
                pass  #434 (line in Coconut source)
            else:  #434 (line in Coconut source)
                _coconut.match_must_be_total(found)  #434 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #438 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #437 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #437 (line in Coconut source)
            return _Stepped(ReadMVar(m), ctx.returning(tid, x))  #437 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #438 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #438 (line in Coconut source)
            return _Stepped(  #438 (line in Coconut source)
                BlockedReadMVar(m), ctx.blocking(tid, _OnFull(m)))  #439 (line in Coconut source)


        raise _coconut.NotImplementedError  #434 (line in Coconut source)
else:  #434 (line in Coconut source)
    @_coconut_match_params('1 found, m, ctx, tid', {"found": 'Maybe[T.Any]', "m": 'int', "ctx": '_Context', "tid": 'int', "return": '_Stepped'})  #434 (line in Coconut source)
    def _saw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #434 (line in Coconut source)
        """What a thread that tried to read an MVar did, if it can wait."""  #434 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #434 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #434 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #434 (line in Coconut source)
        if not _coconut_match_check_4:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #437 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #437 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #437 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #437 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #437 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #437 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #437 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_34  #437 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_35  #437 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_36  #437 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #437 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_37[0]  #437 (line in Coconut source)
                        if not _coconut_match_kwargs:  #437 (line in Coconut source)
                            _coconut_match_check_4 = True  #437 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #437 (line in Coconut source)
                        _coconut_match_check_4 = None  #437 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_33, Just, 'Just', 1, ())  #437 (line in Coconut source)
            if _coconut_match_check_4:  #437 (line in Coconut source)
                x = _coconut_match_set_name_x  #437 (line in Coconut source)
                m = _coconut_match_set_name_m  #437 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #437 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #437 (line in Coconut source)

                return _Stepped(ReadMVar(m), ctx.returning(tid, x))  #437 (line in Coconut source)

        if not _coconut_match_check_4:  #438 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #438 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("tid" in _coconut_match_kwargs)):  #438 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #438 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #438 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("ctx")  #438 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("tid")  #438 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #438 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_38, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #438 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_39  #438 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_40  #438 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_41  #438 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #438 (line in Coconut source)
                        if not _coconut_match_kwargs:  #438 (line in Coconut source)
                            _coconut_match_check_4 = True  #438 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #438 (line in Coconut source)
                        _coconut_match_check_4 = None  #438 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_38, Nothing, 'Nothing', 0, ())  #438 (line in Coconut source)
            if _coconut_match_check_4:  #438 (line in Coconut source)
                m = _coconut_match_set_name_m  #438 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #438 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #438 (line in Coconut source)

                return _Stepped(  #438 (line in Coconut source)
                    BlockedReadMVar(m), ctx.blocking(tid, _OnFull(m)))  #439 (line in Coconut source)



        if not _coconut_match_check_4:  #434 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _saw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_2)  #434 (line in Coconut source)




@_coconut_tco  #443 (line in Coconut source)
def _reads(names: _Names, mvar: T.Any) -> _Op:  #443 (line in Coconut source)
    m = names.of("MVar", mvar)  #444 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(  #445 (line in Coconut source)
        WillReadMVar(m), lambda ctx, tid: _saw(mvar._read(block=False), m, ctx, tid))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def _tries_read(names: _Names, mvar: T.Any, func: _coconut.typing.Callable[[Maybe[T.Any]], T.Any]=ident) -> _Op:  #450 (line in Coconut source)
    m = names.of("MVar", mvar)  #451 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillTryReadMVar(m), lambda ctx, tid: _Stepped(  #452 (line in Coconut source)
        TryReadMVar(m, mvar._full), ctx.returning(tid, func(mvar._read(block=False)))))  #453 (line in Coconut source)


# IORefs, which are also the real ones:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tries_read)  #450 (line in Coconut source)


def _makes_ioref(_: _Names, x: T.Any) -> _Op:  #460 (line in Coconut source)
    return _Op(WillNewIORef(), lambda ctx, tid:  #461 (line in Coconut source)
        ((lambda ref: _Stepped(NewIORef(ctx.names.of("IORef", ref)), ctx.returning(tid, ref))))(  #462 (line in Coconut source)
        _iorefs.IORef(x)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_makes_ioref)  #460 (line in Coconut source)


def _gets(names: _Names, ref: T.Any) -> _Op:  #466 (line in Coconut source)
    r = names.of("IORef", ref)  #467 (line in Coconut source)
    return _Op(WillReadIORef(r), lambda ctx, tid: _Stepped(  #468 (line in Coconut source)
        ReadIORef(r), ctx.returning(tid, ctx.seen(tid, r, ref))))  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gets)  #466 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _modifies(names: _Names, ref: T.Any, func: _coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.Any])]) -> _Op:  #473 (line in Coconut source)
    r = names.of("IORef", ref)  #474 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillModIORef(r), lambda ctx, tid: _Stepped(  #475 (line in Coconut source)
        ModIORef(r), ctx.giving(tid, _calling(_iorefs._atomic_modify, ref, func))))  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modifies)  #473 (line in Coconut source)


def _sets(names: _Names, ref: T.Any, x: T.Any) -> _Op:  #480 (line in Coconut source)
    r = names.of("IORef", ref)  #481 (line in Coconut source)
    return _Op(WillWriteIORef(r), lambda ctx, tid: _Stepped(  #482 (line in Coconut source)
        WriteIORef(r), _written(ctx.memtype, ctx, tid, (r, ref, x)).returning(tid, ())))  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sets)  #480 (line in Coconut source)


if TYPE_CHECKING:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    def _written(memtype: MemType, ctx: _Context, tid: int, write: (_coconut.typing.Tuple[int, T.Any, T.Any])) -> _Context:  #487 (line in Coconut source)
        """The context after a thread's write to an IORef, which others can see at once or later."""  #487 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #487 (line in Coconut source)
            if _coconut.isinstance(memtype, _coconut.unhandled_data_type(TotalStoreOrder, 0)[0] or TotalStoreOrder) or _coconut.isinstance(memtype, _coconut.unhandled_data_type(PartialStoreOrder, 0)[0] or PartialStoreOrder):  #487 (line in Coconut source)
                pass  #487 (line in Coconut source)
            elif _coconut.isinstance(memtype, _coconut.unhandled_data_type(SequentialConsistency, 0)[0] or SequentialConsistency):  #487 (line in Coconut source)
                _coconut.match_unhandled(memtype)  #487 (line in Coconut source)
                if _coconut.isinstance(write, _coconut.tuple) and _coconut.len(write) == 3:  #487 (line in Coconut source)
                    pass  #487 (line in Coconut source)
                else:  #487 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(write, write if not _coconut.isinstance(write, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #487 (line in Coconut source)
            else:  #487 (line in Coconut source)
                _coconut.match_must_be_total(memtype)  #487 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, SequentialConsistency, 'SequentialConsistency', 0)  # type: _coconut_matched_fields  #495 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, TotalStoreOrder, 'TotalStoreOrder', 0)  # type: _coconut_matched_fields  #498 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, PartialStoreOrder, 'PartialStoreOrder', 0)  # type: _coconut_matched_fields  #499 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(SequentialConsistency, _coconut.typing.cast(SequentialConsistency, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #495 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((write,)))  #495 (line in Coconut source)
        _coconut_case_item_0 = write  #495 (line in Coconut source)
        if _coconut.is_instance(memtype, _coconut_case_instance_2) and _coconut.bool():  #495 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #495 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 3  #495 (line in Coconut source)
            ref = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #495 (line in Coconut source)
            x = _coconut_case_item_0[2]  # pyright: ignore[reportGeneralTypeIssues]  #495 (line in Coconut source)
            _iorefs._set(ref, x)  #496 (line in Coconut source)
            return ctx  #497 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(TotalStoreOrder, _coconut.typing.cast(TotalStoreOrder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #498 (line in Coconut source)
        if _coconut.is_instance(memtype, _coconut_case_instance_3):  #498 (line in Coconut source)
            _coconut_case_write_0 = _coconut_sentinel  #498 (line in Coconut source)
            return _buffered(ctx, (tid, None), _coconut_case_write_0)  #498 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(PartialStoreOrder, _coconut.typing.cast(PartialStoreOrder, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #499 (line in Coconut source)
        if _coconut.is_instance(memtype, _coconut_case_instance_4):  #499 (line in Coconut source)
            _coconut_case_write_1 = _coconut_sentinel  #499 (line in Coconut source)
            return _buffered(ctx, (tid, _coconut_case_write_1[0]), _coconut_case_write_1)  #499 (line in Coconut source)


        raise _coconut.NotImplementedError  #487 (line in Coconut source)
else:  #487 (line in Coconut source)
    @_coconut_tco  #487 (line in Coconut source)
    @_coconut_match_params('1 memtype, ctx, tid, write', {"memtype": 'MemType', "ctx": '_Context', "tid": 'int', "write": '(_coconut.typing.Tuple[int, T.Any, T.Any])', "return": '_Context'})  #487 (line in Coconut source)
    def _written(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #487 (line in Coconut source)
        """The context after a thread's write to an IORef, which others can see at once or later."""  #487 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #487 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #487 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #487 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #487 (line in Coconut source)
        if not _coconut_match_check_5:  #495 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("ctx" not in _coconut_match_kwargs):  #495 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #495 (line in Coconut source)
                _coconut_match_set_name_ctx = _coconut_match_args[1]  #495 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[3]  #495 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_43, SequentialConsistency if TYPE_CHECKING or _coconut_type(SequentialConsistency) is _coconut_type else _coconut_checkable(SequentialConsistency))) and ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 3):  #495 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_43, SequentialConsistency, 'SequentialConsistency', 0)  # type: _coconut_matched_fields  #495 (line in Coconut source)
                    _coconut_match_set_name_ref = _coconut_match_temp_44[1]  #495 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44[2]  #495 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #495 (line in Coconut source)
                        if not _coconut_match_kwargs:  #495 (line in Coconut source)
                            _coconut_match_check_5 = True  #495 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #495 (line in Coconut source)
                        _coconut_match_check_5 = None  #495 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_43, SequentialConsistency, 'SequentialConsistency', 0, ())  #495 (line in Coconut source)
            if _coconut_match_check_5:  #495 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #495 (line in Coconut source)
                ref = _coconut_match_set_name_ref  #495 (line in Coconut source)
                x = _coconut_match_set_name_x  #495 (line in Coconut source)
                if _coconut_match_check_5 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #495 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(SequentialConsistency(), ctx, _, (_, ref, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #495 (line in Coconut source)

                _iorefs._set(ref, x)  #496 (line in Coconut source)
                return ctx  #497 (line in Coconut source)

        if not _coconut_match_check_5:  #498 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #498 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("write" in _coconut_match_kwargs)):  #498 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0]  #498 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #498 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tid")  #498 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("write")  #498 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, TotalStoreOrder if TYPE_CHECKING or _coconut_type(TotalStoreOrder) is _coconut_type else _coconut_checkable(TotalStoreOrder)):  #498 (line in Coconut source)
                    _coconut_match_temp_50 = _coconut_match_fields(_coconut_match_temp_46, TotalStoreOrder, 'TotalStoreOrder', 0)  # type: _coconut_matched_fields  #498 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_47  #498 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_48  #498 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_49  #498 (line in Coconut source)
                    if _coconut_match_temp_50 is not None:  #498 (line in Coconut source)
                        if not _coconut_match_kwargs:  #498 (line in Coconut source)
                            _coconut_match_check_5 = True  #498 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_50 is None:  #498 (line in Coconut source)
                        _coconut_match_check_5 = None  #498 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_46, TotalStoreOrder, 'TotalStoreOrder', 0, ())  #498 (line in Coconut source)
            if _coconut_match_check_5:  #498 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #498 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #498 (line in Coconut source)
                write = _coconut_match_set_name_write  #498 (line in Coconut source)

                return _coconut_tail_call_of(_buffered)(ctx, (tid, None), write)  #498 (line in Coconut source)

        if not _coconut_match_check_5:  #499 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #499 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 1) != ("ctx" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("tid" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("write" in _coconut_match_kwargs)):  #499 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0]  #499 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctx")  #499 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("tid")  #499 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("write")  #499 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_51, PartialStoreOrder if TYPE_CHECKING or _coconut_type(PartialStoreOrder) is _coconut_type else _coconut_checkable(PartialStoreOrder)):  #499 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_51, PartialStoreOrder, 'PartialStoreOrder', 0)  # type: _coconut_matched_fields  #499 (line in Coconut source)
                    _coconut_match_set_name_ctx = _coconut_match_temp_52  #499 (line in Coconut source)
                    _coconut_match_set_name_tid = _coconut_match_temp_53  #499 (line in Coconut source)
                    _coconut_match_set_name_write = _coconut_match_temp_54  #499 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #499 (line in Coconut source)
                        if not _coconut_match_kwargs:  #499 (line in Coconut source)
                            _coconut_match_check_5 = True  #499 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #499 (line in Coconut source)
                        _coconut_match_check_5 = None  #499 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_51, PartialStoreOrder, 'PartialStoreOrder', 0, ())  #499 (line in Coconut source)
            if _coconut_match_check_5:  #499 (line in Coconut source)
                ctx = _coconut_match_set_name_ctx  #499 (line in Coconut source)
                tid = _coconut_match_set_name_tid  #499 (line in Coconut source)
                write = _coconut_match_set_name_write  #499 (line in Coconut source)

                return _coconut_tail_call_of(_buffered)(ctx, (tid, write[0]), write)  #499 (line in Coconut source)



        if not _coconut_match_check_5:  #487 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _written', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_3)  #487 (line in Coconut source)




@_coconut_tco  #502 (line in Coconut source)
def _buffered(ctx: _Context, key: (_coconut.typing.Tuple[int, _coconut.typing.Optional[int]]), write: (_coconut.typing.Tuple[int, T.Any, T.Any])) -> _Context:  #502 (line in Coconut source)
    return _coconut_tail_call_of(ctx._replace)(buffers={**ctx.buffers, key: (*ctx.buffers.get(key, ()), write)})  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_buffered)  #502 (line in Coconut source)


def _commits(key: (_coconut.typing.Tuple[int, _coconut.typing.Optional[int]]), writes: T.Tuple[(_coconut.typing.Tuple[int, T.Any, T.Any]), ...]) -> _Op:  #506 (line in Coconut source)
    """Making the first of some writes visible."""  #507 (line in Coconut source)
    r, ref, x = writes[0]  #508 (line in Coconut source)

    def commit(ctx: _Context, _tid: int) -> _Stepped:  #510 (line in Coconut source)
        _iorefs._set(ref, x)  #511 (line in Coconut source)
        rest = {k: ws for k, ws in ctx.buffers.items() if k != key}  #512 (line in Coconut source)
        return _Stepped(  #513 (line in Coconut source)
            CommitIORef(key[0], r),  #514 (line in Coconut source)
            ctx._replace(buffers={**rest, key: writes[1:]} if writes[1:] else rest))  #515 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(commit, None, lambda: {"_Context": lambda: _Context, "int": lambda: int, "_Stepped": lambda: _Stepped})  #510 (line in Coconut source)


    return _Op(WillCommitIORef(key[0], r), commit)  #518 (line in Coconut source)


# Transactions, which are run for real too:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_commits)  #506 (line in Coconut source)


def _transaction(stm: T.Any) -> (_coconut.typing.Tuple[Expected, T.Tuple[T.Any, ...]]):  #524 (line in Coconut source)
    """The result and the writes of a transaction, or what it raised, and the TVars that it read."""  #525 (line in Coconut source)
    with _stm._lock:  #526 (line in Coconut source)
        result = _calling(_stm._run_transaction, stm, Unmasked())  #527 (line in Coconut source)
        return (result, tuple(_stm._reads[0]))  #528 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transaction)  #524 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def _transacts(_: _Names, stm: T.Any) -> _Op:  #531 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillSTM(), lambda ctx, tid: _transacted(ctx, tid, *_transaction(stm)))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transacts)  #531 (line in Coconut source)


@_coconut_tco  #535 (line in Coconut source)
def _transacted(  #535 (line in Coconut source)
    ctx: _Context,  #536 (line in Coconut source)
    tid: int,  #537 (line in Coconut source)
    outcome: Expected,  #538 (line in Coconut source)
    reads: T.Tuple[T.Any, ...]  #539 (line in Coconut source)
    ) -> _Stepped:  #540 (line in Coconut source)
    read = frozenset((ctx.names.of("TVar", tvar) for tvar in reads))  #541 (line in Coconut source)
    if (isinstance)(outcome.error, _stm._Retry):  #542 (line in Coconut source)
        return _Stepped(BlockedSTM(read), ctx.blocking(tid, _OnTVars(read)))  #543 (line in Coconut source)
    elif not outcome:  #544 (line in Coconut source)
        return _Stepped(STM(read, frozenset(), ()), ctx.giving(tid, outcome))  #545 (line in Coconut source)
    x, log = T.cast(T.Any, outcome.result)  #546 (line in Coconut source)
    consume((_stm._write(tvar, value) for tvar, value in log.items()))  #547 (line in Coconut source)
    written = frozenset((ctx.names.of("TVar", tvar) for tvar in log))  #548 (line in Coconut source)
    return _coconut_tail_call_of(_done)(ctx, tid, x, _coconut_partial(STM, read, written), _OnTVars(written))  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_transacted)  #535 (line in Coconut source)


def _makes_tvar(_: _Names, x: T.Any) -> _Op:  #552 (line in Coconut source)
    return _Op(WillNewTVar(), lambda ctx, tid:  #553 (line in Coconut source)
        ((lambda tvar: _Stepped(NewTVar(ctx.names.of("TVar", tvar)), ctx.returning(tid, tvar))))(  #554 (line in Coconut source)
        _stm.TVar(x)))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_makes_tvar)  #552 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def _reads_now(names: _Names, tvar: T.Any) -> _Op:  #558 (line in Coconut source)
    read = frozenset([names.of("TVar", tvar),])  #559 (line in Coconut source)
    return _coconut_tail_call_of(_synchronised)(WillSTM(), lambda ctx, tid: _Stepped(  #560 (line in Coconut source)
        STM(read, frozenset(), ()), ctx.returning(tid, tvar._value)))  #561 (line in Coconut source)


# Threads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_now)  #558 (line in Coconut source)


@_coconut_tco  #568 (line in Coconut source)
def _thread_id(tid: int) -> T.Any:  #568 (line in Coconut source)
    return _coconut_tail_call_of(_threads.ThreadId)(T.cast(T.Any, ModelThread(tid)))  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_thread_id)  #568 (line in Coconut source)


def _forks(_: _Names, io: T.Any) -> _Op:  #571 (line in Coconut source)
    def fork(ctx: _Context, tid: int) -> _Stepped:  #572 (line in Coconut source)
        new = ctx.forked + 1  #573 (line in Coconut source)
        thread = _Thread(*_settle(ctx.names, io, ()), ctx.threads[tid].masking)  #574 (line in Coconut source)
        return _Stepped(  #575 (line in Coconut source)
            Fork(new),  #576 (line in Coconut source)
            ctx._replace(forked=new).with_thread(new, thread).returning(  #577 (line in Coconut source)
                tid, _thread_id(new)))  #578 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fork, None, lambda: {"_Context": lambda: _Context, "int": lambda: int, "_Stepped": lambda: _Stepped})  #572 (line in Coconut source)


    return _Op(WillFork(), fork)  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forks)  #571 (line in Coconut source)


def _knows_itself(_: _Names) -> _Op:  #585 (line in Coconut source)
    return _Op(WillMyThreadId(), lambda ctx, tid: _Stepped(  #586 (line in Coconut source)
        MyThreadId(), ctx.returning(tid, _thread_id(tid))))  #587 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_knows_itself)  #585 (line in Coconut source)


def _yields(_: _Names) -> _Op:  #591 (line in Coconut source)
    return _Op(WillYield(), lambda ctx, tid: _Stepped(Yield(), ctx.returning(tid, ())))  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_yields)  #591 (line in Coconut source)


def _delays(_: _Names, n: int) -> _Op:  #595 (line in Coconut source)
    return _Op(  #596 (line in Coconut source)
        WillThreadDelay(n),  #597 (line in Coconut source)
        lambda ctx, tid: _Stepped(ThreadDelay(n), ctx.returning(tid, ())))  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delays)  #595 (line in Coconut source)


if TYPE_CHECKING:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    def _waits(names: _Names, waited: T.Any) -> _Op:  #602 (line in Coconut source)
        """Waiting for a thread to end."""  #602 (line in Coconut source)

        _coconut_case_waited_0 = waited  #605 (line in Coconut source)
        if (isinstance)(_coconut_case_waited_0.thread, ModelThread):  #605 (line in Coconut source)
            t = _coconut_case_waited_0.thread.ident  #606 (line in Coconut source)
            return _synchronised(WillWaitThread(t), lambda ctx, tid: (  #607 (line in Coconut source)
                _Stepped(BlockedWaitThread(t), ctx.blocking(tid, _OnEnd(t)))  #608 (line in Coconut source)
                if t in ctx.threads  #609 (line in Coconut source)
                else _Stepped(WaitThread(t), ctx.returning(tid, ()))))  #610 (line in Coconut source)
        return _calls(_coconut_partial(_threads._wait_for_thread, waited))  #612 (line in Coconut source)


else:  #602 (line in Coconut source)
    @_coconut_tco  #602 (line in Coconut source)
    @_coconut_match_params('1 names, waited', {"names": '_Names', "waited": 'T.Any', "return": '_Op'})  #602 (line in Coconut source)
    def _waits(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #602 (line in Coconut source)
        """Waiting for a thread to end."""  #602 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #602 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #602 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #602 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #602 (line in Coconut source)
        if not _coconut_match_check_6:  #605 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #605 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("waited" in _coconut_match_kwargs)):  #605 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("waited")  #605 (line in Coconut source)
                _coconut_match_set_name_waited = _coconut_match_temp_56  #605 (line in Coconut source)
                if not _coconut_match_kwargs:  #605 (line in Coconut source)
                    _coconut_match_check_6 = True  #605 (line in Coconut source)
            if _coconut_match_check_6:  #605 (line in Coconut source)
                waited = _coconut_match_set_name_waited  #605 (line in Coconut source)
                if (isinstance)(waited.thread, ModelThread):  #605 (line in Coconut source)

                    t = waited.thread.ident  #606 (line in Coconut source)
                    return _coconut_tail_call_of(_synchronised)(WillWaitThread(t), lambda ctx, tid: (  #607 (line in Coconut source)
                        _Stepped(BlockedWaitThread(t), ctx.blocking(tid, _OnEnd(t)))  #608 (line in Coconut source)
                        if t in ctx.threads  #609 (line in Coconut source)
                        else _Stepped(WaitThread(t), ctx.returning(tid, ()))))  #610 (line in Coconut source)
                else:  #605 (line in Coconut source)
                    _coconut_match_check_6 = False  #605 (line in Coconut source)

        if not _coconut_match_check_6:  #612 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #612 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("waited" in _coconut_match_kwargs)):  #612 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("waited")  #612 (line in Coconut source)
                _coconut_match_set_name_waited = _coconut_match_temp_57  #612 (line in Coconut source)
                if not _coconut_match_kwargs:  #612 (line in Coconut source)
                    _coconut_match_check_6 = True  #612 (line in Coconut source)
            if _coconut_match_check_6:  #612 (line in Coconut source)
                waited = _coconut_match_set_name_waited  #612 (line in Coconut source)

                return _coconut_tail_call_of(_calls)(_coconut_partial(_threads._wait_for_thread, waited))  #612 (line in Coconut source)



        if _coconut_match_check_6 is False:  #602 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _waits', _coconut_match_args, _coconut_match_kwargs)  #602 (line in Coconut source)




if TYPE_CHECKING:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def _throws_to(names: _Names, target: T.Any, exc: BaseException) -> _Op:  #615 (line in Coconut source)
        """Throwing an exception to a thread, which has to wait while that masks it."""  #615 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, ModelThread, 'ModelThread', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
        _coconut_case_target_0 = target  #618 (line in Coconut source)
        if (isinstance)(_coconut_case_target_0, _threads.ThreadId):  #618 (line in Coconut source)
            return _throws_to(names, _coconut_case_target_0.thread, exc)  #619 (line in Coconut source)
        if _coconut.isinstance(target, ModelThread):  #620 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(ModelThread)(target))[0]  #620 (line in Coconut source)
            return _synchronised(  #620 (line in Coconut source)
                WillThrowTo(t), lambda ctx, tid: _thrown_to(ctx, tid, t, exc))  #621 (line in Coconut source)
        return _calls(_coconut_partial(_exceptions._throw_to_thread, target, exc))  #623 (line in Coconut source)


else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('0 names, target, exc', {"names": '_Names', "target": 'T.Any', "exc": 'BaseException', "return": '_Op'})  #615 (line in Coconut source)
    def _throws_to(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)
        """Throwing an exception to a thread, which has to wait while that masks it."""  #615 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #615 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #615 (line in Coconut source)
        while True:  #615 (line in Coconut source)

            _coconut_match_check_7 = False  # type: _coconut.bool  #615 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #615 (line in Coconut source)
            if not _coconut_match_check_7:  #618 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #618 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("names" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #618 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("names")  #618 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #618 (line in Coconut source)
                    _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #618 (line in Coconut source)
                    _coconut_match_set_name_names = _coconut_match_temp_58  #618 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_59  #618 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_60  #618 (line in Coconut source)
                    if not _coconut_match_kwargs:  #618 (line in Coconut source)
                        _coconut_match_check_7 = True  #618 (line in Coconut source)
                if _coconut_match_check_7:  #618 (line in Coconut source)
                    names = _coconut_match_set_name_names  #618 (line in Coconut source)
                    target = _coconut_match_set_name_target  #618 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #618 (line in Coconut source)
                    if (isinstance)(target, _threads.ThreadId):  #618 (line in Coconut source)

                        try:  #619 (line in Coconut source)
                            _coconut_tre_check_0 = _throws_to is _coconut_recursive_func_2  #619 (line in Coconut source)
                        except _coconut.NameError:  #619 (line in Coconut source)
                            _coconut_tre_check_0 = False  #619 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #619 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(names, target.thread, exc)  #619 (line in Coconut source)
                            continue  #619 (line in Coconut source)
                        else:  #619 (line in Coconut source)
                            return _coconut_tail_call_of(_throws_to)(names, target.thread, exc)  #619 (line in Coconut source)

                    else:  #618 (line in Coconut source)
                        _coconut_match_check_7 = False  #618 (line in Coconut source)

            if not _coconut_match_check_7:  #620 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #620 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #620 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_args[1]  #620 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #620 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_61, ModelThread if TYPE_CHECKING or _coconut_type(ModelThread) is _coconut_type else _coconut_checkable(ModelThread)):  #620 (line in Coconut source)
                        _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_61, ModelThread, 'ModelThread', 1)  # type: _coconut_matched_fields  #620 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_62  #620 (line in Coconut source)
                        if _coconut_match_temp_63 is not None:  #620 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_63[0]  #620 (line in Coconut source)
                            if not _coconut_match_kwargs:  #620 (line in Coconut source)
                                _coconut_match_check_7 = True  #620 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #620 (line in Coconut source)
                            _coconut_match_check_7 = None  #620 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_61, ModelThread, 'ModelThread', 1, ())  #620 (line in Coconut source)
                if _coconut_match_check_7:  #620 (line in Coconut source)
                    t = _coconut_match_set_name_t  #620 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #620 (line in Coconut source)

                    return _coconut_tail_call_of(_synchronised)(  #620 (line in Coconut source)
                        WillThrowTo(t), lambda ctx, tid: _thrown_to(ctx, tid, t, exc))  #621 (line in Coconut source)

            if not _coconut_match_check_7:  #623 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #623 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("target" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("exc" in _coconut_match_kwargs)):  #623 (line in Coconut source)
                    _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("target")  #623 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("exc")  #623 (line in Coconut source)
                    _coconut_match_set_name_target = _coconut_match_temp_64  #623 (line in Coconut source)
                    _coconut_match_set_name_exc = _coconut_match_temp_65  #623 (line in Coconut source)
                    if not _coconut_match_kwargs:  #623 (line in Coconut source)
                        _coconut_match_check_7 = True  #623 (line in Coconut source)
                if _coconut_match_check_7:  #623 (line in Coconut source)
                    target = _coconut_match_set_name_target  #623 (line in Coconut source)
                    exc = _coconut_match_set_name_exc  #623 (line in Coconut source)

                    return _coconut_tail_call_of(_calls)(_coconut_partial(_exceptions._throw_to_thread, target, exc))  #623 (line in Coconut source)



            if not _coconut_match_check_7:  #615 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _throws_to', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_4)  #615 (line in Coconut source)
            return None  #615 (line in Coconut source)

    _coconut_recursive_func_2 = _throws_to  #615 (line in Coconut source)



@_coconut_tco  #626 (line in Coconut source)
def _thrown_to(ctx: _Context, tid: int, t: int, exc: BaseException) -> _Stepped:  #626 (line in Coconut source)
    if t == tid:  #627 (line in Coconut source)
        return _coconut_tail_call_of(_arriving)(_coconut_partial(ThrowTo, t), ctx, tid, exc)  #628 (line in Coconut source)
    elif t not in ctx.threads or getattr(exc, "_withdrawn", False):  #629 (line in Coconut source)
        return _Stepped(ThrowTo(t, ctx.cstate.masking.get(t)), ctx.returning(tid, ()))  #630 (line in Coconut source)
    elif ctx.threads[t].interruptible:  #631 (line in Coconut source)
        return _coconut_tail_call_of(_arriving)(_coconut_partial(ThrowTo, t), ctx.returning(tid, ()), t, exc)  #632 (line in Coconut source)
    else:  #633 (line in Coconut source)
        return _Stepped(BlockedThrowTo(t), ctx.blocking(tid, _OnMask(t)))  #634 (line in Coconut source)


# Exceptions and masking:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_thrown_to)  #626 (line in Coconut source)


def _catches(  #640 (line in Coconut source)
    io: T.Any,  #641 (line in Coconut source)
    recover: _coconut.typing.Callable[[BaseException], Maybe[T.Any]],  #642 (line in Coconut source)
    result: _coconut.typing.Callable[[T.Any], T.Any]=ident  #643 (line in Coconut source)
    ) -> _Op:  #644 (line in Coconut source)
    return _Op(WillCatching(), lambda ctx, tid: ((lambda thread: _Stepped(  #645 (line in Coconut source)
        Catching(),  #646 (line in Coconut source)
        ctx.running(  #647 (line in Coconut source)
            tid, io, (_Handler(recover, result, thread.masking), thread.frames)))))(  #648 (line in Coconut source)
        ctx.threads[tid]))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catches)  #640 (line in Coconut source)


@_coconut_tco  #653 (line in Coconut source)
def _catches_type(_: _Names, io: T.Any, handler: _coconut.typing.Callable[[T.Any], T.Any]) -> _Op:  #653 (line in Coconut source)
    return _coconut_tail_call_of(_catches)(io, lambda e: (  #654 (line in Coconut source)
        Just(handler(e))  #655 (line in Coconut source)
        if (isinstance)(e, _exceptions._handled_type(handler))  #656 (line in Coconut source)
        else nothing))  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catches_type)  #653 (line in Coconut source)


@_coconut_tco  #661 (line in Coconut source)
def _catches_just(  #661 (line in Coconut source)
    _: _Names,  #662 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], Maybe[T.Any]],  #663 (line in Coconut source)
    io: T.Any,  #664 (line in Coconut source)
    handler: _coconut.typing.Callable[[T.Any], T.Any]  #665 (line in Coconut source)
    ) -> _Op:  #666 (line in Coconut source)
    return _coconut_tail_call_of(_catches)(io, lambda e: fmap(handler, pred(e)))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_catches_just)  #661 (line in Coconut source)


@_coconut_tco  #670 (line in Coconut source)
def _tries(_: _Names, io: T.Any, exc_type: T.Any) -> _Op:  #670 (line in Coconut source)
    return _coconut_tail_call_of(_catches)(  #671 (line in Coconut source)
        io,  #672 (line in Coconut source)
        lambda e: Just(IO.__pure__(Left(e))) if (isinstance)(e, exc_type) else nothing,  #673 (line in Coconut source)
        Right)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tries)  #670 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def _cleans_up(_: _Names, io: T.Any, handler: T.Any) -> _Op:  #678 (line in Coconut source)
    return _coconut_tail_call_of(_catches)(io, lambda e: Just((bind)(asIO(handler), (lambda _: _exceptions.throwIO(e)))))  #679 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cleans_up)  #678 (line in Coconut source)


def _sets_mask(  #682 (line in Coconut source)
    restoring: bool,  #683 (line in Coconut source)
    masking: _coconut.typing.Callable[[MaskingState], MaskingState],  #684 (line in Coconut source)
    action: _coconut.typing.Callable[[MaskingState], T.Any]  #685 (line in Coconut source)
    ) -> _Op:  #686 (line in Coconut source)
    """Runs an action (that depends on the old masking state) with a new one, then goes back."""  #687 (line in Coconut source)

    def set_mask(ctx: _Context, tid: int) -> _Stepped:  #689 (line in Coconut source)
        thread = ctx.threads[tid]  #690 (line in Coconut source)
        new = masking(thread.masking)  #691 (line in Coconut source)
        return _Stepped(  #692 (line in Coconut source)
            SetMasking(restoring, new),  #693 (line in Coconut source)
            ctx.running(  #694 (line in Coconut source)
                tid,  #695 (line in Coconut source)
                # (in a bind, since what gives the action could raise something)
                (bind)(IO.__pure__(thread.masking), action),  #697 (line in Coconut source)
                (_Restore(restoring, thread.masking), thread.frames),  #698 (line in Coconut source)
                new))  #699 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(set_mask, None, lambda: {"_Context": lambda: _Context, "int": lambda: int, "_Stepped": lambda: _Stepped})  #689 (line in Coconut source)


    return _Op(WillSetMasking(restoring, masking(Unmasked())), set_mask)  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sets_mask)  #682 (line in Coconut source)


@_coconut_tco  #706 (line in Coconut source)
def _masks(_: _Names, state: MaskingState, body: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], IO]], IO]) -> _Op:  #706 (line in Coconut source)
    return _coconut_tail_call_of(_sets_mask)(False,  #707 (line in Coconut source)
        _coconut_complex_partial(_stronger, {1: state}, 2, ()),  #709 (line in Coconut source)
        lambda old: body(lambda io: IO(_coconut_partial(_exceptions._running_with_mask, old, io))))  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_masks)  #706 (line in Coconut source)


def _is_masked(_: _Names) -> _Op:  #714 (line in Coconut source)
    return _Op(WillGetMaskingState(), lambda ctx, tid:  #715 (line in Coconut source)
        ((lambda masking: _Stepped(GetMaskingState(masking), ctx.returning(tid, masking))))(  #716 (line in Coconut source)
        ctx.threads[tid].masking))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_masked)  #714 (line in Coconut source)


if TYPE_CHECKING:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    def _interrupting(old: MaskingState) -> MaskingState:  #720 (line in Coconut source)
        """The masking state inside of interruptible."""  #720 (line in Coconut source)

        _coconut_case_fields_9 = _coconut_match_fields(None, MaskedInterruptible, 'MaskedInterruptible', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(MaskedInterruptible, _coconut.typing.cast(MaskedInterruptible, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #723 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_5):  #723 (line in Coconut source)
            return Unmasked()  #723 (line in Coconut source)
        return old  #724 (line in Coconut source)


# Invariants:


else:  #720 (line in Coconut source)
    @_coconut_tco  #720 (line in Coconut source)
    @_coconut_match_params('0 old', {"old": 'MaskingState', "return": 'MaskingState'})  #720 (line in Coconut source)
    def _interrupting(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #720 (line in Coconut source)
        """The masking state inside of interruptible."""  #720 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #720 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #720 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #720 (line in Coconut source)
        if not _coconut_match_check_8:  #723 (line in Coconut source)
            if _coconut_match_args_len == 1:  #723 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #723 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, MaskedInterruptible if TYPE_CHECKING or _coconut_type(MaskedInterruptible) is _coconut_type else _coconut_checkable(MaskedInterruptible)):  #723 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, MaskedInterruptible, 'MaskedInterruptible', 0)  # type: _coconut_matched_fields  #723 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #723 (line in Coconut source)
                        if not _coconut_match_kwargs:  #723 (line in Coconut source)
                            _coconut_match_check_8 = True  #723 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #723 (line in Coconut source)
                        _coconut_match_check_8 = None  #723 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_66, MaskedInterruptible, 'MaskedInterruptible', 0, ())  #723 (line in Coconut source)
            if _coconut_match_check_8:  #723 (line in Coconut source)

                return _coconut_tail_call_of(Unmasked)()  #723 (line in Coconut source)

        if not _coconut_match_check_8:  #724 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("old" in _coconut_match_kwargs)):  #724 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("old")  #724 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_68  #724 (line in Coconut source)
                if not _coconut_match_kwargs:  #724 (line in Coconut source)
                    _coconut_match_check_8 = True  #724 (line in Coconut source)
            if _coconut_match_check_8:  #724 (line in Coconut source)
                old = _coconut_match_set_name_old  #724 (line in Coconut source)

                return old  #724 (line in Coconut source)






        if not _coconut_match_check_8:  #720 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _interrupting', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_5)  #720 (line in Coconut source)




def _register(_invariant: IO[T.Any]) -> Unit:  #730 (line in Coconut source)
    return ()  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_register)  #730 (line in Coconut source)


def _registers(_: _Names, invariant: IO[T.Any]) -> _Op:  #733 (line in Coconut source)
    return _Op(WillRegisterInvariant(), lambda ctx, tid: _Stepped(  #734 (line in Coconut source)
        RegisterInvariant(),  #735 (line in Coconut source)
        ctx._replace(invariants=(*ctx.invariants, invariant)).returning(tid, ())))  #736 (line in Coconut source)


#: the primitives that aren't a single step: what they're made from, by the ids of their functions
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_registers)  #733 (line in Coconut source)


_DERIVED: T.Dict[int, _coconut.typing.Callable[..., T.Any]] = {  #741 (line in Coconut source)
    id(_iorefs._modify): lambda ref, func: (bind)(IO(_coconut_partial(_iorefs._get, ref)),  #742 (line in Coconut source)
        (lambda x: IO(_coconut_partial(_iorefs._set, ref, func(x))))),  #743 (line in Coconut source)
    id(_iorefs._set_atomically): lambda ref, x: IO(  #745 (line in Coconut source)
        _coconut_lambda_partial(_iorefs._atomic_modify, ref, lambda _: (x, ()))),  #746 (line in Coconut source)
    id(_exceptions._allow_interrupt): lambda: IO(  #748 (line in Coconut source)
        _coconut_partial(_exceptions._interruptible, IO.__pure__(())))}  #749 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #741 (line in Coconut source)

#: the step for each of the primitives that threads interact by, by the ids of their functions
_MODELS: T.Dict[int, _coconut.typing.Callable[..., _Op]] = {  #754 (line in Coconut source)
    id(MVar): _makes_mvar,  #755 (line in Coconut source)
    id(_new_full): _makes_mvar,  #756 (line in Coconut source)
    id(_take): _takes,  #757 (line in Coconut source)
    id(_put): _puts,  #758 (line in Coconut source)
    id(_read): _reads,  #759 (line in Coconut source)
    id(_try_take): _tries_take,  #760 (line in Coconut source)
    id(_try_put): _tries_put,  #761 (line in Coconut source)
    id(_try_read): _tries_read,  #762 (line in Coconut source)
    id(_is_empty): _coconut_partial(_tries_read, func=(_coconut_complex_partial(_coconut.operator.eq, {1: nothing}, 2, ()))),  #763 (line in Coconut source)
    id(_iorefs.IORef): _makes_ioref,  #764 (line in Coconut source)
    id(_iorefs._get): _gets,  #765 (line in Coconut source)
    id(_iorefs._set): _sets,  #766 (line in Coconut source)
    id(_iorefs._atomic_modify): _modifies,  #767 (line in Coconut source)
    id(_stm.TVar): _makes_tvar,  #768 (line in Coconut source)
    id(_stm._read_now): _reads_now,  #769 (line in Coconut source)
    id(_stm._atomically): _transacts,  #770 (line in Coconut source)
    id(_threads._fork): _forks,  #771 (line in Coconut source)
    id(_threads._my_thread_id): _knows_itself,  #772 (line in Coconut source)
    id(_threads._yield): _yields,  #773 (line in Coconut source)
    id(_threads._delay): _delays,  #774 (line in Coconut source)
    id(_threads._wait_for_thread): _waits,  #775 (line in Coconut source)
    id(_exceptions.throw): lambda _, exc: _throwing(exc),  #776 (line in Coconut source)
    id(_exceptions._throw_to_thread): _throws_to,  #777 (line in Coconut source)
    id(_exceptions._catching): _catches_type,  #778 (line in Coconut source)
    id(_exceptions._catch_just): _catches_just,  #779 (line in Coconut source)
    id(_exceptions._trying): _tries,  #780 (line in Coconut source)
    id(_exceptions._on_exception): _cleans_up,  #781 (line in Coconut source)
    id(_exceptions._masking): _masks,  #782 (line in Coconut source)
    id(_exceptions._running_with_mask): lambda _, state, io: _sets_mask(  #783 (line in Coconut source)
        True, const(state), const(io)),  #784 (line in Coconut source)
    id(_exceptions._interruptible): lambda _, io: _sets_mask(  #786 (line in Coconut source)
        True, _interrupting, const(io)),  #787 (line in Coconut source)
    id(_masking_state): _is_masked,  #789 (line in Coconut source)
    id(_register): _registers}  #790 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #754 (line in Coconut source)


# Executions:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #797 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #797 (line in Coconut source)
if TYPE_CHECKING:  #797 (line in Coconut source)
    class _coconut_data_fields_Execution(_coconut.typing.Tuple['Either[Condition, _coconut_typevar_A_0]', '_coconut_typevar_S_0', 'Trace', '_Context'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_S_0]):  #797 (line in Coconut source)
        __match_args__ = ('result', 'state', 'trace', 'context')  #797 (line in Coconut source)
        def __new__(cls,  #797 (line in Coconut source)
            result: 'Either[Condition, _coconut_typevar_A_0]',  #798 (line in Coconut source)
            state: '_coconut_typevar_S_0',  #799 (line in Coconut source)
            trace: 'Trace',  #800 (line in Coconut source)
            context: '_Context'):  #801 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #797 (line in Coconut source)
        @_coconut.property  #797 (line in Coconut source)
        def result(self) -> 'Either[Condition, _coconut_typevar_A_0]':  #797 (line in Coconut source)
            raise _coconut.NotImplementedError()  #797 (line in Coconut source)
        @_coconut.property  #797 (line in Coconut source)
        def state(self) -> '_coconut_typevar_S_0':  #797 (line in Coconut source)
            raise _coconut.NotImplementedError()  #797 (line in Coconut source)
        @_coconut.property  #797 (line in Coconut source)
        def trace(self) -> 'Trace':  #797 (line in Coconut source)
            raise _coconut.NotImplementedError()  #797 (line in Coconut source)
        @_coconut.property  #797 (line in Coconut source)
        def context(self) -> '_Context':  #797 (line in Coconut source)
            raise _coconut.NotImplementedError()  #797 (line in Coconut source)
else:  #797 (line in Coconut source)
    class _coconut_data_fields_Execution(_coconut.NamedTuple("Execution", [("result", 'Either[Condition, _coconut_typevar_A_0]'), ("state", '_coconut_typevar_S_0'), ("trace", 'Trace'), ("context", '_Context')]), _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_S_0]):  #797 (line in Coconut source)
        __slots__ = ()  #797 (line in Coconut source)
class Execution(_coconut_data_fields_Execution[_coconut_typevar_A_0, _coconut_typevar_S_0], _coconut.typing.Generic[_coconut_typevar_A_0, _coconut_typevar_S_0]):  #797 (line in Coconut source)
    """How an execution went: its result, the scheduler's state at the end, and each step."""  #803 (line in Coconut source)


    __slots__ = ()  #797 (line in Coconut source)
    _coconut_is_data = True  #797 (line in Coconut source)
    __match_args__ = ('result', 'state', 'trace', 'context')  #797 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #797 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #797 (line in Coconut source)
    def __eq__(self, other):  #797 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #797 (line in Coconut source)
    def __hash__(self):  #797 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #797 (line in Coconut source)
    if not TYPE_CHECKING:  #797 (line in Coconut source)
        result: Either[Condition, _coconut_typevar_A_0]  #797 (line in Coconut source)
        state: _coconut_typevar_S_0  #797 (line in Coconut source)
        trace: Trace  #797 (line in Coconut source)
        context: _Context  #797 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #797 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #797 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #797 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #797 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #797 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, state, trace, context,) = _coconut.data_field_getters(4)  #797 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #797 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'state', 'trace', 'context'))  #797 (line in Coconut source)

def _ready(ctx: _Context) -> T.Dict[int, _Op]:  #806 (line in Coconut source)
    """What each thread that isn't blocked will do, and the writes that could be committed, in order."""  #807 (line in Coconut source)
    ops = {**{  #808 (line in Coconut source)
            commitThreadId(*key): _commits(key, writes)  #810 (line in Coconut source)
            for key, writes in ctx.buffers.items()},  #811 (line in Coconut source)
        **{t: thread.op for t, thread in ctx.threads.items() if thread.blocked is None}}  #813 (line in Coconut source)
    return {t: ops[t] for t in sorted(ops)}  #815 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ready)  #806 (line in Coconut source)


def _after_step(tid: int, stepped: _Stepped) -> _Context:  #818 (line in Coconut source)
    """The context after a step, by when a thread might be one that can be interrupted."""  #819 (line in Coconut source)
    ctx = stepped.context  #820 (line in Coconut source)
    new_ctx = ctx._replace(cstate=ctx.cstate.after(ctx.memtype, tid, stepped.action))  #821 (line in Coconut source)
    if tid in ctx.threads and not ctx.threads[tid].interruptible:  #822 (line in Coconut source)
        return new_ctx  #823 (line in Coconut source)
    return new_ctx.woken(_OnMask(tid))[0]  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after_step)  #818 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def _broken(ctx: _Context) -> _coconut.typing.Optional[Condition]:  #827 (line in Coconut source)
    """The first invariant that doesn't hold, if there is one."""  #828 (line in Coconut source)
    failed = next((r for r in map(_coconut_partial(_calling, unIO), ctx.invariants) if not r), None)  #829 (line in Coconut source)
    if failed is None:  #830 (line in Coconut source)
        return None  #830 (line in Coconut source)
    return _coconut_tail_call_of(InvariantFailure)(failed.error)  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_broken)  #827 (line in Coconut source)


@_coconut_tco  #833 (line in Coconut source)
def _go(  #833 (line in Coconut source)
    sched: Scheduler[T.Any],  #834 (line in Coconut source)
    checking: bool,  #835 (line in Coconut source)
    ctx: _Context,  #836 (line in Coconut source)
    state: T.Any,  #837 (line in Coconut source)
    prior: Prior,  #838 (line in Coconut source)
    steps: T.Tuple[T.Any, ...]  #839 (line in Coconut source)
    ) -> Execution[T.Any, T.Any]:  #840 (line in Coconut source)
    """
    Runs the threads of a context until the main one ends. The steps so far are
    a linked list, (last, (the one before, …)).
    """  #844 (line in Coconut source)
    ended = lambda result, last, new_state=state: Execution(  #845 (line in Coconut source)
        result, new_state, tuple(unfold(lambda xs: xs or None, last))[::-1], ctx)  #846 (line in Coconut source)
    _coconut_case_match_to_2 = ctx.result  #848 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #849 (line in Coconut source)
    if TYPE_CHECKING:  #849 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #849 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #849 (line in Coconut source)
        x = _coconut_sentinel  #849 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #849 (line in Coconut source)
        _coconut_match_temp_69 = _coconut_match_fields(_coconut_case_match_to_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #849 (line in Coconut source)
        if _coconut_match_temp_69 is not None:  #849 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_69[0]  #849 (line in Coconut source)
            _coconut_case_match_check_2 = True  #849 (line in Coconut source)
    if _coconut_case_match_check_2:  #849 (line in Coconut source)
        x = _coconut_match_set_name_x  #849 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #849 (line in Coconut source)
        return _coconut_tail_call_of(ended)(Right(x), steps)  #850 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #851 (line in Coconut source)
        if TYPE_CHECKING:  #851 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #851 (line in Coconut source)
            assert not _coconut.isinstance(ctx.result, _coconut.unhandled_data_type(Just, 1)[0] or Just)  #851 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #851 (line in Coconut source)
            _coconut_match_temp_70 = _coconut_match_fields(_coconut_case_match_to_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #851 (line in Coconut source)
            if _coconut_match_temp_70 is not None:  #851 (line in Coconut source)
                _coconut_case_match_check_2 = True  #851 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #851 (line in Coconut source)
            if TYPE_CHECKING:  #851 (line in Coconut source)
                assert _coconut.isinstance(ctx.result, Nothing)  #851 (line in Coconut source)
            pass  #852 (line in Coconut source)
        else:  #848 (line in Coconut source)
            if TYPE_CHECKING:  #848 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #848 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #848 (line in Coconut source)
                    _coconut.match_already_handled()  #848 (line in Coconut source)
                else:  #848 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_2)  #848 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_2)  #848 (line in Coconut source)
                assert not _coconut.isinstance(ctx.result, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing)  #848 (line in Coconut source)

    if all((thread.blocked is not None for thread in ctx.threads.values())):  #853 (line in Coconut source)
        return _coconut_tail_call_of(ended)(Left(Deadlock()), steps)  #854 (line in Coconut source)
    ops = _ready(ctx)  #855 (line in Coconut source)
    runnable = tuple(((t, op.lookahead) for t, op in ops.items()))  #856 (line in Coconut source)
    chosen, new_state = sched.scheduleThread(prior, runnable, ctx.cstate, state)  #857 (line in Coconut source)
    if chosen is None:  #858 (line in Coconut source)
        return _coconut_tail_call_of(ended)(Left(Abort()), steps, new_state)  #859 (line in Coconut source)
    if chosen not in ops:  #860 (line in Coconut source)
        raise SchedulerError(  #861 (line in Coconut source)
            f"thread {chosen} can't go on where it did before, so the program isn't deterministic")  #862 (line in Coconut source)
    stepped = ops[chosen].step(ctx, chosen)  #864 (line in Coconut source)
    step = (  #865 (line in Coconut source)
        decisionOf(None if prior is None else prior[0], ops, chosen),  #866 (line in Coconut source)
        tuple(((t, lookahead) for t, lookahead in runnable if t != chosen)),  #867 (line in Coconut source)
        stepped.action)  #868 (line in Coconut source)
    new_ctx = _after_step(chosen, stepped)  #870 (line in Coconut source)
    failure = ((_broken(new_ctx) if checking else None) if (__coconut_none_coalesce_0__ := stepped.failure) is None else __coconut_none_coalesce_0__)  #871 (line in Coconut source)
    if failure is not None:  #872 (line in Coconut source)
        return _coconut_tail_call_of(ended)(Left(failure), (step, steps), new_state)  #873 (line in Coconut source)
    return _coconut_tail_call_of(_go)(  #874 (line in Coconut source)
        sched, checking, new_ctx, new_state, (chosen, stepped.action), (step, steps))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go)  #833 (line in Coconut source)


@_coconut_tco  #879 (line in Coconut source)
def _starting(ctx: _Context, io: T.Any) -> _Context:  #879 (line in Coconut source)
    """With a main thread that's about to run io."""  #880 (line in Coconut source)
    return _coconut_tail_call_of(ctx._replace)(  #881 (line in Coconut source)
        result=nothing,  #882 (line in Coconut source)
        threads={  #883 (line in Coconut source)
            **ctx.threads,  #884 (line in Coconut source)
            initialThread: _Thread(*_settle(ctx.names, io, ()), Unmasked())})  #885 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_starting)  #879 (line in Coconut source)


@_coconut_tco  #890 (line in Coconut source)
def _alone(ctx: _Context, io: T.Any) -> Execution[T.Any, T.Any]:  #890 (line in Coconut source)
    """Runs io without interrupting any thread that can go on, as the setup of a program is."""  #891 (line in Coconut source)
    return _coconut_tail_call_of(_go)(  #892 (line in Coconut source)
        roundRobinSchedNP(),  #893 (line in Coconut source)
        False,  #894 (line in Coconut source)
        _starting(ctx._replace(memtype=SequentialConsistency()), io), (),  #895 (line in Coconut source)
        None, ())  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_alone)  #890 (line in Coconut source)


__all__ = ["Execution",]  #902 (line in Coconut source)
