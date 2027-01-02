#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc24bc015

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Database/Redis/Cluster/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Database.Redis.Cluster: connections to a cluster, whose nodes each have some of
the keys. Commands go to the node that has their keys, and are sent there again
if the server says that those have moved.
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Data.IORef import IORef  #11 (line in Coconut source)
from prelude.Data.IORef import readIORef  #11 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #11 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import CommandInfo  #12 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import InfoMap  #12 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import keysForRequest  #12 (line in Coconut source)
from prelude.Database.Redis.Cluster.Command import newInfoMap  #12 (line in Coconut source)
from prelude.Database.Redis.Cluster.HashSlot import HashSlot  #15 (line in Coconut source)
from prelude.Database.Redis.Cluster.HashSlot import keyToSlot  #15 (line in Coconut source)
from prelude.Database.Redis.ConnectionContext import ConnectionLostException  #16 (line in Coconut source)
from prelude.Database.Redis.Hooks import Hooks  #17 (line in Coconut source)
from prelude.Database.Redis.Protocol import Error  #18 (line in Coconut source)
from prelude.Database.Redis.Protocol import Reply  #18 (line in Coconut source)
from prelude.Database.Redis.Protocol import SingleLine  #18 (line in Coconut source)
from prelude.Database.Redis.Types import encode  #19 (line in Coconut source)
import prelude.Database.Redis.ProtocolPipelining as _PP  #20 (line in Coconut source)

if TYPE_CHECKING:  #22 (line in Coconut source)
    Host = _coconut.TypeAliasType("Host", 'str')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    Host = _coconut_type_alias('Host', 'str', _coconut.globals())  #22 (line in Coconut source)

if TYPE_CHECKING:  #23 (line in Coconut source)
    Port = _coconut.TypeAliasType("Port", 'int')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    Port = _coconut_type_alias('Port', 'int', _coconut.globals())  #23 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    NodeID = _coconut.TypeAliasType("NodeID", 'bytes')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    NodeID = _coconut_type_alias('NodeID', 'bytes', _coconut.globals())  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    _Address = _coconut.TypeAliasType("_Address", '(_coconut.typing.Tuple[Host, Port])')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    _Address = _coconut_type_alias('_Address', '(_coconut.typing.Tuple[Host, Port])', _coconut.globals())  #25 (line in Coconut source)



class _coconut_union_NodeRole(_coconut.union_base):  #28 (line in Coconut source)
    """
    data NodeRole = Master | Slave
    """  #31 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    if TYPE_CHECKING:  #28 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Master], _coconut.typing.Type[Slave]], ...]]'  #28 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_NodeRole]]'  #28 (line in Coconut source)
    else:  #28 (line in Coconut source)
        _coconut_union_variants = ('Master', 'Slave')  #28 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_NodeRole = _coconut.class_named(_coconut_py_str('NodeRole'))(_coconut_union_NodeRole)  #28 (line in Coconut source)
class Master(_coconut_union_NodeRole, _coconut.collections.namedtuple("Master", ()), _coconut.union_variant):  #32 (line in Coconut source)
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

class Slave(_coconut_union_NodeRole, _coconut.collections.namedtuple("Slave", ()), _coconut.union_variant):  #33 (line in Coconut source)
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



if TYPE_CHECKING:  #28 (line in Coconut source)
    NodeRole: _coconut.typing.TypeAlias = Master | Slave  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    _coconut_union_NodeRole.__union_variants__ = (Master, Slave)  #28 (line in Coconut source)
    _coconut_union_NodeRole.__union__ = _coconut_union_NodeRole  #28 (line in Coconut source)
    NodeRole = _coconut_union_NodeRole  #28 (line in Coconut source)

class Node(_coconut.NamedTuple("Node", [("nodeId", 'NodeID'), ("nodeRole", 'NodeRole'), ("nodeHost", 'Host'), ("nodePort", 'Port')])):  #36 (line in Coconut source)
    """
    data Node = Node {nodeId :: NodeID, nodeRole :: NodeRole, nodeHost :: Host, nodePort :: Port}
    -- one of a cluster's servers
    """  #40 (line in Coconut source)

    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('nodeId', 'nodeRole', 'nodeHost', 'nodePort')  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        nodeId: NodeID  #36 (line in Coconut source)
        nodeRole: NodeRole  #36 (line in Coconut source)
        nodeHost: Host  #36 (line in Coconut source)
        nodePort: Port  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (nodeId, nodeRole, nodeHost, nodePort,) = _coconut.data_field_getters(4)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

    @property  #42 (line in Coconut source)
    def address(self) -> _Address:  #43 (line in Coconut source)
        return (self.nodeHost, self.nodePort)  #43 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('nodeId', 'nodeRole', 'nodeHost', 'nodePort'))  #43 (line in Coconut source)

