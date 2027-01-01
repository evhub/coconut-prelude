#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x38b7c826

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Database/Redis/Transactions.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Transactions: running several commands as one, without anything
from other clients in between.

    @do
    async def both() -> RedisTx[Queued[(Maybe[bytes]; Maybe[bytes])]]:
        hello = await queued(get("hello"))
        world = await queued(get("world"))
        return pure(liftA2((,), hello, world))

    await multiExec(both())  # TxSuccess((Just(b"..."), Just(b"...")))

Between multiExec's MULTI and EXEC, the server only takes notes, so that a
command's result is a Queued, which can't be looked at yet.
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



if TYPE_CHECKING:  #17 (line in Coconut source)
    import typing as T  #17 (line in Coconut source)
else:  #17 (line in Coconut source)
    try:  #17 (line in Coconut source)
        T = _coconut.typing  #17 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #17 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #17 (line in Coconut source)

from prelude.base.classes import fmap  #19 (line in Coconut source)
from prelude.base.classes import liftIO  #19 (line in Coconut source)
from prelude.base.do_notation import do  #20 (line in Coconut source)
from prelude.base.show import show  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Nothing  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.Control.Monad.Catch import onException  #23 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #24 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Database.Redis.Core import Queued  #26 (line in Coconut source)
from prelude.Database.Redis.Core import Redis  #26 (line in Coconut source)
from prelude.Database.Redis.Core import reRedis  #26 (line in Coconut source)
from prelude.Database.Redis.Core import sendRequest  #26 (line in Coconut source)
from prelude.Database.Redis.Core import unRedis  #26 (line in Coconut source)
from prelude.Database.Redis.Protocol import MultiBulk  #27 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #27 (line in Coconut source)
from prelude.Database.Redis.Types import ByteString  #28 (line in Coconut source)
from prelude.Database.Redis.Types import Status  #28 (line in Coconut source)

