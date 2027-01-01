#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9673a1c8

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/IP/RouteTable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IP.RouteTable (the iproute package): maps from ranges of addresses, in
which looking up a range (or an address, as a range of one) finds the longest
that has all of it, as routing does.

    from prelude.Data.IP import IPv4, IPv6, AddrRange
    from prelude.Data.IP.RouteTable import fromList, lookup

    \\range = read$(?, AddrRange[IPv4])
    table = fromList([(range("10.0.0.0/8"), "office"), (range("10.1.0.0/16"), "lab")])
    lookup(range("10.1.2.3"), table) == Just("lab")
    lookup(range("10.2.2.3"), table) == Just("office")
    lookup(range("127.0.0.1"), table) == nothing

A table is a tree by the bits of its keys, so what this takes depends only on
how long an address is. The keys of a table are all of one kind: IPv4 or IPv6.

Import this qualified: its names are those that maps have.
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



if TYPE_CHECKING:  #21 (line in Coconut source)
    import typing as T  #21 (line in Coconut source)
else:  #21 (line in Coconut source)
    try:  #21 (line in Coconut source)
        T = _coconut.typing  #21 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #21 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #21 (line in Coconut source)

from prelude.base.deriving import Foldable  #23 (line in Coconut source)
from prelude.base.deriving import Functor  #23 (line in Coconut source)
from prelude.base.deriving import Traversable  #23 (line in Coconut source)
from prelude.base.deriving import deriving  #23 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Nothing  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import maybe  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Data.IP import AddrRange  #25 (line in Coconut source)
from prelude.Data.IP import IP  #25 (line in Coconut source)
from prelude.Data.IP import addrBits  #25 (line in Coconut source)
from prelude.Data.IP import makeAddrRange  #25 (line in Coconut source)
from prelude.Data.IP import _coconut_op_U3e_U2e_U3e  #25 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", bound='IP', infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #51 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    class _coconut_type_first_IPRTable(_coconut.type_first['IPRTable']): pass  # pyright: ignore[reportMissingTypeArgument]  #35 (line in Coconut source)
@deriving(Functor, Foldable, Traversable)  #34 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('IPRTable'))  #35 (line in Coconut source)
class _coconut_union_IPRTable(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #35 (line in Coconut source)
    """
    data IPRTable k a
    -- with Haskell's constructors: a node's subtrees are those of the keys whose next
    --  bit is a zero, and those whose next bit is a one
    """  #40 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    if TYPE_CHECKING:  #35 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_IPRTable[_coconut.typing.Any, _coconut.typing.Any]], ...]]'  #35 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_IPRTable[_coconut.typing.Any, _coconut.typing.Any]]]'  #35 (line in Coconut source)
    else:  #35 (line in Coconut source)
        _coconut_union_variants = ('Nil', 'Node')  #35 (line in Coconut source)

    @_coconut_tco  #51 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[Nil[_coconut_typevar_K_0, _coconut_typevar_A_0], Node[_coconut_typevar_K_0, _coconut_typevar_A_0]], other: IPRTable[_coconut_typevar_K_0, _coconut_typevar_B_0]) -> IPRTable[_coconut_typevar_K_0, _coconut.Union[_coconut_typevar_A_0, _coconut_typevar_B_0]]:  # pyright: ignore[reportGeneralTypeIssues]  #51 (line in Coconut source)
        return _coconut_tail_call_of(foldlWithKey)(lambda table, k, v: insert(k, v, table), self, other)  #52 (line in Coconut source)


    def __mempty__(self: _coconut.typing.Union[Nil[_coconut_typevar_K_0, _coconut_typevar_A_0], Node[_coconut_typevar_K_0, _coconut_typevar_A_0]]) -> IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]:  # pyright: ignore[reportGeneralTypeIssues]  #54 (line in Coconut source)
        return empty  #54 (line in Coconut source)


    #: empty :: Routable k => IPRTable k a

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)
class Nil(_coconut_union_IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.collections.namedtuple("Nil", ()), _coconut.union_variant):  #41 (line in Coconut source)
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


if TYPE_CHECKING:  #43 (line in Coconut source)
    class _coconut_data_tuple_Node(_coconut.typing.Tuple['AddrRange[_coconut_typevar_K_0]', 'Maybe[_coconut_typevar_A_0]', 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]', 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        pass  #43 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut_type_first_IPRTable, _coconut_data_tuple_Node[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __match_args__ = ('key', 'val', 'zeros', 'ones')  #43 (line in Coconut source)
        def __new__(cls,  #43 (line in Coconut source)
            key: 'AddrRange[_coconut_typevar_K_0]',  #44 (line in Coconut source)
            val: 'Maybe[_coconut_typevar_A_0]',  #45 (line in Coconut source)
            zeros: 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]',  #46 (line in Coconut source)
            ones: 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]'):  #47 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def key(self) -> 'AddrRange[_coconut_typevar_K_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def val(self) -> 'Maybe[_coconut_typevar_A_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def zeros(self) -> 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
        @_coconut.property  #43 (line in Coconut source)
        def ones(self) -> 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]':  #43 (line in Coconut source)
            raise _coconut.NotImplementedError()  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    class _coconut_data_fields_Node(_coconut.NamedTuple("Node", [("key", 'AddrRange[_coconut_typevar_K_0]'), ("val", 'Maybe[_coconut_typevar_A_0]'), ("zeros", 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]'), ("ones", 'IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_A_0]):  #43 (line in Coconut source)
        __slots__ = ()  #43 (line in Coconut source)
class Node(_coconut_union_IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut_data_fields_Node[_coconut_typevar_K_0, _coconut_typevar_A_0], _coconut.union_variant):  #43 (line in Coconut source)
    __slots__ = ()  #43 (line in Coconut source)
    _coconut_is_data = True  #43 (line in Coconut source)
    __match_args__ = ('key', 'val', 'zeros', 'ones')  #43 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #43 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #43 (line in Coconut source)
    def __eq__(self, other):  #43 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #43 (line in Coconut source)
    def __hash__(self):  #43 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #43 (line in Coconut source)
    if not TYPE_CHECKING:  #43 (line in Coconut source)
        key: AddrRange[_coconut_typevar_K_0]  #43 (line in Coconut source)
        val: Maybe[_coconut_typevar_A_0]  #43 (line in Coconut source)
        zeros: IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]  #43 (line in Coconut source)
        ones: IPRTable[_coconut_typevar_K_0, _coconut_typevar_A_0]  #43 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #43 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #43 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #43 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #43 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #43 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #43 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, val, zeros, ones,) = _coconut.data_field_getters(4)  #43 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #43 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'val', 'zeros', 'ones'))  #43 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    _coconut_never_type_IPRTable: _coconut.typing.TypeAlias = _coconut.Annotated[_coconut.typing.NoReturn, _coconut.type_first['_coconut.typing.Tuple[_coconut_data_tuple_Node[_coconut.typing.Any, _coconut.typing.Any]]']]  # pyright: ignore[reportMissingTypeArgument]  #35 (line in Coconut source)
    IPRTable: _coconut.typing.TypeAlias = _coconut.typing.Union[_coconut_never_type_IPRTable, Nil[_coconut_typevar_K_0, _coconut_typevar_A_0], Node[_coconut_typevar_K_0, _coconut_typevar_A_0]]  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    _coconut_union_IPRTable.__union_variants__ = (Nil, Node)  #35 (line in Coconut source)
    _coconut_union_IPRTable.__union__ = _coconut_union_IPRTable  #35 (line in Coconut source)
    IPRTable = _coconut_union_IPRTable  #35 (line in Coconut source)

