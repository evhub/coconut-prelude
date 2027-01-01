#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7d0bc192

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Database/Redis/Core.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Core: the Redis monad, and sending commands in it.

A command is a Redis action that results in Right(what the server said), or in
Left(reply) if that isn't of the command's type, such as an error. Commands
that don't depend on each other, which are combined with liftA2, mapM,
sequence, and the like, are sent together (pipelined), rather than waiting for
the reply to one before the next is sent.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

from prelude.base.classes import ByType  #13 (line in Coconut source)
from prelude.base.classes import Monadic  #13 (line in Coconut source)
from prelude.base.classes import asTypeOf  #13 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import lift  #13 (line in Coconut source)
from prelude.base.classes import noInstance  #13 (line in Coconut source)
from prelude.base.instances import defines  #16 (line in Coconut source)
from prelude.base.instances import method  #16 (line in Coconut source)
from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.base.types import Either  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.Data.IORef import IORef  #21 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef_  #21 (line in Coconut source)
from prelude.Database.Redis.Hooks import Hooks  #22 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #23 (line in Coconut source)
from prelude.Database.Redis.Protocol import renderRequest  #23 (line in Coconut source)
from prelude.Database.Redis.ProtocolPipelining import Connection  #24 (line in Coconut source)
from prelude.Database.Redis.Types import decode  #25 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #25 (line in Coconut source)
from prelude.typevars import TypeForm  #26 (line in Coconut source)


# Commands that are sent together:


class _coconut_union__Batch(_coconut.union_base):  #32 (line in Coconut source)
    """A computation that's made of commands that don't depend on each other."""  #33 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[_Const], _coconut.typing.Type[_Request], _coconut.typing.Type[_Fmap], _coconut.typing.Type[_Ap]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union__Batch]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('_Const', '_Request', '_Fmap', '_Ap')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union__Batch = _coconut.class_named(_coconut_py_str('_Batch'))(_coconut_union__Batch)  #32 (line in Coconut source)
class _Const(_coconut_union__Batch, _coconut.NamedTuple("_Const", [("x", 'T.Any')]), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('x',)  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        x: T.Any  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #34 (line in Coconut source)
class _Request(_coconut_union__Batch, _coconut.NamedTuple("_Request", [("tp", 'T.Any'), ("args", '_coconut.typing.Sequence[bytes]')]), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ('tp', 'args')  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        tp: T.Any  #35 (line in Coconut source)
        args: _coconut.typing.Sequence[bytes]  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tp, args,) = _coconut.data_field_getters(2)  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tp', 'args'))  #35 (line in Coconut source)
class _Fmap(_coconut_union__Batch, _coconut.NamedTuple("_Fmap", [("func", '_coconut.typing.Callable[[T.Any], T.Any]'), ("batch", '_Batch')]), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('func', 'batch')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        func: _coconut.typing.Callable[[T.Any], T.Any]  #36 (line in Coconut source)
        batch: _Batch  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, batch,) = _coconut.data_field_getters(2)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'batch'))  #36 (line in Coconut source)