#: newtype RedisTx a -- a Redis action whose commands are part of a transaction
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #31 (line in Coconut source)
if TYPE_CHECKING:  #31 (line in Coconut source)
    RedisTx = _coconut.TypeAliasType("RedisTx", 'Redis[_coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    RedisTx = _coconut_type_alias('RedisTx', 'Redis[_coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #31 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #34 (line in Coconut source)
class _coconut_union_TxResult(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_1]):  #34 (line in Coconut source)
    """
    data TxResult a = TxSuccess a | TxAborted | TxError String
    -- the result of a transaction: what its Queued value is, or TxAborted if
    --  a key that was being watched was changed, or the first error
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    if TYPE_CHECKING:  #34 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_TxResult[_coconut.typing.Any]], ...]]'  #34 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TxResult[_coconut.typing.Any]]]'  #34 (line in Coconut source)
    else:  #34 (line in Coconut source)
        _coconut_union_variants = ('TxSuccess', 'TxAborted', 'TxError')  #34 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_TxResult = _coconut.class_named(_coconut_py_str('TxResult'))(_coconut_union_TxResult)  #34 (line in Coconut source)
if TYPE_CHECKING:  #40 (line in Coconut source)
    class _coconut_data_fields_TxSuccess(_coconut.typing.Tuple['_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #40 (line in Coconut source)
        __match_args__ = ('result',)  #40 (line in Coconut source)
        def __new__(cls, result: '_coconut_typevar_A_1'):  #40 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #40 (line in Coconut source)
        @_coconut.property  #40 (line in Coconut source)
        def result(self) -> '_coconut_typevar_A_1':  #40 (line in Coconut source)
            raise _coconut.NotImplementedError()  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    class _coconut_data_fields_TxSuccess(_coconut.NamedTuple("TxSuccess", [("result", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #40 (line in Coconut source)
        __slots__ = ()  #40 (line in Coconut source)
class TxSuccess(_coconut_union_TxResult[_coconut_typevar_A_1], _coconut_data_fields_TxSuccess[_coconut_typevar_A_1], _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('result',)  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        result: _coconut_typevar_A_1  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result,) = _coconut.data_field_getters(1)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result',))  #40 (line in Coconut source)
class TxAborted(_coconut_union_TxResult[_coconut_typevar_A_1], _coconut.collections.namedtuple("TxAborted", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    class _coconut_data_fields_TxError(_coconut.typing.Tuple['str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __match_args__ = ('message',)  #42 (line in Coconut source)
        def __new__(cls, message: 'str') -> 'TxError[_coconut.typing.Any]':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
        @_coconut.property  #42 (line in Coconut source)
        def message(self) -> 'str':  #42 (line in Coconut source)
            raise _coconut.NotImplementedError()  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    class _coconut_data_fields_TxError(_coconut.NamedTuple("TxError", [("message", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #42 (line in Coconut source)
        __slots__ = ()  #42 (line in Coconut source)
class TxError(_coconut_union_TxResult[_coconut_typevar_A_1], _coconut_data_fields_TxError[_coconut_typevar_A_1], _coconut.union_variant):  #42 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    _coconut_is_data = True  #42 (line in Coconut source)
    __match_args__ = ('message',)  #42 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #42 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #42 (line in Coconut source)
    def __eq__(self, other):  #42 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #42 (line in Coconut source)
    def __hash__(self):  #42 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #42 (line in Coconut source)
    if not TYPE_CHECKING:  #42 (line in Coconut source)
        message: str  #42 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #42 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #42 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #42 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #42 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #42 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #42 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #42 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #42 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #42 (line in Coconut source)


if TYPE_CHECKING:  #34 (line in Coconut source)
    TxResult: _coconut.typing.TypeAlias = _coconut.typing.Union[TxSuccess[_coconut_typevar_A_1], TxAborted[_coconut_typevar_A_1], TxError[_coconut_typevar_A_1]]  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    _coconut_union_TxResult.__union_variants__ = (TxSuccess, TxAborted, TxError)  #34 (line in Coconut source)
    _coconut_union_TxResult.__union__ = _coconut_union_TxResult  #34 (line in Coconut source)
    TxResult = _coconut_union_TxResult  #34 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #45 (line in Coconut source)

def queued(command: Redis[Either[Reply, _coconut_typevar_A_2]]) -> RedisTx[Queued[_coconut_typevar_A_2]]:  #45 (line in Coconut source)
    """
    A command in a transaction. This only has a purpose for the type checker,
    which thinks that commands give what they do outside of one.
    """  #49 (line in Coconut source)
    return T.cast(T.Any, command)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queued)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def watch(keys: _coconut.typing.Sequence[ByteString]) -> Redis[Either[Reply, Status]]:  #53 (line in Coconut source)
    """
    watch :: [ByteString] -> Redis (Either Reply Status)
    -- if any of these keys is changed by someone before the next transaction,
    --  it's aborted
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(sendRequest)(Status, ["WATCH", *keys])  #59 (line in Coconut source)


#: unwatch :: Redis (Either Reply Status) -- forget about all watched keys
if not TYPE_CHECKING: _coconut_lazy_annotate_def(watch)  #53 (line in Coconut source)


unwatch: Redis[Either[Reply, Status]] = sendRequest(Status, ["UNWATCH",])  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #67 (line in Coconut source)

@do  #66 (line in Coconut source)
@_coconut_lazy_annotated  #67 (line in Coconut source)
async def multiExec(tx: RedisTx[Queued[_coconut_typevar_A_3]]) -> Redis[TxResult[_coconut_typevar_A_3]]:  #67 (line in Coconut source)
    """
    multiExec :: RedisTx (Queued a) -> Redis (TxResult a)
    -- runs commands inside a transaction
    """  #71 (line in Coconut source)
    await sendRequest(Status, ["MULTI",])  #72 (line in Coconut source)
    number = await liftIO(newIORef(0))  #73 (line in Coconut source)
    result = await (  #74 (line in Coconut source)
        (onException)(  #76 (line in Coconut source)
        reRedis(local(_coconut.operator.methodcaller("with_queued", number), unRedis(tx))),  #75 (line in Coconut source)
        sendRequest(Status, ["DISCARD",])))  #76 (line in Coconut source)
    return (fmap)(  #78 (line in Coconut source)
        _coconut_base_compose(_coconut_partial(either, ident, ident), (_coconut_partial(_finished, result), 0, False)),  #79 (line in Coconut source)
        sendRequest(Reply, ["EXEC",]))  #78 (line in Coconut source)



if TYPE_CHECKING:  #83 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def _finished(result: Queued[_coconut_typevar_A_4], reply: Reply) -> TxResult[_coconut_typevar_A_4]:  #83 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #88 (line in Coconut source)
        if _coconut.isinstance(reply, MultiBulk) and _coconut.bool():  #85 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(reply))[0]  #85 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Just)  #85 (line in Coconut source)
            replies = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_item_0))[0]  #85 (line in Coconut source)
            return either(  #85 (line in Coconut source)
                _coconut_base_compose(show, (TxError, 0, False)), TxSuccess, result.func(replies))  #86 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #88 (line in Coconut source)
        if _coconut.isinstance(reply, MultiBulk) and _coconut.bool():  #88 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(MultiBulk)(reply))[0]  #88 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #88 (line in Coconut source)
            return TxAborted()  #88 (line in Coconut source)
        # (such as for a command that has the wrong number of arguments)
        _coconut_case_reply_0 = _coconut_sentinel  #90 (line in Coconut source)
        return TxError(show(_coconut_case_reply_0))  #90 (line in Coconut source)


