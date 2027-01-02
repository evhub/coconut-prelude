#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x28867865

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/System/Posix/User.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.User: who a process belongs to, and the system's users and groups.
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



import os as _os  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.deriving import Read  #8 (line in Coconut source)
from prelude.base.deriving import deriving  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.ioerror import NoSuchThing  #10 (line in Coconut source)
from prelude.base.ioerror import ioeSetErrorString  #10 (line in Coconut source)
from prelude.base.ioerror import mkIOError  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.System.Posix.Internal import grp  #12 (line in Coconut source)
from prelude.System.Posix.Internal import pwd  #12 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #12 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #12 (line in Coconut source)


@deriving(Read)  #15 (line in Coconut source)
class UserEntry(_coconut.NamedTuple("UserEntry", [("userName", 'str'), ("userPassword", 'str'), ("userID", 'int'), ("userGroupID", 'int'), ("userGecos", 'str'), ("homeDirectory", 'str'), ("userShell", 'str')])):  #16 (line in Coconut source)
    """
    data UserEntry = UserEntry { userName, userPassword :: String, userID :: UserID,
        userGroupID :: GroupID, userGecos, homeDirectory, userShell :: String }
    """  #28 (line in Coconut source)
    __slots__ = ()  #16 (line in Coconut source)
    _coconut_is_data = True  #16 (line in Coconut source)
    __match_args__ = ('userName', 'userPassword', 'userID', 'userGroupID', 'userGecos', 'homeDirectory', 'userShell')  #16 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #16 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #16 (line in Coconut source)
    def __eq__(self, other):  #16 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #16 (line in Coconut source)
    def __hash__(self):  #16 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #16 (line in Coconut source)
    if not TYPE_CHECKING:  #16 (line in Coconut source)
        userName: str  #16 (line in Coconut source)
        userPassword: str  #16 (line in Coconut source)
        userID: int  #16 (line in Coconut source)
        userGroupID: int  #16 (line in Coconut source)
        userGecos: str  #16 (line in Coconut source)
        homeDirectory: str  #16 (line in Coconut source)
        userShell: str  #16 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #16 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #16 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #16 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #16 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #16 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (userName, userPassword, userID, userGroupID, userGecos, homeDirectory, userShell,) = _coconut.data_field_getters(7)  #16 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #16 (line in Coconut source)
    __record_syntax__ = True  #29 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('userName', 'userPassword', 'userID', 'userGroupID', 'userGecos', 'homeDirectory', 'userShell'))  #29 (line in Coconut source)

@deriving(Read)  #32 (line in Coconut source)
class GroupEntry(_coconut.NamedTuple("GroupEntry", [("groupName", 'str'), ("groupPassword", 'str'), ("groupID", 'int'), ("groupMembers", '_coconut.typing.Sequence[str]')])):  #33 (line in Coconut source)
    """
    data GroupEntry = GroupEntry { groupName, groupPassword :: String,
        groupID :: GroupID, groupMembers :: [String] }
    """  #42 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ('groupName', 'groupPassword', 'groupID', 'groupMembers')  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        groupName: str  #33 (line in Coconut source)
        groupPassword: str  #33 (line in Coconut source)
        groupID: int  #33 (line in Coconut source)
        groupMembers: _coconut.typing.Sequence[str]  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (groupName, groupPassword, groupID, groupMembers,) = _coconut.data_field_getters(4)  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)
    __record_syntax__ = True  #43 (line in Coconut source)


    # Who this process is:

    #: getRealUserID :: IO UserID
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('groupName', 'groupPassword', 'groupID', 'groupMembers'))  #43 (line in Coconut source)

getRealUserID: IO[int] = system_call("getRealUserID", lambda: _os.getuid())  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)

#: getRealGroupID :: IO GroupID
getRealGroupID: IO[int] = system_call("getRealGroupID", lambda: _os.getgid())  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

#: getEffectiveUserID :: IO UserID
getEffectiveUserID: IO[int] = system_call("getEffectiveUserID", lambda: _os.geteuid())  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

#: getEffectiveGroupID :: IO GroupID
getEffectiveGroupID: IO[int] = system_call("getEffectiveGroupID", lambda: _os.getegid())  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: getGroups :: IO [GroupID]
getGroups: IO[_coconut.typing.Sequence[int]] = system_call("getGroups", lambda: _os.getgroups())  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def setGroups(groups: _coconut.typing.Iterable[int]) -> IO[Unit]:  #64 (line in Coconut source)
    """
    setGroups :: [GroupID] -> IO ()
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setGroups", lambda: _os.setgroups(list(groups)))  #68 (line in Coconut source)


#: getLoginName :: IO String
#: -- who's logged in on the terminal
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGroups)  #64 (line in Coconut source)


getLoginName: IO[str] = system_call("getLoginName", lambda: _os.getlogin())  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def setUserID(uid: int) -> IO[Unit]:  #76 (line in Coconut source)
    """
    setUserID :: UserID -> IO ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setUserID", lambda: _os.setuid(uid))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setUserID)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def setEffectiveUserID(uid: int) -> IO[Unit]:  #83 (line in Coconut source)
    """
    setEffectiveUserID :: UserID -> IO ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setEffectiveUserID", lambda: _os.seteuid(uid))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEffectiveUserID)  #83 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def setGroupID(gid: int) -> IO[Unit]:  #90 (line in Coconut source)
    """
    setGroupID :: GroupID -> IO ()
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setGroupID", lambda: _os.setgid(gid))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setGroupID)  #90 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def setEffectiveGroupID(gid: int) -> IO[Unit]:  #97 (line in Coconut source)
    """
    setEffectiveGroupID :: GroupID -> IO ()
    """  #100 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("setEffectiveGroupID", lambda: _os.setegid(gid))  #101 (line in Coconut source)