class Shard(_coconut.NamedTuple("Shard", [("shardMaster", 'Node'), ("shardSlaves", '_coconut.typing.Sequence[Node]')])):  #46 (line in Coconut source)
    """
    data Shard = Shard {shardMaster :: MasterNode, shardSlaves :: [SlaveNode]}
    -- a master, and its replicas, which have the same keys
    """  #50 (line in Coconut source)


    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ('shardMaster', 'shardSlaves')  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        shardMaster: Node  #46 (line in Coconut source)
        shardSlaves: _coconut.typing.Sequence[Node]  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shardMaster, shardSlaves,) = _coconut.data_field_getters(2)  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shardMaster', 'shardSlaves'))  #46 (line in Coconut source)

class ShardMap(_coconut.NamedTuple("ShardMap", [("shards", 'dict[int, Shard]')])):  #53 (line in Coconut source)
    """
    newtype ShardMap = ShardMap (IntMap Shard)
    -- which shard has each slot
    """  #57 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('shards',)  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        shards: dict[int, Shard]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (shards,) = _coconut.data_field_getters(1)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)

    def __repr__(self) -> str:  #59 (line in Coconut source)
        return f"<ShardMap of {len(self.shards)} slots>"  #59 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('shards',))  #59 (line in Coconut source)

class MissingNodeException(Exception):  #62 (line in Coconut source)
    """
    newtype MissingNodeException = MissingNodeException [ByteString]
    -- no node has the slot of this request's keys
    """  #66 (line in Coconut source)


class UnsupportedClusterCommandException(Exception):  #69 (line in Coconut source)
    """
    newtype UnsupportedClusterCommandException = UnsupportedClusterCommandException [ByteString]
    -- it isn't known which keys this request uses
    """  #73 (line in Coconut source)


class CrossSlotException(Exception):  #76 (line in Coconut source)
    """
    newtype CrossSlotException = CrossSlotException [[ByteString]]
    -- the keys of a request, or a transaction, aren't all in the same slot
    """  #80 (line in Coconut source)


class ClusterAuthError(Exception):  #83 (line in Coconut source)
    """
    data ClusterAuthError = ClusterAuthError Host Port Reply
    -- a node didn't accept the password
    """  #87 (line in Coconut source)


#: what's sent to all of the masters
_EVERYWHERE = (b"FLUSHALL", b"FLUSHDB", b"QUIT", b"UNWATCH")  #91 (line in Coconut source)


def _redirection(r: Reply) -> _coconut.typing.Optional[(_coconut.typing.Tuple[bytes, _Address])]:  #94 (line in Coconut source)
    """Where a reply such as "MOVED 3999 127.0.0.1:6381" says that a request should go."""  #95 (line in Coconut source)
    if not (isinstance)(r, Error):  #96 (line in Coconut source)
        return None  #97 (line in Coconut source)
    _coconut_case_match_to_0 = r.message.split()  #98 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #99 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut.unmatched  #99 (line in Coconut source)
        _coconut_match_set_name_address = _coconut.unmatched  #99 (line in Coconut source)
        _coconut_match_temp_0 = _coconut.unmatched  #99 (line in Coconut source)
        kind = _coconut.unmatched  #99 (line in Coconut source)
        address = _coconut.unmatched  #99 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 3):  #99 (line in Coconut source)
        _coconut_match_set_name_kind = _coconut_case_match_to_0[0]  #99 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_case_match_to_0[0]  #99 (line in Coconut source)
        _coconut_match_set_name_address = _coconut_case_match_to_0[2]  #99 (line in Coconut source)
        _coconut_case_match_check_0 = True  #99 (line in Coconut source)
    if _coconut_case_match_check_0:  #99 (line in Coconut source)
        _coconut_case_match_check_0 = False  #99 (line in Coconut source)
        if not _coconut_case_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_temp_0 == b"MOVED":  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)

        if not _coconut_case_match_check_0:  #99 (line in Coconut source)
            if _coconut_match_temp_0 == b"ASK":  #99 (line in Coconut source)
                _coconut_case_match_check_0 = True  #99 (line in Coconut source)

    if _coconut_case_match_check_0:  #99 (line in Coconut source)
        kind = _coconut_match_set_name_kind  #99 (line in Coconut source)
        address = _coconut_match_set_name_address  #99 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #99 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [(b"MOVED" or b"ASK") as kind, _, address]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #99 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #99 (line in Coconut source)
        host, _, port = address.decode().rpartition(":")  #100 (line in Coconut source)
        return (kind, (host, int(port)))  #101 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #102 (line in Coconut source)
        return None  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redirection)  #94 (line in Coconut source)