else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 result, reply', {"reply": 'Reply'})  #83 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #83 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        if not TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_sentinel  #83 (line in Coconut source)
        if not _coconut_match_check_0:  #85 (line in Coconut source)
            if not TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk))) if _coconut_match_args_len == 2 else False  #85 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #85 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("result" not in _coconut_match_kwargs):  #85 (line in Coconut source)
                    _coconut_match_set_name_result = _coconut_match_args[0]  #85 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #85 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_1, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk))):  #85 (line in Coconut source)
                        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_1, MultiBulk, 'MultiBulk', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                        if _coconut_match_temp_0 is not None:  #85 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_0[0]  #85 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #85 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #85 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #85 (line in Coconut source)
                                    _coconut_match_set_name_replies = _coconut_match_temp_3[0]  #85 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                                        _coconut_match_check_0 = True  #85 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #85 (line in Coconut source)
                                    _coconut_match_check_0 = None  #85 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #85 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #85 (line in Coconut source)
                            _coconut_match_check_0 = None  #85 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, MultiBulk, 'MultiBulk', 1, ())  #85 (line in Coconut source)
                if _coconut_match_check_0:  #85 (line in Coconut source)
                    result = _coconut_match_set_name_result  #85 (line in Coconut source)
                    replies = _coconut_match_set_name_replies  #85 (line in Coconut source)

                    return _coconut_tail_call_of(either)(_coconut_base_compose(  #85 (line in Coconut source)
                        show, (TxError, 0, False)), TxSuccess, result.func(replies))  #86 (line in Coconut source)

        if not _coconut_match_check_0:  #88 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #88 (line in Coconut source)
                if _coconut_match_args_len == 2:  #88 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #88 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, MultiBulk if TYPE_CHECKING or _coconut_type(MultiBulk) is _coconut_type else _coconut_checkable(MultiBulk))):  #88 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, MultiBulk, 'MultiBulk', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #88 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #88 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[0]  #88 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #88 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #88 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #88 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #88 (line in Coconut source)
                                        _coconut_match_check_0 = True  #88 (line in Coconut source)
                                elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #88 (line in Coconut source)
                                    _coconut_match_check_0 = None  #88 (line in Coconut source)
                                    _coconut_match_left_out_0 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #88 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #88 (line in Coconut source)
                            _coconut_match_check_0 = None  #88 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, MultiBulk, 'MultiBulk', 1, ())  #88 (line in Coconut source)
                if _coconut_match_check_0:  #88 (line in Coconut source)

                    return TxAborted()  #88 (line in Coconut source)


        if not _coconut_match_check_0:  #90 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("reply" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("reply")  #90 (line in Coconut source)
                _coconut_match_set_name_reply = _coconut_match_temp_8  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_0 = True  #90 (line in Coconut source)
            if _coconut_match_check_0:  #90 (line in Coconut source)
                reply = _coconut_match_set_name_reply  #90 (line in Coconut source)

                return TxError(show(reply))  #90 (line in Coconut source)



        if not _coconut_match_check_0:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #83 (line in Coconut source)




__all__ = [  #93 (line in Coconut source)
    "RedisTx",  #94 (line in Coconut source)
    "TxResult",  #95 (line in Coconut source)
    "TxSuccess",  #96 (line in Coconut source)
    "TxAborted",  #97 (line in Coconut source)
    "TxError",  #98 (line in Coconut source)
    "Queued",  #99 (line in Coconut source)
    "queued",  #100 (line in Coconut source)
    "watch",  #101 (line in Coconut source)
    "unwatch", "multiExec"]  #102 (line in Coconut source)