empty: IPRTable[T.Any, T.Any] = Nil()  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


def _is_left(k: AddrRange[T.Any], parent: AddrRange[T.Any]) -> bool:  #61 (line in Coconut source)
    """Whether the first bit that comes after the parent's range is a zero."""  #62 (line in Coconut source)
    return k.addr.word >> addrBits(k.addr) - 1 - parent.mlen & 1 == 0  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_left)  #61 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    _coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", bound='IP', infer_variance=True)  #66 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #66 (line in Coconut source)
    _coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def insert(k: AddrRange[_coconut_typevar_K_1], val: _coconut_typevar_B_1, table: IPRTable[_coconut_typevar_K_1, _coconut_typevar_A_1]) -> IPRTable[_coconut_typevar_K_1, _coconut.Union[_coconut_typevar_A_1, _coconut_typevar_B_1]]:  #66 (line in Coconut source)
        """
    insert :: Routable k => AddrRange k -> a -> IPRTable k a -> IPRTable k a
    -- replaces what the range had, if it was there; an error if its length isn't
    --  one that a mask can have
    """  #66 (line in Coconut source)

        if not 0 <= k.mlen <= addrBits(k.addr):  #73 (line in Coconut source)
            return error(  #73 (line in Coconut source)
                f"Data.IP.RouteTable.insert: mask length out of range: {k.mlen}")  #74 (line in Coconut source)
        _coconut_case_k_0 = _coconut_sentinel  #76 (line in Coconut source)
        return _insert(makeAddrRange(_coconut_case_k_0.addr, _coconut_case_k_0.mlen), val, table)  #76 (line in Coconut source)