class Connection():  #106 (line in Coconut source)
    """
    data Connection
    -- the connections to a cluster's nodes, which are made when they're first
    --  used. One thread at a time can use it
    """  #111 (line in Coconut source)
    __slots__ = ("nodes", "open", "shardMap", "infos", "hooks", "transaction")  #112 (line in Coconut source)

    def __init__(  #114 (line in Coconut source)
        self,  #115 (line in Coconut source)
        open: _coconut.typing.Callable[[Host, Port], _PP.Connection],  #116 (line in Coconut source)
        shardMap: IORef[ShardMap],  #117 (line in Coconut source)
        infos: InfoMap,  #118 (line in Coconut source)
        hooks: Hooks  #119 (line in Coconut source)
        ) -> None:  #120 (line in Coconut source)
        self.nodes: dict[_Address, _PP.Connection] = {}  # NOQA (a connection's state)  #121 (line in Coconut source)
        self.open = open  # NOQA (a connection's state)  #122 (line in Coconut source)
        self.shardMap = shardMap  # NOQA (a connection's state)  #123 (line in Coconut source)
        self.infos = infos  # NOQA (a connection's state)  #124 (line in Coconut source)
        self.hooks = hooks  # NOQA (a connection's state)  #125 (line in Coconut source)
        self.transaction: _coconut.typing.Optional[T.List[_coconut.typing.Sequence[bytes]]] = None  # NOQA (requests since a MULTI, if there was one)  #126 (line in Coconut source)


    def at(self, address: _Address) -> _PP.Connection:  #128 (line in Coconut source)
        """The connection to a node."""  #129 (line in Coconut source)
        known = self.nodes.get(address)  #130 (line in Coconut source)
        if known is not None:  #131 (line in Coconut source)
            return known  #132 (line in Coconut source)
        opened = self.open(*address)  #133 (line in Coconut source)
        self.nodes[address] = opened  # NOQA (a connection's state)  #134 (line in Coconut source)
        return opened  #135 (line in Coconut source)


    def masters(self) -> T.List[_Address]:  #137 (line in Coconut source)
        """The nodes that have slots."""  #138 (line in Coconut source)
        return list(dict.fromkeys(  #139 (line in Coconut source)
            (shard.shardMaster.address  #140 (line in Coconut source)
            for shard in unIO(readIORef(self.shardMap)).shards.values())))  #141 (line in Coconut source)


    def _address_for(self, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> _Address:  #144 (line in Coconut source)
        """Which node has the keys of some requests."""  #145 (line in Coconut source)
        keys = [*flatten(map(self._keys, requests)),]  #146 (line in Coconut source)
        slots = set(map(keyToSlot, keys)) or {0}  #147 (line in Coconut source)
        if len(slots) > 1:  #148 (line in Coconut source)
            raise CrossSlotException(requests)  #149 (line in Coconut source)
        shard = unIO(readIORef(self.shardMap)).shards.get(slots.pop())  #150 (line in Coconut source)
        if shard is None:  #151 (line in Coconut source)
            raise MissingNodeException(requests[0])  #152 (line in Coconut source)
        return shard.shardMaster.address  #153 (line in Coconut source)


    def _keys(self, request: _coconut.typing.Sequence[bytes]) -> _coconut.typing.Sequence[bytes]:  #155 (line in Coconut source)
        _coconut_case_match_to_1 = keysForRequest(self.infos, request)  #156 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #157 (line in Coconut source)
            _coconut_match_set_name_keys = _coconut.unmatched  #157 (line in Coconut source)
            keys = _coconut.unmatched  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #157 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #157 (line in Coconut source)
                _coconut_match_set_name_keys = _coconut_match_temp_1[0]  #157 (line in Coconut source)
                _coconut_case_match_check_1 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_1:  #157 (line in Coconut source)
            keys = _coconut_match_set_name_keys  #157 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
            return keys  #158 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #159 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #159 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #159 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #159 (line in Coconut source)
                raise UnsupportedClusterCommandException(request)  #160 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #156 (line in Coconut source)
                    _coconut.match_already_handled()  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #156 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #156 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def _addresses(self, request: _coconut.typing.Sequence[bytes]) -> T.List[_Address]:  #162 (line in Coconut source)
        if request[0].upper() in _EVERYWHERE:  #164 (line in Coconut source)
            return _coconut_tail_call_of(self.masters)()  #163 (line in Coconut source)
        return [self._address_for([request,]),]  #165 (line in Coconut source)


    def _refresh(self, refresh: IO[ShardMap]) -> None:  #168 (line in Coconut source)
        unIO(writeIORef(self.shardMap, unIO(refresh)))  #169 (line in Coconut source)


    def exchange(self, refresh: IO[ShardMap], requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Reply]:  #171 (line in Coconut source)
        """The replies to some requests; refresh asks for which node has which slots."""  #172 (line in Coconut source)
        try:  #173 (line in Coconut source)
            return (  #174 (line in Coconut source)
                self._pipelined(refresh, requests)  #175 (line in Coconut source)
                if self.transaction is None and [b"MULTI",] not in requests  #176 (line in Coconut source)
                else [self._one(refresh, request) for request in requests])  #177 (line in Coconut source)
        except (ConnectionLostException, OSError):  #179 (line in Coconut source)
            # (another node may already have taken over from the one that's gone)
            self._try_refreshing(refresh)  #181 (line in Coconut source)
            raise  #182 (line in Coconut source)


    def _try_refreshing(self, refresh: IO[ShardMap]) -> None:  #184 (line in Coconut source)
        try:  #185 (line in Coconut source)
            self._refresh(refresh)  #186 (line in Coconut source)
        except Exception:  #187 (line in Coconut source)
            pass  #188 (line in Coconut source)


    def _pipelined(self, refresh: IO[ShardMap], requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> T.List[Reply]:  #190 (line in Coconut source)
        """Send each node all of its requests at once, and then go where the replies say."""  #191 (line in Coconut source)
        by_node = collectby(  #192 (line in Coconut source)
            (_coconut.operator.itemgetter((0))), [  #193 (line in Coconut source)
                (address, i) for i, request in enumerate(requests)  #195 (line in Coconut source)
                for address in self._addresses(request)],  #196 (line in Coconut source)
            value_func=(_coconut.operator.itemgetter((1))))  #198 (line in Coconut source)
        replies = [*flatten(  #200 (line in Coconut source)
            (zip(places, self.at(address).exchange([requests[i] for i in places]))  #201 (line in Coconut source)
            for address, places in by_node.items())),]  #202 (line in Coconut source)
        by_request = collectby((_coconut.operator.itemgetter((0))), replies, value_func=(_coconut.operator.itemgetter((1))))  #204 (line in Coconut source)
        found = [  #205 (line in Coconut source)
            next((r for r in by_request[i] if (isinstance)(r, Error)), by_request[i][0])  #206 (line in Coconut source)
            for i in range(len(requests))]  #207 (line in Coconut source)
        if any(  #209 (line in Coconut source)
            ((redirected := _redirection(r)) and redirected[0] == b"MOVED" for r in found)):  #210 (line in Coconut source)
            self._refresh(refresh)  #212 (line in Coconut source)
        return [self._followed([request,], r) for request, r in zip(requests, found)]  #213 (line in Coconut source)


    @_coconut_tco  #215 (line in Coconut source)
    def _followed(self, requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]], r: Reply, times: int=3) -> Reply:  #215 (line in Coconut source)
        """The last reply to some requests, sent to where the first reply to them says."""  #216 (line in Coconut source)
        while True:  #215 (line in Coconut source)
            redirected = _redirection(r)  #217 (line in Coconut source)
            if redirected is None or times == 0:  #218 (line in Coconut source)
                return r  #219 (line in Coconut source)
            kind, address = redirected  #220 (line in Coconut source)
            replies = self.at(address).exchange(  #221 (line in Coconut source)
                [[b"ASKING",], *requests] if kind == b"ASK" else requests)  #222 (line in Coconut source)
            _coconut_tre_method_0 = self._followed  #224 (line in Coconut source)
            try:  #224 (line in Coconut source)
                _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #224 (line in Coconut source)
            except (_coconut.NameError, _coconut.AttributeError):  #225 (line in Coconut source)
                _coconut_tre_check_0 = False  #225 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #225 (line in Coconut source)
                (requests, r, times,) = (requests,  #225 (line in Coconut source)
                    next((x for x in replies if _redirection(x)), replies[-1]),  #226 (line in Coconut source)
                    times - 1,)  #227 (line in Coconut source)
                continue  #225 (line in Coconut source)
            else:  #225 (line in Coconut source)
                return _coconut_tail_call_of(_coconut_tre_method_0)(requests,  #225 (line in Coconut source)
                    next((x for x in replies if _redirection(x)), replies[-1]),  #226 (line in Coconut source)
                    times - 1)  #227 (line in Coconut source)
            return None  #215 (line in Coconut source)



    if not TYPE_CHECKING:  #215 (line in Coconut source)
        global _coconut_recursive_func_0  #215 (line in Coconut source)
        _coconut_recursive_func_0 = _followed  #215 (line in Coconut source)


    # A transaction is sent as a whole, when it's clear which keys it uses:
    @_coconut_tco  #232 (line in Coconut source)
    def _one(self, refresh: IO[ShardMap], request: _coconut.typing.Sequence[bytes]) -> Reply:  #232 (line in Coconut source)
        pending = self.transaction  #233 (line in Coconut source)
        _coconut_case_match_to_2 = request[0].upper()  #234 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #235 (line in Coconut source)
        if TYPE_CHECKING:  #235 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #235 (line in Coconut source)
        if _coconut_case_match_to_2 == b"MULTI":  #235 (line in Coconut source)
            _coconut_case_match_check_2 = True  #235 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #235 (line in Coconut source)
            self.transaction = [request,]  # NOQA (a connection's state)  #236 (line in Coconut source)
            return _coconut_tail_call_of(SingleLine)(b"OK")  #237 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #238 (line in Coconut source)
            _coconut_case_match_check_2 = True  #238 (line in Coconut source)
            if _coconut_case_match_check_2 and not (pending is None):  #238 (line in Coconut source)
                _coconut_case_match_check_2 = False  #238 (line in Coconut source)

            if _coconut_case_match_check_2 is True:  #238 (line in Coconut source)
                if TYPE_CHECKING:  #238 (line in Coconut source)
                    assert pending is None  #238 (line in Coconut source)
                return self._pipelined(refresh, [request,])[0]  #239 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #240 (line in Coconut source)
            if _coconut_case_match_to_2 == b"DISCARD":  #240 (line in Coconut source)
                _coconut_case_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #240 (line in Coconut source)
                self.transaction = None  # NOQA (a connection's state)  #241 (line in Coconut source)
                return _coconut_tail_call_of(SingleLine)(b"OK")  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #243 (line in Coconut source)
            if TYPE_CHECKING:  #243 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #243 (line in Coconut source)
            if _coconut_case_match_to_2 == b"EXEC":  #243 (line in Coconut source)
                _coconut_case_match_check_2 = True  #243 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #243 (line in Coconut source)
                self.transaction = None  # NOQA (a connection's state)  #244 (line in Coconut source)
                return _coconut_tail_call_of(self._transacted)(refresh, [*(() if pending is None else pending), request])  #245 (line in Coconut source)
        if _coconut_case_match_check_2 is False:  #246 (line in Coconut source)
            self.transaction = [*(() if pending is None else pending), request]  # NOQA (a connection's state)  #247 (line in Coconut source)
            return _coconut_tail_call_of(SingleLine)(b"QUEUED")  #248 (line in Coconut source)


    @_coconut_tco  #250 (line in Coconut source)
    def _transacted(self, refresh: IO[ShardMap], requests: _coconut.typing.Sequence[_coconut.typing.Sequence[bytes]]) -> Reply:  #250 (line in Coconut source)
        replies = self.at(self._address_for(requests[1:-1])).exchange(requests)  #251 (line in Coconut source)
        moved = next((r for r in replies if _redirection(r)), None)  #252 (line in Coconut source)
        if moved is None:  #253 (line in Coconut source)
            return replies[-1]  #254 (line in Coconut source)
        self._refresh(refresh)  #255 (line in Coconut source)
        return _coconut_tail_call_of(self._followed)(requests, moved)  #256 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #256 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def connect(  #259 (line in Coconut source)
    infos: _coconut.typing.Sequence[CommandInfo],  #260 (line in Coconut source)
    shardMap: IORef[ShardMap],  #261 (line in Coconut source)
    open_node: _coconut.typing.Callable[[Host, Port], _PP.Connection],  #262 (line in Coconut source)
    hooks: Hooks  #263 (line in Coconut source)
    ) -> IO[Connection]:  #264 (line in Coconut source)
    """
    connect :: [CommandInfo] -> MVar ShardMap -> (Host -> Port -> IO Connection) -> Hooks -> IO Connection
    -- given how to connect to one node
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Connection(open_node, shardMap, newInfoMap(infos), hooks))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(connect)  #259 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def disconnect(conn: Connection) -> IO[Unit]:  #272 (line in Coconut source)
    """
    disconnect :: Connection -> IO ()
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (consume(map(((lambda _coconut_obj: _coconut_obj.ctx.close()) if TYPE_CHECKING else _coconut_forward_compose(_coconut.operator.attrgetter("ctx"), _coconut.operator.methodcaller("close"))), conn.nodes.values())), ())[1])  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disconnect)  #272 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def requestPipelined(  #279 (line in Coconut source)
    refresh: IO[ShardMap],  #280 (line in Coconut source)
    conn: Connection,  #281 (line in Coconut source)
    request: _coconut.typing.Sequence[bytes]  #282 (line in Coconut source)
    ) -> IO[Reply]:  #283 (line in Coconut source)
    """
    requestPipelined :: IO ShardMap -> Connection -> [ByteString] -> IO Reply
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: conn.exchange(refresh, [request,])[0])  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestPipelined)  #279 (line in Coconut source)


def nodes(shardMap: ShardMap) -> T.List[Node]:  #290 (line in Coconut source)
    """
    nodes :: ShardMap -> [Node]
    """  #293 (line in Coconut source)
    return list(dict.fromkeys(flatten(  #294 (line in Coconut source)
        ([shard.shardMaster, *shard.shardSlaves] for shard in shardMap.shards.values()))))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nodes)  #290 (line in Coconut source)


def hooks(conn: Connection) -> Hooks:  #299 (line in Coconut source)
    """
    hooks :: Connection -> Hooks
    """  #302 (line in Coconut source)
    return conn.hooks  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hooks)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def masterNodes(conn: Connection) -> IO[T.List[_PP.Connection]]:  #306 (line in Coconut source)
    """
    masterNodes :: Connection -> IO [NodeConnection]
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [*map(conn.at, conn.masters()),])  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(masterNodes)  #306 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def requestMasterNodes(conn: Connection, request: _coconut.typing.Iterable[bytes]) -> IO[T.List[Reply]]:  #313 (line in Coconut source)
    """
    requestMasterNodes :: Connection -> [ByteString] -> IO [Reply]
    -- the replies of all of the masters to a request
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: [  #318 (line in Coconut source)
        conn.at(address).exchange([[*map(encode, request),],])[0]  #319 (line in Coconut source)
        for address in conn.masters()])  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestMasterNodes)  #313 (line in Coconut source)


__all__ = [  #324 (line in Coconut source)
    "Connection", "NodeRole", "Master", "Slave", "Node", "ShardMap", "Shard", "HashSlot",  #325 (line in Coconut source)
    "MissingNodeException", "UnsupportedClusterCommandException", "CrossSlotException",  #326 (line in Coconut source)
    "ClusterAuthError", "connect", "disconnect", "requestPipelined", "nodes", "hooks",  #327 (line in Coconut source)
    "masterNodes", "requestMasterNodes"]  #328 (line in Coconut source)