# The users and groups that there are:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setEffectiveGroupID)  #97 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _entry(location: str, kind: str, func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #107 (line in Coconut source)
    """An action that looks up a user or group, which there may not be."""  #108 (line in Coconut source)
    return _coconut_tail_call_of(system_call)(location, _coconut_partial(_found, location, kind, func))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entry)  #107 (line in Coconut source)


def _found(location: str, kind: str, func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #112 (line in Coconut source)
    try:  #113 (line in Coconut source)
        return func()  #114 (line in Coconut source)
    except KeyError as e:  #115 (line in Coconut source)
        raise ioeSetErrorString(  #116 (line in Coconut source)
            mkIOError(NoSuchThing(), location, nothing, nothing), f"no such {kind}"  #117 (line in Coconut source)
            ) from e  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #112 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _group(entry: T.Any) -> GroupEntry:  #121 (line in Coconut source)
    return _coconut_tail_call_of(GroupEntry)(entry.gr_name, entry.gr_passwd, entry.gr_gid, entry.gr_mem)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_group)  #121 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def getUserEntryForID(uid: int) -> IO[UserEntry]:  #125 (line in Coconut source)
    """
    getUserEntryForID :: UserID -> IO UserEntry
    -- raises an IOError that isDoesNotExistError, if there's no such user
    """  #129 (line in Coconut source)
    return _coconut_tail_call_of(_entry)("getUserEntryForID", "user", lambda: UserEntry(*pwd.getpwuid(uid)))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserEntryForID)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def getUserEntryForName(name: str) -> IO[UserEntry]:  #133 (line in Coconut source)
    """
    getUserEntryForName :: String -> IO UserEntry
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_entry)("getUserEntryForName", "user", lambda: UserEntry(*pwd.getpwnam(name)))  #137 (line in Coconut source)


#: getAllUserEntries :: IO [UserEntry]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getUserEntryForName)  #133 (line in Coconut source)


getAllUserEntries: IO[_coconut.typing.Sequence[UserEntry]] = system_call(  #141 (line in Coconut source)
    "getAllUserEntries", lambda: [UserEntry(*entry) for entry in pwd.getpwall()])  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def getGroupEntryForID(gid: int) -> IO[GroupEntry]:  #146 (line in Coconut source)
    """
    getGroupEntryForID :: GroupID -> IO GroupEntry
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_entry)("getGroupEntryForID", "group", lambda: _group(grp.getgrgid(gid)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGroupEntryForID)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def getGroupEntryForName(name: str) -> IO[GroupEntry]:  #153 (line in Coconut source)
    """
    getGroupEntryForName :: String -> IO GroupEntry
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_entry)("getGroupEntryForName", "group", lambda: _group(grp.getgrnam(name)))  #157 (line in Coconut source)


#: getAllGroupEntries :: IO [GroupEntry]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getGroupEntryForName)  #153 (line in Coconut source)


getAllGroupEntries: IO[_coconut.typing.Sequence[GroupEntry]] = system_call(  #161 (line in Coconut source)
    "getAllGroupEntries", lambda: [_group(entry) for entry in grp.getgrall()])  #162 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)

#: getEffectiveUserName :: IO String
getEffectiveUserName: IO[str] = getEffectiveUserID.__bind__(getUserEntryForID).__fmap__(  #166 (line in Coconut source)
    ((lambda _coconut_obj: _coconut_obj.userName) if TYPE_CHECKING else _coconut.operator.attrgetter("userName")))  #167 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #166 (line in Coconut source)


__all__ = [  #171 (line in Coconut source)
    "getAllGroupEntries",  #172 (line in Coconut source)
    "getAllUserEntries",  #173 (line in Coconut source)
    "getEffectiveGroupID",  #174 (line in Coconut source)
    "getEffectiveUserID",  #175 (line in Coconut source)
    "getEffectiveUserName",  #176 (line in Coconut source)
    "getGroupEntryForID",  #177 (line in Coconut source)
    "getGroupEntryForName",  #178 (line in Coconut source)
    "getGroups",  #179 (line in Coconut source)
    "getLoginName",  #180 (line in Coconut source)
    "getRealGroupID",  #181 (line in Coconut source)
    "getRealUserID",  #182 (line in Coconut source)
    "getUserEntryForID",  #183 (line in Coconut source)
    "getUserEntryForName",  #184 (line in Coconut source)
    "GroupEntry",  #185 (line in Coconut source)
    "setEffectiveGroupID",  #186 (line in Coconut source)
    "setEffectiveUserID",  #187 (line in Coconut source)
    "setGroupID",  #188 (line in Coconut source)
    "setGroups",  #189 (line in Coconut source)
    "setUserID",  #190 (line in Coconut source)
    "UserEntry"]  #191 (line in Coconut source)