else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 k, val, table')  #66 (line in Coconut source)
    def insert(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """
    insert :: Routable k => AddrRange k -> a -> IPRTable k a -> IPRTable k a
    -- replaces what the range had, if it was there; an error if its length isn't
    --  one that a mask can have
    """  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #66 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs):  #73 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                k = _coconut_match_set_name_k  #73 (line in Coconut source)
                if not 0 <= k.mlen <= addrBits(k.addr):  #73 (line in Coconut source)

                    return _coconut_tail_call_of(error)(  #73 (line in Coconut source)
                        f"Data.IP.RouteTable.insert: mask length out of range: {k.mlen}")  #74 (line in Coconut source)
                else:  #73 (line in Coconut source)
                    _coconut_match_check_0 = False  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("val" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("val")  #76 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #76 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0  #76 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_temp_1  #76 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_2  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                k = _coconut_match_set_name_k  #76 (line in Coconut source)
                val = _coconut_match_set_name_val  #76 (line in Coconut source)
                table = _coconut_match_set_name_table  #76 (line in Coconut source)

                return _coconut_tail_call_of(_insert)(makeAddrRange(k.addr, k.mlen), val, table)  #76 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def insert[K <: IP, A, B]', _coconut_match_args, _coconut_match_kwargs)  #66 (line in Coconut source)




if TYPE_CHECKING:  #79 (line in Coconut source)
    def _insert(k: AddrRange[T.Any], val: T.Any, table: IPRTable[T.Any, T.Any]) -> IPRTable[T.Any, T.Any]:  #79 (line in Coconut source)
        """insert, for a range without any bits after its mask."""  #79 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #79 (line in Coconut source)
            if _coconut.isinstance(table, Nil) or _coconut.isinstance(table, Node):  #79 (line in Coconut source)
                pass  #79 (line in Coconut source)
            else:  #79 (line in Coconut source)
                _coconut.match_must_be_total(table)  #79 (line in Coconut source)
        if _coconut.isinstance(table, Nil):  #86 (line in Coconut source)
            return Node(k, Just(val), empty, empty)  #86 (line in Coconut source)
        _coconut_case_item_0 = table  #87 (line in Coconut source)
        if _coconut.bool():  #87 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Node)  #87 (line in Coconut source)
            _coconut_case_val_0 = val  #87 (line in Coconut source)
            _coconut_case_key_0 = _coconut_case_item_0.key  #87 (line in Coconut source)
            _coconut_case_zeros_0 = _coconut_case_item_0.zeros  #87 (line in Coconut source)
            _coconut_case_ones_0 = _coconut_case_item_0.ones  #87 (line in Coconut source)
            if k == _coconut_case_key_0:  #87 (line in Coconut source)
                return Node(k, Just(_coconut_case_val_0), _coconut_case_zeros_0, _coconut_case_ones_0)  #87 (line in Coconut source)
        _coconut_case_item_1 = table  #88 (line in Coconut source)
        if _coconut.bool():  #89 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Node)  #89 (line in Coconut source)
            _coconut_case_val_1 = val  #89 (line in Coconut source)
            _coconut_case_key_1 = _coconut_case_item_1.key  #89 (line in Coconut source)
            old = _coconut_case_item_1.val  #89 (line in Coconut source)
            _coconut_case_zeros_1 = _coconut_case_item_1.zeros  #89 (line in Coconut source)
            _coconut_case_ones_1 = _coconut_case_item_1.ones  #89 (line in Coconut source)
            if (_coconut_op_U3e_U2e_U3e)(_coconut_case_key_1, k):  #89 (line in Coconut source)
                return (Node(_coconut_case_key_1, old, _insert(k, _coconut_case_val_1, _coconut_case_zeros_1), _coconut_case_ones_1) if  #89 (line in Coconut source)
                    (_is_left)(k, _coconut_case_key_1)  #90 (line in Coconut source)
                    else Node(_coconut_case_key_1, old, _coconut_case_zeros_1, _insert(k, _coconut_case_val_1, _coconut_case_ones_1)))  #91 (line in Coconut source)
        _coconut_case_item_2 = table  #93 (line in Coconut source)
        if _coconut.bool():  #94 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, Node)  #94 (line in Coconut source)
            _coconut_case_val_2 = val  #94 (line in Coconut source)
            _coconut_case_key_2 = _coconut_case_item_2.key  #94 (line in Coconut source)
            _coconut_case_table_0 = _coconut_case_item_2  #94 (line in Coconut source)
            if (_coconut_op_U3e_U2e_U3e)(k, _coconut_case_key_2):  #94 (line in Coconut source)
                return (Node(k, Just(_coconut_case_val_2), _coconut_case_table_0, empty)  #94 (line in Coconut source)
                    if (_is_left)(_coconut_case_key_2, k)  #95 (line in Coconut source)
                    else Node(k, Just(_coconut_case_val_2), empty, _coconut_case_table_0))  #96 (line in Coconut source)
        if _coconut.isinstance(table, Node):  #98 (line in Coconut source)
            _coconut_case_key_3 = table.key  #98 (line in Coconut source)
            _coconut_case_table_1 = table  #98 (line in Coconut source)
            both = _common(k, _coconut_case_key_3)  #99 (line in Coconut source)
            new = Node(k, Just(val), empty, empty)  #100 (line in Coconut source)
            return (  #101 (line in Coconut source)
                Node(both, nothing, new, _coconut_case_table_1) if  #102 (line in Coconut source)
                (_is_left)(k, both)  #103 (line in Coconut source)
                else Node(both, nothing, _coconut_case_table_1, new))  #104 (line in Coconut source)


        raise _coconut.NotImplementedError  #79 (line in Coconut source)
else:  #79 (line in Coconut source)
    @_coconut_match_params('0 k, val, table', {"k": 'AddrRange[T.Any]', "val": 'T.Any', "table": 'IPRTable[T.Any, T.Any]', "return": 'IPRTable[T.Any, T.Any]'})  #79 (line in Coconut source)
    def _insert(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #79 (line in Coconut source)
        """insert, for a range without any bits after its mask."""  #79 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #79 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #79 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #79 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #79 (line in Coconut source)
        if not _coconut_match_check_1:  #86 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("val" not in _coconut_match_kwargs):  #86 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #86 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_args[1]  #86 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #86 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nil):  #86 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, Nil, 'Nil', 0)  #86 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #86 (line in Coconut source)
                        if not _coconut_match_kwargs:  #86 (line in Coconut source)
                            _coconut_match_check_1 = True  #86 (line in Coconut source)
            if _coconut_match_check_1:  #86 (line in Coconut source)
                k = _coconut_match_set_name_k  #86 (line in Coconut source)
                val = _coconut_match_set_name_val  #86 (line in Coconut source)

                return Node(k, Just(val), empty, empty)  #86 (line in Coconut source)

        if not _coconut_match_check_1:  #87 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("val" not in _coconut_match_kwargs):  #87 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #87 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_args[1]  #87 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[2]  #87 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Node):  #87 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, Node, 'Node', 4)  #87 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #87 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_6[0]  #87 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_6[2]  #87 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_6[3]  #87 (line in Coconut source)
                        if not _coconut_match_kwargs:  #87 (line in Coconut source)
                            _coconut_match_check_1 = True  #87 (line in Coconut source)
            if _coconut_match_check_1:  #87 (line in Coconut source)
                k = _coconut_match_set_name_k  #87 (line in Coconut source)
                val = _coconut_match_set_name_val  #87 (line in Coconut source)
                key = _coconut_match_set_name_key  #87 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #87 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #87 (line in Coconut source)
                if k == key:  #87 (line in Coconut source)

                    return Node(k, Just(val), zeros, ones)  #87 (line in Coconut source)
                else:  #87 (line in Coconut source)
                    _coconut_match_check_1 = False  #87 (line in Coconut source)

        if not _coconut_match_check_1:  #88 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("val" not in _coconut_match_kwargs):  #88 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #88 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_args[1]  #88 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2]  #88 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Node):  #88 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, Node, 'Node', 4)  #88 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #88 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_8[0]  #88 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_8[1]  #88 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_8[2]  #88 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_8[3]  #88 (line in Coconut source)
                        if not _coconut_match_kwargs:  #88 (line in Coconut source)
                            _coconut_match_check_1 = True  #88 (line in Coconut source)
            if _coconut_match_check_1:  #88 (line in Coconut source)
                k = _coconut_match_set_name_k  #88 (line in Coconut source)
                val = _coconut_match_set_name_val  #88 (line in Coconut source)
                key = _coconut_match_set_name_key  #88 (line in Coconut source)
                old = _coconut_match_set_name_old  #88 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #88 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #88 (line in Coconut source)
                if (_coconut_op_U3e_U2e_U3e)(key, k):  #89 (line in Coconut source)

                    return (Node(key, old, _insert(k, val, zeros), ones)  #89 (line in Coconut source)
                        if (_is_left)(k, key)  #90 (line in Coconut source)
                        else Node(key, old, zeros, _insert(k, val, ones)))  #91 (line in Coconut source)
                else:  #89 (line in Coconut source)
                    _coconut_match_check_1 = False  #88 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("val" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #93 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("val")  #93 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Node):  #93 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_9  #93 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_match_temp_10  #93 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_temp_11  #93 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_data_fields(_coconut_match_temp_11, Node, 'Node', 4)  #93 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #93 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_12[0]  #93 (line in Coconut source)
                        if not _coconut_match_kwargs:  #93 (line in Coconut source)
                            _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                k = _coconut_match_set_name_k  #93 (line in Coconut source)
                val = _coconut_match_set_name_val  #93 (line in Coconut source)
                table = _coconut_match_set_name_table  #93 (line in Coconut source)
                key = _coconut_match_set_name_key  #93 (line in Coconut source)
                if (_coconut_op_U3e_U2e_U3e)(k, key):  #94 (line in Coconut source)

                    return (Node(k, Just(val), table, empty)  #94 (line in Coconut source)
                        if (_is_left)(key, k)  #95 (line in Coconut source)
                        else Node(k, Just(val), empty, table))  #96 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_1 = False  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("val" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("table" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #98 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("val")  #98 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("table")  #98 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Node):  #98 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_13  #98 (line in Coconut source)
                    _coconut_match_set_name_val = _coconut_match_temp_14  #98 (line in Coconut source)
                    _coconut_match_set_name_table = _coconut_match_temp_15  #98 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_data_fields(_coconut_match_temp_15, Node, 'Node', 4)  #98 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #98 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_16[0]  #98 (line in Coconut source)
                        if not _coconut_match_kwargs:  #98 (line in Coconut source)
                            _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                k = _coconut_match_set_name_k  #98 (line in Coconut source)
                val = _coconut_match_set_name_val  #98 (line in Coconut source)
                table = _coconut_match_set_name_table  #98 (line in Coconut source)
                key = _coconut_match_set_name_key  #98 (line in Coconut source)

                both = _common(k, key)  #99 (line in Coconut source)
                new = Node(k, Just(val), empty, empty)  #100 (line in Coconut source)
                return (Node(both, nothing, new, table)  #102 (line in Coconut source)
                    if (_is_left)(k, both)  #103 (line in Coconut source)
                    else Node(both, nothing, table, new))  #104 (line in Coconut source)



        if _coconut_match_check_1 is False:  #79 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _insert', _coconut_match_args, _coconut_match_kwargs)  #79 (line in Coconut source)




_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def _common(x: AddrRange[_coconut_typevar_K_2], y: AddrRange[_coconut_typevar_K_2]) -> AddrRange[_coconut_typevar_K_2]:  #108 (line in Coconut source)
    """The longest range that has both."""  #109 (line in Coconut source)
    _coconut_where_first_0: T.Any = x.addr  #113 (line in Coconut source)
    _coconut_where_second_0: T.Any = y.addr  #114 (line in Coconut source)


    return _coconut_tail_call_of(makeAddrRange)(  #110 (line in Coconut source)
        _coconut_where_first_0, addrBits(_coconut_where_first_0) - (_coconut_where_first_0.word ^ _coconut_where_second_0.word).bit_length())  #111 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_common)  #108 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    _coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", bound='IP', infer_variance=True)  #117 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def delete(k: AddrRange[_coconut_typevar_K_3], table: IPRTable[_coconut_typevar_K_3, _coconut_typevar_A_2]) -> IPRTable[_coconut_typevar_K_3, _coconut_typevar_A_2]:  #117 (line in Coconut source)
        """
    delete :: Routable k => AddrRange k -> IPRTable k a -> IPRTable k a
    -- only that range, not those in it
    """  #117 (line in Coconut source)

        if _coconut.isinstance(table, Node):  #123 (line in Coconut source)
            _coconut_case_key_4 = table.key  #123 (line in Coconut source)
            _coconut_case_zeros_2 = table.zeros  #123 (line in Coconut source)
            _coconut_case_ones_2 = table.ones  #123 (line in Coconut source)
            if k == _coconut_case_key_4:  #123 (line in Coconut source)
                return _node(_coconut_case_key_4, nothing, _coconut_case_zeros_2, _coconut_case_ones_2)  #123 (line in Coconut source)
        if _coconut.isinstance(table, Node):  #124 (line in Coconut source)
            _coconut_case_key_5 = table.key  #125 (line in Coconut source)
            val = table.val  #125 (line in Coconut source)
            _coconut_case_zeros_3 = table.zeros  #125 (line in Coconut source)
            _coconut_case_ones_3 = table.ones  #125 (line in Coconut source)
            if (_coconut_op_U3e_U2e_U3e)(_coconut_case_key_5, k):  #125 (line in Coconut source)
                return (_node(_coconut_case_key_5, val, delete(k, _coconut_case_zeros_3), _coconut_case_ones_3) if  #125 (line in Coconut source)
                    (_is_left)(k, _coconut_case_key_5)  #126 (line in Coconut source)
                    else _node(_coconut_case_key_5, val, _coconut_case_zeros_3, delete(k, _coconut_case_ones_3)))  #127 (line in Coconut source)
        return table  #129 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('0 k, table')  #117 (line in Coconut source)
    def delete(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """
    delete :: Routable k => AddrRange k -> IPRTable k a -> IPRTable k a
    -- only that range, not those in it
    """  #117 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_2:  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #123 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, Node):  #123 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_data_fields(_coconut_match_temp_17, Node, 'Node', 4)  #123 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_18[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_18[2]  #123 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_18[3]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_2 = True  #123 (line in Coconut source)
            if _coconut_match_check_2:  #123 (line in Coconut source)
                k = _coconut_match_set_name_k  #123 (line in Coconut source)
                key = _coconut_match_set_name_key  #123 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #123 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #123 (line in Coconut source)
                if k == key:  #123 (line in Coconut source)

                    return _coconut_tail_call_of(_node)(key, nothing, zeros, ones)  #123 (line in Coconut source)
                else:  #123 (line in Coconut source)
                    _coconut_match_check_2 = False  #123 (line in Coconut source)

        if not _coconut_match_check_2:  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #124 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, Node):  #124 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_data_fields(_coconut_match_temp_19, Node, 'Node', 4)  #124 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_20[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_20[1]  #124 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_20[2]  #124 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_20[3]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_2 = True  #124 (line in Coconut source)
            if _coconut_match_check_2:  #124 (line in Coconut source)
                k = _coconut_match_set_name_k  #124 (line in Coconut source)
                key = _coconut_match_set_name_key  #124 (line in Coconut source)
                val = _coconut_match_set_name_val  #124 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #124 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #124 (line in Coconut source)
                if (_coconut_op_U3e_U2e_U3e)(key, k):  #126 (line in Coconut source)

                    if (_is_left)(k, key):  #126 (line in Coconut source)
                        return _coconut_tail_call_of(_node)(key, val, delete(k, zeros), ones)  #125 (line in Coconut source)
                    return _coconut_tail_call_of(_node)(key, val, zeros, delete(k, ones))  #127 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_2 = False  #124 (line in Coconut source)

        if not _coconut_match_check_2:  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("table" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("table")  #129 (line in Coconut source)
                _coconut_match_set_name_table = _coconut_match_temp_21  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_2 = True  #129 (line in Coconut source)
            if _coconut_match_check_2:  #129 (line in Coconut source)
                table = _coconut_match_set_name_table  #129 (line in Coconut source)

                return table  #129 (line in Coconut source)



        if _coconut_match_check_2 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def delete[K <: IP, A]', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




if TYPE_CHECKING:  #132 (line in Coconut source)
    def _node(key: AddrRange[T.Any], val: Maybe[T.Any], zeros: IPRTable[T.Any, T.Any], ones: IPRTable[T.Any, T.Any]) -> IPRTable[T.Any, T.Any]:  #132 (line in Coconut source)
        """A node, if one is needed."""  #132 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_item_3 = val  #140 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #140 (line in Coconut source)
        _coconut_case_item_4 = zeros  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_0)  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, Nil)  #140 (line in Coconut source)
            return ones  #140 (line in Coconut source)
        _coconut_case_item_5 = val  #141 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #141 (line in Coconut source)
        _coconut_case_item_6 = ones  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            _coconut_case_zeros_4 = _coconut_sentinel  #141 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_1)  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Nil)  #141 (line in Coconut source)
            return _coconut_case_zeros_4  #141 (line in Coconut source)
        return Node(key, val, zeros, ones)  #142 (line in Coconut source)


else:  #132 (line in Coconut source)
    @_coconut_match_params('0 key, val, zeros, ones', {"key": 'AddrRange[T.Any]', "val": 'Maybe[T.Any]', "zeros": 'IPRTable[T.Any, T.Any]', "ones": 'IPRTable[T.Any, T.Any]', "return": 'IPRTable[T.Any, T.Any]'})  #132 (line in Coconut source)
    def _node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #132 (line in Coconut source)
        """A node, if one is needed."""  #132 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #132 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #132 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #132 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #132 (line in Coconut source)
        if not TYPE_CHECKING:  #132 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_sentinel  #132 (line in Coconut source)
        if not _coconut_match_check_3:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("ones" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #140 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[2]  #140 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ones")  #140 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_23, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and (_coconut.isinstance(_coconut_match_temp_24, Nil)):  #140 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_23, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_data_fields(_coconut_match_temp_24, Nil, 'Nil', 0)  #140 (line in Coconut source)
                    _coconut_match_set_name_ones = _coconut_match_temp_25  #140 (line in Coconut source)
                    if (_coconut_match_temp_22 is not None) and (_coconut_match_temp_26 is not None):  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_3 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #140 (line in Coconut source)
                        _coconut_match_check_3 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_23, Nothing, 'Nothing', 0, ())  #140 (line in Coconut source)
            if _coconut_match_check_3:  #140 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #140 (line in Coconut source)

                return ones  #140 (line in Coconut source)

        if not _coconut_match_check_3:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("zeros" not in _coconut_match_kwargs):  #141 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #141 (line in Coconut source)
                _coconut_match_set_name_zeros = _coconut_match_args[2]  #141 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[3]  #141 (line in Coconut source)
                if ((not TYPE_CHECKING and _coconut_match_temp_22 is _coconut_match_temp_27 or _coconut.isinstance(_coconut_match_temp_27, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))) and (_coconut.isinstance(_coconut_match_temp_28, Nil)):  #141 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_22 is not _coconut_match_temp_27 else _coconut_match_temp_27  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_data_fields(_coconut_match_temp_28, Nil, 'Nil', 0)  #141 (line in Coconut source)
                    if (_coconut_match_temp_29 is not None) and (_coconut_match_temp_30 is not None):  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_3 = True  #141 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #141 (line in Coconut source)
                        _coconut_match_check_3 = None  #141 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_27, Nothing, 'Nothing', 0, ())  #141 (line in Coconut source)
            if _coconut_match_check_3:  #141 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #141 (line in Coconut source)

                return zeros  #141 (line in Coconut source)

        if not _coconut_match_check_3:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("key" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("val" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("zeros" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("ones" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("key")  #142 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("val")  #142 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("zeros")  #142 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("ones")  #142 (line in Coconut source)
                _coconut_match_set_name_key = _coconut_match_temp_31  #142 (line in Coconut source)
                _coconut_match_set_name_val = _coconut_match_temp_32  #142 (line in Coconut source)
                _coconut_match_set_name_zeros = _coconut_match_temp_33  #142 (line in Coconut source)
                _coconut_match_set_name_ones = _coconut_match_temp_34  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_3 = True  #142 (line in Coconut source)
            if _coconut_match_check_3:  #142 (line in Coconut source)
                key = _coconut_match_set_name_key  #142 (line in Coconut source)
                val = _coconut_match_set_name_val  #142 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #142 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #142 (line in Coconut source)

                return Node(key, val, zeros, ones)  #142 (line in Coconut source)



        if not _coconut_match_check_3:  #132 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _node', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_0)  #132 (line in Coconut source)




_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", bound='IP', infer_variance=True)  #145 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #145 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def lookup(k: AddrRange[_coconut_typevar_K_4], table: IPRTable[_coconut_typevar_K_4, _coconut_typevar_A_3]) -> Maybe[_coconut_typevar_A_3]:  #145 (line in Coconut source)
    """
    lookup :: Routable k => AddrRange k -> IPRTable k a -> Maybe a
    -- for the longest range that has all of that one
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(lookupKeyValue(k, table).__fmap__)(_coconut.operator.itemgetter((1)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #145 (line in Coconut source)


_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", bound='IP', infer_variance=True)  #153 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #157 (line in Coconut source)
def lookupKeyValue(  #153 (line in Coconut source)
    k: AddrRange[_coconut_typevar_K_5],  #154 (line in Coconut source)
    table: IPRTable[_coconut_typevar_K_5, _coconut_typevar_A_4]  #155 (line in Coconut source)
    ) -> Maybe[(_coconut.typing.Tuple[AddrRange[_coconut_typevar_K_5], _coconut_typevar_A_4])]:  #156 (line in Coconut source)
    """lookupKeyValue :: Routable k => AddrRange k -> IPRTable k a -> Maybe (AddrRange k, a)"""  #157 (line in Coconut source)
    if (found := lookupAll(k, table)):  #158 (line in Coconut source)
        return _coconut_tail_call_of(Just)(found[0])  #158 (line in Coconut source)
    return nothing  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupKeyValue)  #153 (line in Coconut source)


_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", bound='IP', infer_variance=True)  #161 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #161 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def lookupAll(  #161 (line in Coconut source)
    k: AddrRange[_coconut_typevar_K_6],  #162 (line in Coconut source)
    table: IPRTable[_coconut_typevar_K_6, _coconut_typevar_A_5]  #163 (line in Coconut source)
    ) -> T.List[(_coconut.typing.Tuple[AddrRange[_coconut_typevar_K_6], _coconut_typevar_A_5])]:  #164 (line in Coconut source)
    """
    lookupAll :: Routable k => AddrRange k -> IPRTable k a -> [(AddrRange k, a)]
    -- for each range that has all of that one, from the longest
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(_covering)(k, table, [])  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupAll)  #161 (line in Coconut source)


if TYPE_CHECKING:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    def _covering(k: AddrRange[T.Any], table: IPRTable[T.Any, T.Any], found: T.List[(_coconut.typing.Tuple[AddrRange[T.Any], T.Any])]) -> T.List[(_coconut.typing.Tuple[AddrRange[T.Any], T.Any])]:  #172 (line in Coconut source)
        """lookupAll, after what's been found so far."""  #172 (line in Coconut source)

        _coconut_case_item_7 = table  #179 (line in Coconut source)
        if _coconut.bool():  #179 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, Node)  #179 (line in Coconut source)
            key = _coconut_case_item_7.key  #179 (line in Coconut source)
            val = _coconut_case_item_7.val  #179 (line in Coconut source)
            zeros = _coconut_case_item_7.zeros  #179 (line in Coconut source)
            ones = _coconut_case_item_7.ones  #179 (line in Coconut source)
            if (_coconut_op_U3e_U2e_U3e)(key, k):  #179 (line in Coconut source)
                all_found = [(key, x) for x in val] + found  #180 (line in Coconut source)
                return (  #181 (line in Coconut source)
                    all_found  #182 (line in Coconut source)
                    if key == k  #183 (line in Coconut source)
                    else _covering(k, zeros if (_is_left)(k, key) else ones, all_found))  #184 (line in Coconut source)
        return found  #186 (line in Coconut source)


else:  #172 (line in Coconut source)
    @_coconut_tco  #172 (line in Coconut source)
    @_coconut_match_params('2 k, table, found', {"k": 'AddrRange[T.Any]', "table": 'IPRTable[T.Any, T.Any]', "found": 'T.List[(_coconut.typing.Tuple[AddrRange[T.Any], T.Any])]', "return": 'T.List[(_coconut.typing.Tuple[AddrRange[T.Any], T.Any])]'})  #172 (line in Coconut source)
    def _covering(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #172 (line in Coconut source)
        """lookupAll, after what's been found so far."""  #172 (line in Coconut source)
        while True:  #172 (line in Coconut source)

            _coconut_match_check_4 = False  # type: _coconut.bool  #172 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #172 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #172 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #172 (line in Coconut source)
            if not _coconut_match_check_4:  #179 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #179 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("k" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("found" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[0]  #179 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[1]  #179 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("found")  #179 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_35, Node):  #179 (line in Coconut source)
                        _coconut_match_temp_37 = _coconut_match_data_fields(_coconut_match_temp_35, Node, 'Node', 4)  #179 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_36  #179 (line in Coconut source)
                        if _coconut_match_temp_37 is not None:  #179 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_37[0]  #179 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_37[1]  #179 (line in Coconut source)
                            _coconut_match_set_name_zeros = _coconut_match_temp_37[2]  #179 (line in Coconut source)
                            _coconut_match_set_name_ones = _coconut_match_temp_37[3]  #179 (line in Coconut source)
                            if not _coconut_match_kwargs:  #179 (line in Coconut source)
                                _coconut_match_check_4 = True  #179 (line in Coconut source)
                if _coconut_match_check_4:  #179 (line in Coconut source)
                    k = _coconut_match_set_name_k  #179 (line in Coconut source)
                    key = _coconut_match_set_name_key  #179 (line in Coconut source)
                    val = _coconut_match_set_name_val  #179 (line in Coconut source)
                    zeros = _coconut_match_set_name_zeros  #179 (line in Coconut source)
                    ones = _coconut_match_set_name_ones  #179 (line in Coconut source)
                    found = _coconut_match_set_name_found  #179 (line in Coconut source)
                    if (_coconut_op_U3e_U2e_U3e)(key, k):  #179 (line in Coconut source)

                        all_found = [(key, x) for x in val] + found  #180 (line in Coconut source)
                        if key == k:  #183 (line in Coconut source)
                            return all_found  #183 (line in Coconut source)
                        try:  #184 (line in Coconut source)
                            _coconut_tre_check_0 = _covering is _coconut_recursive_func_0  #184 (line in Coconut source)
                        except _coconut.NameError:  #184 (line in Coconut source)
                            _coconut_tre_check_0 = False  #184 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #184 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (  #181 (line in Coconut source)
                                k, zeros if (_is_left)(k, key) else ones, all_found,), {}  #184 (line in Coconut source)
                            continue  #181 (line in Coconut source)
                        else:  #184 (line in Coconut source)
                            return _coconut_tail_call_of(_covering)(k, zeros if (_is_left)(k, key) else ones, all_found)  #184 (line in Coconut source)

                    else:  #179 (line in Coconut source)
                        _coconut_match_check_4 = False  #179 (line in Coconut source)

            if not _coconut_match_check_4:  #186 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("found" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("found")  #186 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_38  #186 (line in Coconut source)
                    if not _coconut_match_kwargs:  #186 (line in Coconut source)
                        _coconut_match_check_4 = True  #186 (line in Coconut source)
                if _coconut_match_check_4:  #186 (line in Coconut source)
                    found = _coconut_match_set_name_found  #186 (line in Coconut source)

                    return found  #186 (line in Coconut source)



            if _coconut_match_check_4 is False:  #172 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _covering', _coconut_match_args, _coconut_match_kwargs)  #172 (line in Coconut source)
            return None  #172 (line in Coconut source)

    _coconut_recursive_func_0 = _covering  #172 (line in Coconut source)



if TYPE_CHECKING:  #189 (line in Coconut source)
    _coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", bound='IP', infer_variance=True)  #189 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #189 (line in Coconut source)
    def findMatch(k: AddrRange[_coconut_typevar_K_7], table: IPRTable[_coconut_typevar_K_7, _coconut_typevar_A_6]) -> T.List[(_coconut.typing.Tuple[AddrRange[_coconut_typevar_K_7], _coconut_typevar_A_6])]:  #189 (line in Coconut source)
        """
    findMatch :: (Alternative m, Routable k) => AddrRange k -> IPRTable k a -> m (AddrRange k, a)
    -- the ranges that are in that one: all of them, as a list
    """  #189 (line in Coconut source)

        if _coconut.isinstance(table, Node):  #195 (line in Coconut source)
            key = table.key  #195 (line in Coconut source)
            val = table.val  #195 (line in Coconut source)
            zeros = table.zeros  #195 (line in Coconut source)
            ones = table.ones  #195 (line in Coconut source)
            if (_coconut_op_U3e_U2e_U3e)(k, key) or (_coconut_op_U3e_U2e_U3e)(key, k):  #196 (line in Coconut source)
                return (([(key, x) for x in val] if (_coconut_op_U3e_U2e_U3e)(k, key) else [])  #196 (line in Coconut source)
                    + findMatch(k, zeros)  #197 (line in Coconut source)
                    + findMatch(k, ones))  #198 (line in Coconut source)
        return []  #200 (line in Coconut source)


else:  #189 (line in Coconut source)
    @_coconut_match_params('2 k, table')  #189 (line in Coconut source)
    def findMatch(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #189 (line in Coconut source)
        """
    findMatch :: (Alternative m, Routable k) => AddrRange k -> IPRTable k a -> m (AddrRange k, a)
    -- the ranges that are in that one: all of them, as a list
    """  #189 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #189 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #189 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #189 (line in Coconut source)
        if not _coconut_match_check_5:  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("k" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, Node):  #195 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_data_fields(_coconut_match_temp_39, Node, 'Node', 4)  #195 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_40[0]  #195 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_40[1]  #195 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_40[2]  #195 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_40[3]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_5 = True  #195 (line in Coconut source)
            if _coconut_match_check_5:  #195 (line in Coconut source)
                k = _coconut_match_set_name_k  #195 (line in Coconut source)
                key = _coconut_match_set_name_key  #195 (line in Coconut source)
                val = _coconut_match_set_name_val  #195 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #195 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #195 (line in Coconut source)
                if (_coconut_op_U3e_U2e_U3e)(k, key) or (_coconut_op_U3e_U2e_U3e)(key, k):  #196 (line in Coconut source)

                    return (([(key, x) for x in val] if (_coconut_op_U3e_U2e_U3e)(k, key) else [])  #196 (line in Coconut source)
                        + findMatch(k, zeros)  #197 (line in Coconut source)
                        + findMatch(k, ones))  #198 (line in Coconut source)
                else:  #196 (line in Coconut source)
                    _coconut_match_check_5 = False  #195 (line in Coconut source)

        if not _coconut_match_check_5:  #200 (line in Coconut source)
            if _coconut_match_args_len == 2:  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_5 = True  #200 (line in Coconut source)
            if _coconut_match_check_5:  #200 (line in Coconut source)

                return []  #200 (line in Coconut source)



        if _coconut_match_check_5 is False:  #189 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def findMatch[K <: IP, A]', _coconut_match_args, _coconut_match_kwargs)  #189 (line in Coconut source)




_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", bound='IP', infer_variance=True)  #203 (line in Coconut source)
_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #203 (line in Coconut source)

def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[AddrRange[_coconut_typevar_K_8], _coconut_typevar_A_7])]) -> IPRTable[_coconut_typevar_K_8, _coconut_typevar_A_7]:  #203 (line in Coconut source)
    """fromList :: Routable k => [(AddrRange k, a)] -> IPRTable k a"""  #204 (line in Coconut source)
    return reduce(lambda table, item: insert(item[0], item[1], table), items, empty)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #203 (line in Coconut source)


_coconut_typevar_K_9 = _coconut.typing.TypeVar("_coconut_typevar_K_9", bound='IP', infer_variance=True)  #208 (line in Coconut source)
_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #208 (line in Coconut source)

def toList(table: IPRTable[_coconut_typevar_K_9, _coconut_typevar_A_8]) -> T.List[(_coconut.typing.Tuple[AddrRange[_coconut_typevar_K_9], _coconut_typevar_A_8])]:  #208 (line in Coconut source)
    """
    toList :: IPRTable k a -> [(AddrRange k, a)]
    -- sorted
    """  #212 (line in Coconut source)
    return (list)(foldrWithKey(lambda k, x, rest: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: [(k, x),], _coconut_eager_thunk(lambda: rest)))), T.cast(T.Any, []), table))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #208 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    _coconut_typevar_K_10 = _coconut.typing.TypeVar("_coconut_typevar_K_10", bound='IP', infer_variance=True)  #216 (line in Coconut source)
    _coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #216 (line in Coconut source)
    _coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    def foldlWithKey(func: _coconut.typing.Callable[[_coconut_typevar_B_2, AddrRange[_coconut_typevar_K_10], _coconut_typevar_A_9], _coconut_typevar_B_2], init: _coconut_typevar_B_2, table: IPRTable[_coconut_typevar_K_10, _coconut_typevar_A_9]) -> _coconut_typevar_B_2:  #216 (line in Coconut source)
        """foldlWithKey :: (b -> AddrRange k -> a -> b) -> b -> IPRTable k a -> b"""  #216 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #216 (line in Coconut source)
            if _coconut.isinstance(table, Nil) or _coconut.isinstance(table, Node):  #216 (line in Coconut source)
                pass  #216 (line in Coconut source)
            else:  #216 (line in Coconut source)
                _coconut.match_must_be_total(table)  #216 (line in Coconut source)
        if _coconut.isinstance(table, Nil):  #219 (line in Coconut source)
            return init  #219 (line in Coconut source)
        if _coconut.isinstance(table, Node):  #220 (line in Coconut source)
            key = table.key  #220 (line in Coconut source)
            val = table.val  #220 (line in Coconut source)
            zeros = table.zeros  #220 (line in Coconut source)
            ones = table.ones  #220 (line in Coconut source)
            here = maybe(init, _coconut_partial(func, init, key), val)  #221 (line in Coconut source)
            return foldlWithKey(func, foldlWithKey(func, here, zeros), ones)  #222 (line in Coconut source)


        raise _coconut.NotImplementedError  #216 (line in Coconut source)
else:  #216 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params('3 func, init, table')  #216 (line in Coconut source)
    def foldlWithKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """foldlWithKey :: (b -> AddrRange k -> a -> b) -> b -> IPRTable k a -> b"""  #216 (line in Coconut source)
        while True:  #216 (line in Coconut source)

            _coconut_match_check_6 = False  # type: _coconut.bool  #216 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
            if not _coconut_match_check_6:  #219 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("init" not in _coconut_match_kwargs):  #219 (line in Coconut source)
                    _coconut_match_set_name_init = _coconut_match_args[1]  #219 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_args[2]  #219 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_41, Nil):  #219 (line in Coconut source)
                        _coconut_match_temp_42 = _coconut_match_data_fields(_coconut_match_temp_41, Nil, 'Nil', 0)  #219 (line in Coconut source)
                        if _coconut_match_temp_42 is not None:  #219 (line in Coconut source)
                            if not _coconut_match_kwargs:  #219 (line in Coconut source)
                                _coconut_match_check_6 = True  #219 (line in Coconut source)
                if _coconut_match_check_6:  #219 (line in Coconut source)
                    init = _coconut_match_set_name_init  #219 (line in Coconut source)

                    return init  #219 (line in Coconut source)

            if not _coconut_match_check_6:  #220 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("init" not in _coconut_match_kwargs):  #220 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_args[0]  #220 (line in Coconut source)
                    _coconut_match_set_name_init = _coconut_match_args[1]  #220 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[2]  #220 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_43, Node):  #220 (line in Coconut source)
                        _coconut_match_temp_44 = _coconut_match_data_fields(_coconut_match_temp_43, Node, 'Node', 4)  #220 (line in Coconut source)
                        if _coconut_match_temp_44 is not None:  #220 (line in Coconut source)
                            _coconut_match_set_name_key = _coconut_match_temp_44[0]  #220 (line in Coconut source)
                            _coconut_match_set_name_val = _coconut_match_temp_44[1]  #220 (line in Coconut source)
                            _coconut_match_set_name_zeros = _coconut_match_temp_44[2]  #220 (line in Coconut source)
                            _coconut_match_set_name_ones = _coconut_match_temp_44[3]  #220 (line in Coconut source)
                            if not _coconut_match_kwargs:  #220 (line in Coconut source)
                                _coconut_match_check_6 = True  #220 (line in Coconut source)
                if _coconut_match_check_6:  #220 (line in Coconut source)
                    func = _coconut_match_set_name_func  #220 (line in Coconut source)
                    init = _coconut_match_set_name_init  #220 (line in Coconut source)
                    key = _coconut_match_set_name_key  #220 (line in Coconut source)
                    val = _coconut_match_set_name_val  #220 (line in Coconut source)
                    zeros = _coconut_match_set_name_zeros  #220 (line in Coconut source)
                    ones = _coconut_match_set_name_ones  #220 (line in Coconut source)

                    here = maybe(init, _coconut_partial(func, init, key), val)  #221 (line in Coconut source)
                    try:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = foldlWithKey is _coconut_recursive_func_1  #222 (line in Coconut source)
                    except _coconut.NameError:  #222 (line in Coconut source)
                        _coconut_tre_check_0 = False  #222 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #222 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (func, foldlWithKey(func, here, zeros), ones,), {}  #222 (line in Coconut source)
                        continue  #222 (line in Coconut source)
                    else:  #222 (line in Coconut source)
                        return _coconut_tail_call_of(foldlWithKey)(func, foldlWithKey(func, here, zeros), ones)  #222 (line in Coconut source)




            if _coconut_match_check_6 is False:  #216 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def foldlWithKey[K <: IP, A, B]', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)
            return None  #216 (line in Coconut source)

    _coconut_recursive_func_1 = foldlWithKey  #216 (line in Coconut source)



if TYPE_CHECKING:  #225 (line in Coconut source)
    _coconut_typevar_K_11 = _coconut.typing.TypeVar("_coconut_typevar_K_11", bound='IP', infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #225 (line in Coconut source)
    _coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    def foldrWithKey(func: _coconut.typing.Callable[[AddrRange[_coconut_typevar_K_11], _coconut_typevar_A_10, _coconut_typevar_B_3], _coconut_typevar_B_3], init: _coconut_typevar_B_3, table: IPRTable[_coconut_typevar_K_11, _coconut_typevar_A_10]) -> _coconut_typevar_B_3:  #225 (line in Coconut source)
        """foldrWithKey :: (AddrRange k -> a -> b -> b) -> b -> IPRTable k a -> b"""  #225 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #225 (line in Coconut source)
            if _coconut.isinstance(table, Nil) or _coconut.isinstance(table, Node):  #225 (line in Coconut source)
                pass  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                _coconut.match_must_be_total(table)  #225 (line in Coconut source)
        if _coconut.isinstance(table, Nil):  #228 (line in Coconut source)
            return init  #228 (line in Coconut source)
        if _coconut.isinstance(table, Node):  #229 (line in Coconut source)
            key = table.key  #229 (line in Coconut source)
            val = table.val  #229 (line in Coconut source)
            zeros = table.zeros  #229 (line in Coconut source)
            ones = table.ones  #229 (line in Coconut source)
            below = foldrWithKey(func, foldrWithKey(func, init, ones), zeros)  #230 (line in Coconut source)
            return maybe(below, _coconut_complex_partial(func, {0: key, 2: below}, 3, ()), val)  #231 (line in Coconut source)


        raise _coconut.NotImplementedError  #225 (line in Coconut source)
else:  #225 (line in Coconut source)
    @_coconut_tco  #225 (line in Coconut source)
    @_coconut_match_params('3 func, init, table')  #225 (line in Coconut source)
    def foldrWithKey(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
        """foldrWithKey :: (AddrRange k -> a -> b -> b) -> b -> IPRTable k a -> b"""  #225 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #225 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
        if not _coconut_match_check_7:  #228 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("init" not in _coconut_match_kwargs):  #228 (line in Coconut source)
                _coconut_match_set_name_init = _coconut_match_args[1]  #228 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[2]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, Nil):  #228 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_data_fields(_coconut_match_temp_45, Nil, 'Nil', 0)  #228 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_7 = True  #228 (line in Coconut source)
            if _coconut_match_check_7:  #228 (line in Coconut source)
                init = _coconut_match_set_name_init  #228 (line in Coconut source)

                return init  #228 (line in Coconut source)

        if not _coconut_match_check_7:  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("func" not in _coconut_match_kwargs) and ("init" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_set_name_init = _coconut_match_args[1]  #229 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, Node):  #229 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_data_fields(_coconut_match_temp_47, Node, 'Node', 4)  #229 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_key = _coconut_match_temp_48[0]  #229 (line in Coconut source)
                        _coconut_match_set_name_val = _coconut_match_temp_48[1]  #229 (line in Coconut source)
                        _coconut_match_set_name_zeros = _coconut_match_temp_48[2]  #229 (line in Coconut source)
                        _coconut_match_set_name_ones = _coconut_match_temp_48[3]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_7 = True  #229 (line in Coconut source)
            if _coconut_match_check_7:  #229 (line in Coconut source)
                func = _coconut_match_set_name_func  #229 (line in Coconut source)
                init = _coconut_match_set_name_init  #229 (line in Coconut source)
                key = _coconut_match_set_name_key  #229 (line in Coconut source)
                val = _coconut_match_set_name_val  #229 (line in Coconut source)
                zeros = _coconut_match_set_name_zeros  #229 (line in Coconut source)
                ones = _coconut_match_set_name_ones  #229 (line in Coconut source)

                below = foldrWithKey(func, foldrWithKey(func, init, ones), zeros)  #230 (line in Coconut source)
                return _coconut_tail_call_of(maybe)(below, _coconut_complex_partial(func, {0: key, 2: below}, 3, ()), val)  #231 (line in Coconut source)



        if _coconut_match_check_7 is False:  #225 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def foldrWithKey[K <: IP, A, B]', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)




__all__ = [  #234 (line in Coconut source)
    "IPRTable",  #235 (line in Coconut source)
    "Nil",  #236 (line in Coconut source)
    "Node",  #237 (line in Coconut source)
    "empty",  #238 (line in Coconut source)
    "insert",  #239 (line in Coconut source)
    "delete",  #240 (line in Coconut source)
    "lookup",  #241 (line in Coconut source)
    "lookupKeyValue",  #242 (line in Coconut source)
    "lookupAll",  #243 (line in Coconut source)
    "findMatch",  #244 (line in Coconut source)
    "fromList",  #245 (line in Coconut source)
    "toList",  #246 (line in Coconut source)
    "foldlWithKey",  #247 (line in Coconut source)
    "foldrWithKey"]  #248 (line in Coconut source)