class _Ap(_coconut_union__Batch, _coconut.NamedTuple("_Ap", [("func", '_Batch'), ("arg", '_Batch')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        func: _Batch  #37 (line in Coconut source)
        arg: _Batch  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #37 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    _Batch: _coconut.typing.TypeAlias = _Const | _Request | _Fmap | _Ap  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union__Batch.__union_variants__ = (_Const, _Request, _Fmap, _Ap)  #32 (line in Coconut source)
    _coconut_union__Batch.__union__ = _coconut_union__Batch  #32 (line in Coconut source)
    _Batch = _coconut_union__Batch  #32 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    def _visited(stack: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[_Batch, T.Any])]:  #40 (line in Coconut source)
        """The next node of the batches on a stack, and what's left (its parts, last one first)."""  #40 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #40 (line in Coconut source)
            if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 0 or _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #40 (line in Coconut source)
                pass  #40 (line in Coconut source)
            else:  #40 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #40 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #43 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 0:  #43 (line in Coconut source)
            return None  #43 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #44 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #44 (line in Coconut source)
            _coconut_case_item_0 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _Ap)  #44 (line in Coconut source)
            func = _coconut_case_item_0.func  #44 (line in Coconut source)
            arg = _coconut_case_item_0.arg  #44 (line in Coconut source)
            _coconut_case_node_0 = _coconut_case_item_0  #44 (line in Coconut source)
            _coconut_case_rest_0 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #44 (line in Coconut source)
            return (_coconut_case_node_0, (arg, (func, _coconut_case_rest_0)))  #44 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #45 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2 and _coconut.bool():  #45 (line in Coconut source)
            _coconut_case_item_1 = stack[0]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _Fmap)  #45 (line in Coconut source)
            batch = _coconut_case_item_1.batch  #45 (line in Coconut source)
            _coconut_case_node_1 = _coconut_case_item_1  #45 (line in Coconut source)
            _coconut_case_rest_1 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #45 (line in Coconut source)
            return (_coconut_case_node_1, (batch, _coconut_case_rest_1))  #45 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #46 (line in Coconut source)
        if _coconut.isinstance(stack, _coconut.abc.Sequence) and not _coconut.isinstance(stack, (_coconut.str, _coconut.bytes)) and _coconut.len(stack) == 2:  #46 (line in Coconut source)
            _coconut_case_node_2 = _coconut_sentinel  #46 (line in Coconut source)
            _coconut_case_rest_2 = stack[1]  # pyright: ignore[reportGeneralTypeIssues]  #46 (line in Coconut source)
            return (_coconut_case_node_2, _coconut_case_rest_2)  #46 (line in Coconut source)


        raise _coconut.NotImplementedError  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    @_coconut_match_params('1 stack', {"stack": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[_Batch, T.Any])]'})  #40 (line in Coconut source)
    def _visited(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """The next node of the batches on a stack, and what's left (its parts, last one first)."""  #40 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
        if not _coconut_match_check_0:  #43 (line in Coconut source)
            if not TYPE_CHECKING:  #43 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #43 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #43 (line in Coconut source)
                if _coconut_match_args_len == 1:  #43 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #43 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 0):  #43 (line in Coconut source)
                        if not _coconut_match_kwargs:  #43 (line in Coconut source)
                            _coconut_match_check_0 = True  #43 (line in Coconut source)
                if _coconut_match_check_0:  #43 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #43 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #43 (line in Coconut source)

                    return None  #43 (line in Coconut source)

        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #44 (line in Coconut source)
                if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #44 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #44 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_1[1]  #44 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, _Ap):  #44 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is _Ap and _coconut.len(_coconut_match_temp_2) == 2 else _coconut_match_data_fields(_coconut_match_temp_2, _Ap, '_Ap', 2)  #44 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #44 (line in Coconut source)
                                _coconut_match_set_name_func = _coconut_match_temp_3[0]  #44 (line in Coconut source)
                                _coconut_match_set_name_arg = _coconut_match_temp_3[1]  #44 (line in Coconut source)
                                if not _coconut_match_kwargs:  #44 (line in Coconut source)
                                    _coconut_match_check_0 = True  #44 (line in Coconut source)
                if _coconut_match_check_0:  #44 (line in Coconut source)
                    node = _coconut_match_set_name_node  #44 (line in Coconut source)
                    func = _coconut_match_set_name_func  #44 (line in Coconut source)
                    arg = _coconut_match_set_name_arg  #44 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #44 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #44 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Ap(func, arg) as node, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #44 (line in Coconut source)

                    return (node, (arg, (func, rest)))  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #45 (line in Coconut source)
                if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[0]  #45 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2):  #45 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_4[0]  #45 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4[0]  #45 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_4[1]  #45 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_5, _Fmap):  #45 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Fmap and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Fmap, '_Fmap', 2)  #45 (line in Coconut source)
                            if _coconut_match_temp_6 is not None:  #45 (line in Coconut source)
                                _coconut_match_set_name_batch = _coconut_match_temp_6[1]  #45 (line in Coconut source)
                                if not _coconut_match_kwargs:  #45 (line in Coconut source)
                                    _coconut_match_check_0 = True  #45 (line in Coconut source)
                if _coconut_match_check_0:  #45 (line in Coconut source)
                    node = _coconut_match_set_name_node  #45 (line in Coconut source)
                    batch = _coconut_match_set_name_batch  #45 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #45 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #45 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((_Fmap(_, batch) as node, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #45 (line in Coconut source)

                    return (node, (batch, rest))  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #46 (line in Coconut source)
                if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #46 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #46 (line in Coconut source)
                        _coconut_match_set_name_node = _coconut_match_temp_7[0]  #46 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_7[1]  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    node = _coconut_match_set_name_node  #46 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #46 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #46 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((node, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #46 (line in Coconut source)

                    return (node, rest)  #46 (line in Coconut source)



        if _coconut_match_check_0 is False:  #40 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _visited', _coconut_match_args, _coconut_match_kwargs)  #40 (line in Coconut source)




if TYPE_CHECKING:  #49 (line in Coconut source)
    def _evaluated(result_of: _coconut.typing.Callable[[_Request], T.Any], stack: T.Any, node: _Batch) -> T.Any:  #49 (line in Coconut source)
        """The stack of values, after one more node; the replies are for its requests."""  #49 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #49 (line in Coconut source)
            if _coconut.isinstance(node, _Const) or _coconut.isinstance(node, _Request):  #49 (line in Coconut source)
                pass  #49 (line in Coconut source)
            elif _coconut.isinstance(node, _Fmap):  #49 (line in Coconut source)
                _coconut.match_unhandled(node)  #49 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #49 (line in Coconut source)
                    pass  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)
            elif _coconut.isinstance(node, _Ap):  #49 (line in Coconut source)
                _coconut.match_unhandled(node)  #49 (line in Coconut source)
                if _coconut.isinstance(stack, _coconut.tuple) and _coconut.len(stack) == 2:  #49 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = stack[1]  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #49 (line in Coconut source)
                        pass  #49 (line in Coconut source)
                    else:  #49 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)
                else:  #49 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(stack, stack if not _coconut.isinstance(stack, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #49 (line in Coconut source)
            else:  #49 (line in Coconut source)
                _coconut.match_must_be_total(node)  #49 (line in Coconut source)
        if _coconut.isinstance(node, _Const):  #52 (line in Coconut source)
            _coconut_case_x_0 = node.x  #52 (line in Coconut source)
            return (_coconut_case_x_0, stack)  #52 (line in Coconut source)
        if _coconut.isinstance(node, _Request) and _coconut.bool():  #53 (line in Coconut source)
            req = node  #53 (line in Coconut source)
            return (result_of(req), stack)  #53 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #54 (line in Coconut source)
        _coconut_case_item_2 = stack  #54 (line in Coconut source)
        if _coconut.isinstance(node, _Fmap) and _coconut.bool():  #54 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_2, (_coconut.str, _coconut.bytes))  #54 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_2) == 2  #54 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_2[0]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_rest_3 = _coconut_case_item_2[1]  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
            _coconut_case_func_0 = node.func  #54 (line in Coconut source)
            return (_coconut_case_func_0(_coconut_case_x_1), _coconut_case_rest_3)  #54 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((stack,)))  #55 (line in Coconut source)
        _coconut_case_item_3 = stack  #55 (line in Coconut source)
        if _coconut.isinstance(node, _Ap) and _coconut.bool():  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #55 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #55 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_4, (_coconut.str, _coconut.bytes))  #55 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #55 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            _coconut_case_func_1 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            _coconut_case_rest_4 = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #55 (line in Coconut source)
            return (_coconut_case_func_1(_coconut_case_x_2), _coconut_case_rest_4)  #55 (line in Coconut source)


        raise _coconut.NotImplementedError  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    @_coconut_match_params('3 result_of, stack, node', {"result_of": '_coconut.typing.Callable[[_Request], T.Any]', "stack": 'T.Any', "node": '_Batch', "return": 'T.Any'})  #49 (line in Coconut source)
    def _evaluated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """The stack of values, after one more node; the replies are for its requests."""  #49 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_1:  #52 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("stack" not in _coconut_match_kwargs):  #52 (line in Coconut source)
                _coconut_match_set_name_stack = _coconut_match_args[1]  #52 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[2]  #52 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, _Const):  #52 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is _Const and _coconut.len(_coconut_match_temp_8) == 1 else _coconut_match_data_fields(_coconut_match_temp_8, _Const, '_Const', 1)  #52 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #52 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_9[0]  #52 (line in Coconut source)
                        if not _coconut_match_kwargs:  #52 (line in Coconut source)
                            _coconut_match_check_1 = True  #52 (line in Coconut source)
            if _coconut_match_check_1:  #52 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #52 (line in Coconut source)
                x = _coconut_match_set_name_x  #52 (line in Coconut source)

                return (x, stack)  #52 (line in Coconut source)

        if not _coconut_match_check_1:  #53 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("result_of" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("stack" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("result_of")  #53 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("stack")  #53 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #53 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, _Request):  #53 (line in Coconut source)
                    _coconut_match_set_name_result_of = _coconut_match_temp_10  #53 (line in Coconut source)
                    _coconut_match_set_name_stack = _coconut_match_temp_11  #53 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_12  #53 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_data_fields(_coconut_match_temp_12, _Request, '_Request', 0, star=True)  #53 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #53 (line in Coconut source)
                        if not _coconut_match_kwargs:  #53 (line in Coconut source)
                            _coconut_match_check_1 = True  #53 (line in Coconut source)
            if _coconut_match_check_1:  #53 (line in Coconut source)
                result_of = _coconut_match_set_name_result_of  #53 (line in Coconut source)
                stack = _coconut_match_set_name_stack  #53 (line in Coconut source)
                req = _coconut_match_set_name_req  #53 (line in Coconut source)

                return (result_of(req), stack)  #53 (line in Coconut source)

        if not _coconut_match_check_1:  #54 (line in Coconut source)
            if not TYPE_CHECKING:  #54 (line in Coconut source)
                _coconut_case_fact_1 = (_coconut.len(_coconut_match_args[1]) if (_coconut.isinstance(_coconut_match_args[1], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[1], _coconut.list) or _coconut.isinstance(_coconut_match_args[1], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[1], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 3 else -1  #54 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 3:  #54 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1]  #54 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[2]  #54 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list) or _coconut.isinstance(_coconut_match_temp_14, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_14, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_14) == 2) and (_coconut.isinstance(_coconut_match_temp_15, _Fmap)):  #54 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_14[0]  #54 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_14[1]  #54 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15 if _coconut_type(_coconut_match_temp_15) is _Fmap and _coconut.len(_coconut_match_temp_15) == 2 else _coconut_match_data_fields(_coconut_match_temp_15, _Fmap, '_Fmap', 2)  #54 (line in Coconut source)
                        if _coconut_match_temp_16 is not None:  #54 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_16[0]  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_1 = True  #54 (line in Coconut source)
                if _coconut_match_check_1:  #54 (line in Coconut source)
                    x = _coconut_match_set_name_x  #54 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #54 (line in Coconut source)
                    func = _coconut_match_set_name_func  #54 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_14, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_14, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_14, _coconut.str_like_types)):  #54 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, rest), _Fmap(func, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #54 (line in Coconut source)

                    return (func(x), rest)  #54 (line in Coconut source)

        if not _coconut_match_check_1:  #55 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #55 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #55 (line in Coconut source)
                if _coconut_match_args_len == 3:  #55 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_args[1]  #55 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[2]  #55 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2) and (_coconut.isinstance(_coconut_match_temp_18, _Ap)):  #55 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_17[0]  #55 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_17[1]  #55 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_18, _Ap, '_Ap', 0, star=True)  #55 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list) or _coconut.isinstance(_coconut_match_temp_19, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_19, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_19) == 2) and (_coconut_match_temp_20 is not None):  #55 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_19[0]  #55 (line in Coconut source)
                            _coconut_match_set_name_rest = _coconut_match_temp_19[1]  #55 (line in Coconut source)
                            if not _coconut_match_kwargs:  #55 (line in Coconut source)
                                _coconut_match_check_1 = True  #55 (line in Coconut source)
                if _coconut_match_check_1:  #55 (line in Coconut source)
                    x = _coconut_match_set_name_x  #55 (line in Coconut source)
                    func = _coconut_match_set_name_func  #55 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #55 (line in Coconut source)
                    if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_19, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_19, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_19, _coconut.str_like_types)):  #55 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (x, (func, rest)), _Ap(*_))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #55 (line in Coconut source)

                    return (func(x), rest)  #55 (line in Coconut source)



        if _coconut_match_check_1 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _evaluated', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def _run_batch(batch: _Batch, env: RedisEnv) -> T.Any:  #58 (line in Coconut source)
    # (reversed, this has each node after the ones that it's made of)
    nodes = [*unfold(_visited, (batch, ())),][::-1]  #60 (line in Coconut source)
    requests = [node for node in nodes if (_coconut.isinstance)(node, _Request)]  #61 (line in Coconut source)
    replies = iter(env.exchange([req.args for req in requests]) if requests else ())  #62 (line in Coconut source)
    value, _ = reduce(_coconut_lambda_partial(_evaluated, lambda req: env.decoded(req.tp, next(replies))), nodes, ())  #63 (line in Coconut source)
    return value  #64 (line in Coconut source)


# Where commands go:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_batch)  #58 (line in Coconut source)


class _coconut_union_RedisEnv(_coconut.union_base):  #70 (line in Coconut source)
    """
    data RedisEnv = NonClusteredEnv {..} | ClusteredEnv {..}
    -- a connection, or the connections to a cluster. In a transaction, there's
    --  also the number of commands so far, whose replies only come at the end
    """  #75 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    if TYPE_CHECKING:  #70 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NonClusteredEnv], _coconut.typing.Type[ClusteredEnv]], ...]]'  #70 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RedisEnv]]'  #70 (line in Coconut source)
    else:  #70 (line in Coconut source)
        _coconut_union_variants = ('NonClusteredEnv', 'ClusteredEnv')  #70 (line in Coconut source)

    @property  #85 (line in Coconut source)
    def hooks(self: RedisEnv) -> Hooks:  # pyright: ignore[reportGeneralTypeIssues]  #86 (line in Coconut source)
        return self._target.hooks  #86 (line in Coconut source)


    @property  #88 (line in Coconut source)
    def _target(self: RedisEnv) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #89 (line in Coconut source)
        return (self.envConn if (_coconut.isinstance)(self, NonClusteredEnv) else self.connection)  #90 (line in Coconut source)


    @property  #93 (line in Coconut source)
    @_coconut_tco  #94 (line in Coconut source)
    def anyConnection(self: RedisEnv) -> Connection:  # pyright: ignore[reportGeneralTypeIssues]  #94 (line in Coconut source)
        if (_coconut.isinstance)(self, NonClusteredEnv):  #95 (line in Coconut source)
            return self.envConn  #95 (line in Coconut source)
        return _coconut_tail_call_of(self.connection.at)(self.connection.masters()[0])  #96 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def _exchange(self: RedisEnv, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Reply]:  # pyright: ignore[reportGeneralTypeIssues]  #99 (line in Coconut source)
        if (_coconut.isinstance)(self, NonClusteredEnv):  #100 (line in Coconut source)
            return _coconut_tail_call_of(self.envConn.exchange)(requests)  #100 (line in Coconut source)
        return _coconut_tail_call_of(self.connection.exchange)(self.refreshAction, requests)  #101 (line in Coconut source)


    @_coconut_tco  #104 (line in Coconut source)
    def exchange(self: RedisEnv, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Reply]:  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
        """The replies to some requests."""  #105 (line in Coconut source)
        hook = self.hooks.sendRequestHook  #106 (line in Coconut source)
        if hook is ident:  #107 (line in Coconut source)
            return _coconut_tail_call_of(self._exchange)(requests)  #108 (line in Coconut source)
        hooked = hook(lambda req: IO(lambda: self._exchange([req,])[0]))  #109 (line in Coconut source)
        return [unIO(hooked(req)) for req in requests]  #110 (line in Coconut source)


    @_coconut_tco  #112 (line in Coconut source)
    def with_queued(self: RedisEnv, number: IORef[int]) -> RedisEnv:  # pyright: ignore[reportGeneralTypeIssues]  #112 (line in Coconut source)
        return _coconut_tail_call_of(self._replace)(  #112 (line in Coconut source)
            queued=number)  #113 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def decoded(self: RedisEnv, tp: T.Any, reply: Reply) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #116 (line in Coconut source)
        """What a command of a type results in, given what the server said to it."""  #117 (line in Coconut source)
        if self.queued is None:  #118 (line in Coconut source)
            return _coconut_tail_call_of(decode)(tp, reply)  #119 (line in Coconut source)
        # (a transaction's results are in the order of its commands)
        place = unIO(atomicModifyIORef_(self.queued, lambda n: (n + 1, n)))  #121 (line in Coconut source)
        return Queued(lambda replies: decode(tp, replies[place]))  #122 (line in Coconut source)


    # The monad:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #70 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RedisEnv = _coconut.class_named(_coconut_py_str('RedisEnv'))(_coconut_union_RedisEnv)  #70 (line in Coconut source)
class NonClusteredEnv(_coconut_union_RedisEnv, _coconut.NamedTuple("NonClusteredEnv", [("envConn", 'Connection'), ("queued", '_coconut.typing.Optional[IORef[int]]')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('envConn', 'queued')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        envConn: Connection  #76 (line in Coconut source)
        queued: _coconut.typing.Optional[IORef[int]]  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (envConn, queued,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    def __new__(cls, envConn: Connection, queued: _coconut.typing.Optional[IORef[int]]=None):  #76 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (envConn, queued))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #76 (line in Coconut source)
        _field_defaults = {"queued": __new__.__defaults__[0]}  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('envConn', 'queued'))  #76 (line in Coconut source)

class ClusteredEnv(_coconut_union_RedisEnv, _coconut.NamedTuple("ClusteredEnv", [("refreshAction", 'IO[T.Any]'), ("connection", 'T.Any'), ("queued", '_coconut.typing.Optional[IORef[int]]')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('refreshAction', 'connection', 'queued')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        refreshAction: IO[T.Any]  #78 (line in Coconut source)
        connection: T.Any  #78 (line in Coconut source)
        queued: _coconut.typing.Optional[IORef[int]]  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (refreshAction, connection, queued,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        refreshAction: IO[T.Any],  #79 (line in Coconut source)
        connection: T.Any,  #80 (line in Coconut source)
        queued: _coconut.typing.Optional[IORef[int]]=None):  #81 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (refreshAction, connection, queued))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #78 (line in Coconut source)
        _field_defaults = {"queued": __new__.__defaults__[0]}  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('refreshAction', 'connection', 'queued'))  #78 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    RedisEnv: _coconut.typing.TypeAlias = NonClusteredEnv | ClusteredEnv  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    _coconut_union_RedisEnv.__union_variants__ = (NonClusteredEnv, ClusteredEnv)  #70 (line in Coconut source)
    _coconut_union_RedisEnv.__union__ = _coconut_union_RedisEnv  #70 (line in Coconut source)
    RedisEnv = _coconut_union_RedisEnv  #70 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #128 (line in Coconut source)
if TYPE_CHECKING:  #128 (line in Coconut source)
    class _coconut_data_fields_Redis(_coconut.typing.Tuple['ReaderT[RedisEnv, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __match_args__ = ('program',)  #128 (line in Coconut source)
        def __new__(cls, program: 'ReaderT[RedisEnv, IO, _coconut_typevar_A_0]'):  #128 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #128 (line in Coconut source)
        @_coconut.property  #128 (line in Coconut source)
        def program(self) -> 'ReaderT[RedisEnv, IO, _coconut_typevar_A_0]':  #128 (line in Coconut source)
            raise _coconut.NotImplementedError()  #128 (line in Coconut source)
else:  #128 (line in Coconut source)
    class _coconut_data_fields_Redis(_coconut.NamedTuple("Redis", [("program", 'ReaderT[RedisEnv, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
        __slots__ = ()  #128 (line in Coconut source)
class Redis(_coconut_data_fields_Redis[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #128 (line in Coconut source)
    """
    newtype Redis a = Redis (ReaderT RedisEnv IO a)
    -- a computation that uses a connection to a server; runRedis runs it
    """  #132 (line in Coconut source)

    __slots__ = ()  #128 (line in Coconut source)
    _coconut_is_data = True  #128 (line in Coconut source)
    __match_args__ = ('program',)  #128 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #128 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #128 (line in Coconut source)
    def __eq__(self, other):  #128 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #128 (line in Coconut source)
    def __hash__(self):  #128 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #128 (line in Coconut source)
    if not TYPE_CHECKING:  #128 (line in Coconut source)
        program: ReaderT[RedisEnv, IO, _coconut_typevar_A_0]  #128 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #128 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #128 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #128 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #128 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #128 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #128 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (program,) = _coconut.data_field_getters(1)  #128 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #128 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #128 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #128 (line in Coconut source)
        __iter_getitem__ = None  #128 (line in Coconut source)

    @_coconut_tco  #134 (line in Coconut source)
    def unwrap(self) -> T.Any:  #134 (line in Coconut source)
        if (isinstance)(self.program, _BATCHES):  #135 (line in Coconut source)
            return _coconut_tail_call_of(_running)(self._batch)  #135 (line in Coconut source)
        return self.program  #135 (line in Coconut source)


    @property  #138 (line in Coconut source)
    def _batch(self) -> T.Any:  #139 (line in Coconut source)
        return self.program  #139 (line in Coconut source)


    @classmethod  #141 (line in Coconut source)
    @_coconut_tco  #142 (line in Coconut source)
    def __pure__(cls, x: T.Any) -> T.Any:  #142 (line in Coconut source)
        return _coconut_tail_call_of(_redis)(_Const(x))  #142 (line in Coconut source)


    @_coconut_tco  #144 (line in Coconut source)
    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #144 (line in Coconut source)
        return _coconut_tail_call_of(_redis)(  #144 (line in Coconut source)
            _Fmap(func, self._batch) if (isinstance)(self.program, _BATCHES)  #145 (line in Coconut source)
            else fmap(func, self.program))  #146 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __ap__(self, other: T.Any) -> T.Any:  #149 (line in Coconut source)
        arg = self.resolve(other)  #150 (line in Coconut source)
        if (isinstance)(self.program, _BATCHES) and (isinstance)(arg.program, _BATCHES):  #153 (line in Coconut source)
            return _coconut_tail_call_of(_redis)(_Ap(self._batch, arg._batch))  #152 (line in Coconut source)
        return _coconut_tail_call_of(self.__bind__)(lambda func: arg.__fmap__(func))  #154 (line in Coconut source)


    def __liftRedis__(self) -> T.Any:  #157 (line in Coconut source)
        return self  #157 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('program',))  #157 (line in Coconut source)

_BATCHES: T.Any = (_Const, _Request, _Fmap, _Ap)  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


def _redis(program: T.Any) -> Redis[T.Any]:  #163 (line in Coconut source)
    return Redis(program)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redis)  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _running(batch: _Batch) -> ReaderT[RedisEnv, IO, T.Any]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(  #166 (line in Coconut source)
        lambda env: IO(lambda: _run_batch(batch, env)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_running)  #166 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def unRedis(m: Redis[_coconut_typevar_A_1]) -> ReaderT[RedisEnv, IO, _coconut_typevar_A_1]:  #171 (line in Coconut source)
    """
    unRedis :: Redis a -> ReaderT RedisEnv IO a
    -- deconstruct a Redis, such as to use another monad for part of it
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(Redis.resolve(m).unwrap)()  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unRedis)  #171 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def reRedis(m: ReaderT[RedisEnv, IO, _coconut_typevar_A_2]) -> Redis[_coconut_typevar_A_2]:  #179 (line in Coconut source)
    """
    reRedis :: ReaderT RedisEnv IO a -> Redis a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(Redis.over)(m)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reRedis)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def liftRedis(m: Redis[T.Any]) -> T.Any:  #186 (line in Coconut source)
    """
    liftRedis :: MonadRedis m => Redis a -> m a
    -- a Redis action in whatever monad this is used in: a transformer of Redis,
    --  or one of a transformer. Your own monads can define a static
    --  __liftRedis__(m) method
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("liftRedis", _coconut_partial(_lift_redis_at, m))  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftRedis)  #186 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def _lift_redis_at(m: Redis[T.Any], like: T.Any) -> T.Any:  #196 (line in Coconut source)

        if _coconut.isinstance(like, Redis):  #198 (line in Coconut source)
            _coconut_case_like_0 = like  #198 (line in Coconut source)
            return m  #198 (line in Coconut source)
        _coconut_case_like_1 = like  #199 (line in Coconut source)
        if (defines)(_coconut_case_like_1, "__liftRedis__"):  #199 (line in Coconut source)
            return method(_coconut_case_like_1, "__liftRedis__")(m)  #199 (line in Coconut source)
        _coconut_case_like_2 = _coconut_sentinel  #200 (line in Coconut source)
        if (defines)(_coconut_case_like_2, "__lift__"):  #200 (line in Coconut source)
            return lift(liftRedis(m))  #200 (line in Coconut source)
        _coconut_case_like_3 = _coconut_sentinel  #201 (line in Coconut source)
        return noInstance("MonadRedis", _coconut_case_like_3)  #201 (line in Coconut source)


#: what a command gives: Haskell's m (f a), where RedisCtx m f
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 m, like', {"m": 'Redis[T.Any]', "like": 'T.Any', "return": 'T.Any'})  #196 (line in Coconut source)
    def _lift_redis_at(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #196 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_2:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #198 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #198 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_21  #198 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_22, Redis):  #198 (line in Coconut source)
                    _coconut_match_set_name_like = _coconut_match_temp_22  #198 (line in Coconut source)
                    if not _coconut_match_kwargs:  #198 (line in Coconut source)
                        _coconut_match_check_2 = True  #198 (line in Coconut source)
            if _coconut_match_check_2:  #198 (line in Coconut source)
                m = _coconut_match_set_name_m  #198 (line in Coconut source)
                like = _coconut_match_set_name_like  #198 (line in Coconut source)

                return m  #198 (line in Coconut source)

        if not _coconut_match_check_2:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #199 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #199 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_23  #199 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_24  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_2 = True  #199 (line in Coconut source)
            if _coconut_match_check_2:  #199 (line in Coconut source)
                m = _coconut_match_set_name_m  #199 (line in Coconut source)
                like = _coconut_match_set_name_like  #199 (line in Coconut source)
                if (defines)(like, "__liftRedis__"):  #199 (line in Coconut source)

                    return _coconut_tail_call_of(method(like, "__liftRedis__"))(m)  #199 (line in Coconut source)
                else:  #199 (line in Coconut source)
                    _coconut_match_check_2 = False  #199 (line in Coconut source)

        if not _coconut_match_check_2:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #200 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("m" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("m")  #200 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #200 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_25  #200 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_26  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_2 = True  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                m = _coconut_match_set_name_m  #200 (line in Coconut source)
                like = _coconut_match_set_name_like  #200 (line in Coconut source)
                if (defines)(like, "__lift__"):  #200 (line in Coconut source)

                    return _coconut_tail_call_of(lift)(liftRedis(m))  #200 (line in Coconut source)
                else:  #200 (line in Coconut source)
                    _coconut_match_check_2 = False  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("like" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("like")  #201 (line in Coconut source)
                _coconut_match_set_name_like = _coconut_match_temp_27  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_2 = True  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                like = _coconut_match_set_name_like  #201 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadRedis", like)  #201 (line in Coconut source)




        if _coconut_match_check_2 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _lift_redis_at', _coconut_match_args, _coconut_match_kwargs)  #196 (line in Coconut source)




_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #205 (line in Coconut source)
if TYPE_CHECKING:  #205 (line in Coconut source)
    Returning = _coconut.TypeAliasType("Returning", 'Redis[Either[Reply, _coconut_typevar_A_3]]', type_params=(_coconut_typevar_A_3,))  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    Returning = _coconut_type_alias('Returning', 'Redis[Either[Reply, _coconut_typevar_A_3]]', _coconut.globals(), None, None, (_coconut_typevar_A_3,))  #205 (line in Coconut source)



_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #208 (line in Coconut source)

def sendRequest(tp: TypeForm[_coconut_typevar_A_4], request: _coconut.typing.Iterable[T.Any]) -> Returning[_coconut_typevar_A_4]:  #208 (line in Coconut source)
    """
    sendRequest :: (RedisCtx m f, RedisResult a) => [ByteString] -> m (f a)
    -- sends a command, such as sendRequest(int, ["ECHO", 3]), and reads its
    --  reply as a value of a type
    """  #213 (line in Coconut source)
    return T.cast(T.Any, _redis(_Request(tp, [encode(arg) for arg in request])))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendRequest)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def send(request: _coconut.typing.Iterable[T.Any]) -> Redis[Unit]:  #217 (line in Coconut source)
    """
    send :: MonadRedis m => [ByteString] -> m ()
    -- sends a command whose reply isn't read, or read with recv
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(reRedis)(ReaderT(lambda env: IO(  #222 (line in Coconut source)
        lambda: env.anyConnection.write(renderRequest([encode(arg) for arg in request])))))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #217 (line in Coconut source)


recv: Redis[Reply] = reRedis(ReaderT(lambda env: IO(lambda: env.anyConnection.read())))  #227 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #227 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #230 (line in Coconut source)

@_coconut_tco  #233 (line in Coconut source)
def runRedisInternal(conn: Connection, redis: Redis[_coconut_typevar_A_5]) -> IO[_coconut_typevar_A_5]:  #230 (line in Coconut source)
    """
    runRedisInternal :: Connection -> Redis a -> IO a
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(unRedis(redis), NonClusteredEnv(conn))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRedisInternal)  #230 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #237 (line in Coconut source)

@_coconut_tco  #244 (line in Coconut source)
def runRedisClusteredInternal(  #237 (line in Coconut source)
    connection: T.Any,  #238 (line in Coconut source)
    refresh: IO[T.Any],  #239 (line in Coconut source)
    redis: Redis[_coconut_typevar_A_6]  #240 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_6]:  #241 (line in Coconut source)
    """
    runRedisClusteredInternal :: Connection -> IO ShardMap -> Redis a -> IO a
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(unRedis(redis), ClusteredEnv(refresh, connection))  #245 (line in Coconut source)


# What a command results in, in a transaction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRedisClusteredInternal)  #237 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #251 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #260 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #262 (line in Coconut source)
if TYPE_CHECKING:  #251 (line in Coconut source)
    class _coconut_data_fields_Queued(_coconut.typing.Tuple['_coconut.typing.Callable[[_coconut.typing.Sequence[Reply]], Either[Reply, _coconut_typevar_A_7]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_7]):  #251 (line in Coconut source)
        __match_args__ = ('func',)  #251 (line in Coconut source)
        def __new__(cls, func: '_coconut.typing.Callable[[_coconut.typing.Sequence[Reply]], Either[Reply, _coconut_typevar_A_7]]'):  #251 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #251 (line in Coconut source)
        @_coconut.property  #251 (line in Coconut source)
        def func(self) -> '_coconut.typing.Callable[[_coconut.typing.Sequence[Reply]], Either[Reply, _coconut_typevar_A_7]]':  #251 (line in Coconut source)
            raise _coconut.NotImplementedError()  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    class _coconut_data_fields_Queued(_coconut.NamedTuple("Queued", [("func", '_coconut.typing.Callable[[_coconut.typing.Sequence[Reply]], Either[Reply, _coconut_typevar_A_7]]')]), _coconut.typing.Generic[_coconut_typevar_A_7]):  #251 (line in Coconut source)
        __slots__ = ()  #251 (line in Coconut source)
class Queued(_coconut_data_fields_Queued[_coconut_typevar_A_7], Monadic[_coconut_typevar_A_7], _coconut.typing.Generic[_coconut_typevar_A_7]):  #251 (line in Coconut source)
    """
    data Queued a
    -- the result of a command in a transaction, that will only exist after the
    --  transaction was run. It's a monad, for combining such results
    """  #256 (line in Coconut source)
    __slots__ = ()  #251 (line in Coconut source)
    _coconut_is_data = True  #251 (line in Coconut source)
    __match_args__ = ('func',)  #251 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #251 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #251 (line in Coconut source)
    def __eq__(self, other):  #251 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #251 (line in Coconut source)
    def __hash__(self):  #251 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #251 (line in Coconut source)
    if not TYPE_CHECKING:  #251 (line in Coconut source)
        func: _coconut.typing.Callable[[_coconut.typing.Sequence[Reply]], Either[Reply, _coconut_typevar_A_7]]  #251 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #251 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #251 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #251 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #251 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #251 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #251 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #251 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #251 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #251 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #251 (line in Coconut source)
        __iter_getitem__ = None  #251 (line in Coconut source)

    @staticmethod  #257 (line in Coconut source)
    def __pure__(x: T.Any) -> T.Any:  #258 (line in Coconut source)
        return Queued(const(Right(x)))  #258 (line in Coconut source)


    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_0]) -> Queued[_coconut_typevar_B_0]:  #260 (line in Coconut source)
        return Queued(_coconut_base_compose(self.func, (_coconut_partial(fmap, func), 0, False)))  #260 (line in Coconut source)


    def __bind__(  #262 (line in Coconut source)
        self, func: _coconut.typing.Callable[[_coconut_typevar_A_7],  #263 (line in Coconut source)
        Queued[_coconut_typevar_B_1]]) -> Queued[_coconut_typevar_B_1]:  #262 (line in Coconut source)
        return Queued(  #262 (line in Coconut source)
            T.cast(T.Any, _coconut_partial(self._then, func)))  #263 (line in Coconut source)


    @_coconut_tco  #266 (line in Coconut source)
    def _then(  #266 (line in Coconut source)
        self,  #267 (line in Coconut source)
        func: T.Any,  #268 (line in Coconut source)
        replies: _coconut.typing.Sequence[Reply]  #269 (line in Coconut source)
        ) -> T.Any:  #270 (line in Coconut source)
        return _coconut_tail_call_of(self.func(replies).__bind__)(  #270 (line in Coconut source)
            lambda x: ((asTypeOf)(func(x), self)).func(replies))  #271 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #266 (line in Coconut source)

__all__ = [  #275 (line in Coconut source)
    "RedisEnv",  #276 (line in Coconut source)
    "NonClusteredEnv",  #277 (line in Coconut source)
    "ClusteredEnv",  #278 (line in Coconut source)
    "Redis",  #279 (line in Coconut source)
    "unRedis",  #280 (line in Coconut source)
    "reRedis",  #281 (line in Coconut source)
    "liftRedis",  #282 (line in Coconut source)
    "Returning",  #283 (line in Coconut source)
    "sendRequest",  #284 (line in Coconut source)
    "send",  #285 (line in Coconut source)
    "recv",  #286 (line in Coconut source)
    "runRedisInternal",  #287 (line in Coconut source)
    "runRedisClusteredInternal",  #288 (line in Coconut source)
    "Queued"]  #289 (line in Coconut source)
