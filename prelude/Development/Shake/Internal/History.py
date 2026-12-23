#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdb058742

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/History.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.History: a directory of what rules have made, for
other builds to use (see shakeShare).

There's a directory for each key, with the files that were made for it, named
after hashes of what's in them, and _key, which has a file for each result
that says what it depended on.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import hashlib as _hashlib  #10 (line in Coconut source)
import os as _os  #11 (line in Coconut source)
import shutil as _shutil  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import uuid as _uuid  #14 (line in Coconut source)

from prelude.base.classes import bind  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import seqM  #16 (line in Coconut source)
from prelude.base.foldable import mapM_  #17 (line in Coconut source)
from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.base.io import putStrLn  #18 (line in Coconut source)
from prelude.base.types import Either  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Left  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import Unit  #19 (line in Coconut source)
from prelude.base.types import maybe  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.Binary import decode  #20 (line in Coconut source)
from prelude.Data.Binary import encode  #20 (line in Coconut source)
from prelude.Data.IORef import readIORef  #21 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import BuiltinRule  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Entry  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Env  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Local  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import Result  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import demandAll  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import entryOf  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import flattenDepends  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getEnv  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import getLocal  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import modifyLocal  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import ruleFor  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import showKey  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import statusOf  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import timed  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Core import topKey  #22 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import Action  #40 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import liftAction  #40 (line in Coconut source)
from prelude.Development.Shake.Internal.Monad import withEnv  #40 (line in Coconut source)
from prelude.Development.Shake.Internal.Options import ShakeOptions  #41 (line in Coconut source)


if TYPE_CHECKING:  #44 (line in Coconut source)
    _Groups = _coconut.TypeAliasType("_Groups", 'T.Tuple[T.Tuple[(_coconut.typing.Tuple[bytes, bytes]), ...], ...]')  # type: _coconut.typing.TypeAlias  #44 (line in Coconut source)
else:  #44 (line in Coconut source)
    _Groups = _coconut_type_alias('_Groups', 'T.Tuple[T.Tuple[(_coconut.typing.Tuple[bytes, bytes]), ...], ...]', _coconut.globals())  #44 (line in Coconut source)



class Kept(_coconut.typing.NamedTuple("Kept", [("key", 'bytes'), ("versions", '(_coconut.typing.Tuple[str, int, int])'), ("depends", '_Groups'), ("result", 'bytes'), ("files", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #47 (line in Coconut source)
    """What a rule gave when its dependencies were these."""  #56 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('key', 'versions', 'depends', 'result', 'files')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        key: bytes  #47 (line in Coconut source)
        versions: (_coconut.typing.Tuple[str, int, int])  #47 (line in Coconut source)
        depends: _Groups  #47 (line in Coconut source)
        result: bytes  #47 (line in Coconut source)
        files: T.Tuple[(_coconut.typing.Tuple[str, str]), ...]  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (key, versions, depends, result, files,) = _coconut.data_field_getters(5)  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('key', 'versions', 'depends', 'result', 'files'))  #47 (line in Coconut source)

def _hashed(data: bytes) -> str:  #59 (line in Coconut source)
    return _hashlib.sha256(data).hexdigest()[:32]  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hashed)  #59 (line in Coconut source)


def _hash_file(path: str) -> str:  #62 (line in Coconut source)
    with open(path, "rb") as file:  #63 (line in Coconut source)
        return _hashed(file.read())  #64 (line in Coconut source)


# Keys, which start with what kind they are, since numbers of kinds are different in each database:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_file)  #62 (line in Coconut source)


def kindName(tp: type, rule: BuiltinRule) -> str:  #70 (line in Coconut source)
    return f"{tp.__module__}.{tp.__qualname__}:{rule.version}"  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kindName)  #70 (line in Coconut source)


def _put_key(env: Env, key: T.Any) -> bytes:  #73 (line in Coconut source)
    _coconut_where_rule_0 = ruleFor(env.shared.rules, key)  #75 (line in Coconut source)


    return kindName(type(key), _coconut_where_rule_0).encode() + b"\0" + _coconut_where_rule_0.binary.putOp(key)  #74 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_key)  #73 (line in Coconut source)


def _get_key(env: Env, data: bytes) -> Maybe[T.Any]:  #78 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where___0, _coconut_where_encoded_0 = data.partition(b"\0")  #83 (line in Coconut source)


# The directory:


    return next((  #79 (line in Coconut source)
        Just(rule.binary.getOp(_coconut_where_encoded_0))  #80 (line in Coconut source)
        for tp, rule in env.shared.rules.builtinRules.items() if kindName(tp, rule).encode() == _coconut_where_kind_0)  #81 (line in Coconut source)
        , nothing)  #82 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_key)  #78 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _root(opts: ShakeOptions) -> Maybe[str]:  #89 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda path: _os.path.join(path, ".shake.cache"), opts.shakeShare)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #89 (line in Coconut source)


def _kept_in(directory: str) -> T.List[str]:  #92 (line in Coconut source)
    """The files of results in a key's directory, from the newest."""  #93 (line in Coconut source)
    keys = _os.path.join(directory, "_key")  #94 (line in Coconut source)
    return sorted(  #95 (line in Coconut source)
        (_os.path.join(keys, name) for name in _os.listdir(keys) if "." not in name),  #96 (line in Coconut source)
        key=_os.path.getmtime,  #97 (line in Coconut source)
        reverse=True  #98 (line in Coconut source)
        ) if _os.path.isdir(keys) else []  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_in)  #92 (line in Coconut source)


def _load(path: str) -> Kept:  #102 (line in Coconut source)
    with open(path, "rb") as file:  #103 (line in Coconut source)
        return decode(Kept, file.read())  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #102 (line in Coconut source)


def _linked(old: str, new: str) -> bool:  #107 (line in Coconut source)
    try:  #108 (line in Coconut source)
        _os.link(old, new)  #109 (line in Coconut source)
        return True  #110 (line in Coconut source)
    except OSError:  #111 (line in Coconut source)
        return False  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #107 (line in Coconut source)


def _copy(old: str, new: str, link: bool) -> None:  #115 (line in Coconut source)
    """Copies or links old to new, whatever new was."""  #116 (line in Coconut source)
    _os.makedirs(_os.path.dirname(new) or ".", exist_ok=True)  #117 (line in Coconut source)
    if _os.path.lexists(new):  #118 (line in Coconut source)
        _os.remove(new)  #119 (line in Coconut source)
    if link and _linked(old, new):  #120 (line in Coconut source)
# (since whoever changed one of them would change the other)
        consume((_os.chmod(path, _os.stat(path).st_mode & ~0o222) for path in (old, new)))  #122 (line in Coconut source)
    else:  #123 (line in Coconut source)
        _shutil.copy(old, new)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #115 (line in Coconut source)


def _write_whole(path: str, write: _coconut.typing.Callable[[str], None]) -> None:  #127 (line in Coconut source)
    """Writes a file so that nobody else sees half of it."""  #128 (line in Coconut source)
    temporary = f"{path}.{_uuid.uuid4().hex}"  #129 (line in Coconut source)
    write(temporary)  #130 (line in Coconut source)
    _os.replace(temporary, path)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_whole)  #127 (line in Coconut source)


def _write_bytes(data: bytes, path: str) -> None:  #134 (line in Coconut source)
    with open(path, "wb") as file:  #135 (line in Coconut source)
        file.write(data)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #134 (line in Coconut source)


def _save(directory: str, link: bool, kept: Kept) -> (_coconut.typing.Tuple[()]):  #139 (line in Coconut source)
    keys = _os.path.join(directory, "_key")  #140 (line in Coconut source)
    _os.makedirs(keys, exist_ok=True)  #141 (line in Coconut source)
    consume(  #142 (line in Coconut source)
        (_write_whole(stored, lambda to: _copy(path, to, link))  #143 (line in Coconut source)
        for path, name in kept.files for stored in [_os.path.join(directory, name),] if not _os.path.exists(stored)))  #144 (line in Coconut source)
    data = encode(kept)  #146 (line in Coconut source)
    _write_whole(_os.path.join(keys, _hashed(data)), _coconut_partial(_write_bytes, data))  #147 (line in Coconut source)
    return ()  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save)  #139 (line in Coconut source)


def _restore(directory: str, link: bool, kept: Kept) -> (_coconut.typing.Tuple[()]):  #151 (line in Coconut source)
    return (lambda _: ())(consume((_copy(_os.path.join(directory, name), path, link) for path, name in kept.files)))  #152 (line in Coconut source)


# In a rule:


#: historyDisable :: Action ()
#: -- the result of this rule isn't kept in shakeShare
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restore)  #151 (line in Coconut source)


historyDisable: Action[Unit] = modifyLocal(((lambda _coconut_obj: _coconut_obj._replace(history=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", history=False)))  #160 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #160 (line in Coconut source)


#: historyIsEnabled :: Action Bool
#: -- whether there's a shakeShare, and this rule hasn't used historyDisable
historyIsEnabled: Action[bool] = (bind)(getEnv,  #165 (line in Coconut source)
    (lambda env: getLocal(lambda local: local.history and (isinstance)(env.shared.opts.shakeShare, Just))))  #166 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _key_directory(root: str, key: bytes) -> str:  #170 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(root, _hashed(key))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_directory)  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def historySave(version: int, result: bytes) -> Action[Unit]:  #173 (line in Coconut source)
    """
    historySave :: Int -> ByteString -> Action ()
    -- keeps the result of a rule, for historyLoad in other builds. It has to
    --  be the last thing that the rule does, after it has said which files it
    --  made with produces.
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of((bind))(historyIsEnabled, (lambda enabled: withEnv(_coconut_partial(_save_history, version, result)) if enabled else pure(())))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historySave)  #173 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def _save_history(version: int, result: bytes, env: Env) -> IO[Unit]:  #183 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(env.local),  #183 (line in Coconut source)
        (lambda local: _save_result(version, result, env, local, _identities(env, local))))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save_history)  #183 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    def _save_result(version: int, result: bytes, env: Env, local: Local, depends: Maybe[_Groups]) -> IO[Unit]:  #188 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #193 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #190 (line in Coconut source)
        if _coconut.is_instance(depends, _coconut_case_instance_0):  #190 (line in Coconut source)
            return env.shared.diagnostic(lambda: f"Dependency with no identity for {_shown(env)}")  #190 (line in Coconut source)
        if not all((_os.path.isfile(path) for _, path in local.produces)):  #191 (line in Coconut source)
            return env.shared.diagnostic(lambda: f"Files that weren't made for {_shown(env)}")  #192 (line in Coconut source)
        if _coconut.isinstance(depends, Just):  # type: ignore  #193 (line in Coconut source)
            _coconut_case_depends_0 = _coconut.fields_of(Just)(depends)[0]  # type: ignore  #193 (line in Coconut source)
            _coconut_where_opts_0 = T.cast(T.Any, env.shared.opts)  #204 (line in Coconut source)
            _coconut_where_key_0 = _put_key(env, _own_key(env))  #205 (line in Coconut source)


            return (seqM)(IO(lambda: _save(_key_directory(_root(_coconut_where_opts_0).x, _coconut_where_key_0), _coconut_where_opts_0.shakeSymlink, Kept(_coconut_where_key_0, (_coconut_where_opts_0.shakeVersion, env.version, version), _coconut_case_depends_0, result, tuple(((path, _hash_file(path)) for _, path in local.produces))))), env.shared.diagnostic(lambda: f"History saved for {_shown(env)}"))  # type: ignore  #193 (line in Coconut source)

        raise _coconut.NotImplementedError  #188 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(version: int, result: bytes, env: Env, local: Local, depends: Maybe[_Groups]) -> None:  #188 (line in Coconut source)
        if _coconut.isinstance(depends, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(depends, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #188 (line in Coconut source)
            pass  #188 (line in Coconut source)
        else:  #188 (line in Coconut source)
            _coconut.match_must_be_total(depends)  #188 (line in Coconut source)

else:  #188 (line in Coconut source)
    @_coconut_tco  #188 (line in Coconut source)
    @_coconut_match_params('5 version, result, env, local, depends', {"version": 'int', "result": 'bytes', "env": 'Env', "local": 'Local', "depends": 'Maybe[_Groups]', "return": 'IO[Unit]'})  #189 (line in Coconut source)
    def _save_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #188 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #188 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #188 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #188 (line in Coconut source)
        if not _coconut_match_check_0:  #190 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("env" not in _coconut_match_kwargs):  #190 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  #190 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[4]  #190 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing):  #190 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #190 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #190 (line in Coconut source)
                        if not _coconut_match_kwargs:  #190 (line in Coconut source)
                            _coconut_match_check_0 = True  #190 (line in Coconut source)
            if _coconut_match_check_0:  #190 (line in Coconut source)
                env = _coconut_match_set_name_env  #190 (line in Coconut source)

                return _coconut_tail_call_of(env.shared.diagnostic)(lambda: f"Dependency with no identity for {_shown(env)}")  #190 (line in Coconut source)

        if not _coconut_match_check_0:  #191 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("env" not in _coconut_match_kwargs) and ("local" not in _coconut_match_kwargs):  #191 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  #191 (line in Coconut source)
                _coconut_match_set_name_local = _coconut_match_args[3]  #191 (line in Coconut source)
                if not _coconut_match_kwargs:  #191 (line in Coconut source)
                    _coconut_match_check_0 = True  #191 (line in Coconut source)
            if _coconut_match_check_0:  #191 (line in Coconut source)
                env = _coconut_match_set_name_env  #191 (line in Coconut source)
                local = _coconut_match_set_name_local  #191 (line in Coconut source)
                if not all((_os.path.isfile(path) for _, path in local.produces)):  #191 (line in Coconut source)

                    return _coconut_tail_call_of(env.shared.diagnostic)(lambda: f"Files that weren't made for {_shown(env)}")  #192 (line in Coconut source)
                else:  #191 (line in Coconut source)
                    _coconut_match_check_0 = False  #191 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("version" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs) and ("local" not in _coconut_match_kwargs):  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[1]  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  # type: ignore  #193 (line in Coconut source)
                _coconut_match_set_name_local = _coconut_match_args[3]  # type: ignore  #193 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4]  # type: ignore  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just):  # type: ignore  #193 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #193 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  # type: ignore  #193 (line in Coconut source)
                        _coconut_match_set_name_depends = _coconut_match_temp_3[0]  # type: ignore  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #193 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #193 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #193 (line in Coconut source)
                version = _coconut_match_set_name_version  # type: ignore  #193 (line in Coconut source)
                result = _coconut_match_set_name_result  # type: ignore  #193 (line in Coconut source)
                env = _coconut_match_set_name_env  # type: ignore  #193 (line in Coconut source)
                local = _coconut_match_set_name_local  # type: ignore  #193 (line in Coconut source)
                depends = _coconut_match_set_name_depends  # type: ignore  #193 (line in Coconut source)

                _coconut_where_opts_0 = T.cast(T.Any, env.shared.opts)  #204 (line in Coconut source)
                _coconut_where_key_0 = _put_key(env, _own_key(env))  #205 (line in Coconut source)


                return _coconut_tail_call_of((seqM))(IO(lambda: _save(_key_directory(_root(_coconut_where_opts_0).x, _coconut_where_key_0), _coconut_where_opts_0.shakeSymlink, Kept(_coconut_where_key_0, (_coconut_where_opts_0.shakeVersion, env.version, version), depends, result, tuple(((path, _hash_file(path)) for _, path in local.produces))))), env.shared.diagnostic(lambda: f"History saved for {_shown(env)}"))  # type: ignore  #193 (line in Coconut source)


        if _coconut_match_check_0 is False:  #188 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _save_result:', _coconut_match_args, _coconut_match_kwargs)  #188 (line in Coconut source)




def _own_key(env: Env) -> T.Any:  #204 (line in Coconut source)
    return T.cast(T.Any, topKey(env)).x  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_own_key)  #208 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def _shown(env: Env) -> str:  #211 (line in Coconut source)
    return _coconut_tail_call_of(showKey)(_own_key(env))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #211 (line in Coconut source)


@_coconut_tco  #214 (line in Coconut source)
def _identity(env: Env, key: T.Any, result: Result) -> Maybe[bytes]:  #214 (line in Coconut source)
    return _coconut_tail_call_of(ruleFor(env.shared.rules, key).identity)(key, result.value)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #214 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def _identities(env: Env, local: Local) -> Maybe[_Groups]:  #218 (line in Coconut source)
    _coconut_where_groups_0 = [[  #223 (line in Coconut source)
            (_put_key(env, entry.key), _identity(env, entry.key, T.cast(T.Any, statusOf(entry)).result))  #225 (line in Coconut source)
            for entry in group]  #226 (line in Coconut source)
        for group in flattenDepends(local.depends)]  #228 (line in Coconut source)


    if any(((isinstance)(found, Nothing) for group in _coconut_where_groups_0 for _, found in group)):  #220 (line in Coconut source)
        return nothing  #220 (line in Coconut source)
    return _coconut_tail_call_of(Just)(tuple((tuple(((key, T.cast(T.Any, found).x) for key, found in group)) for group in _coconut_where_groups_0)))  #221 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identities)  #218 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def historyLoad(version: int) -> Action[Maybe[bytes]]:  #232 (line in Coconut source)
    """
    historyLoad :: Int -> Action (Maybe ByteString)
    -- what historySave kept in a build where everything that the rule needed
    --  was the same as it is now, if there was one, once the files that it
    --  made are put back
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((bind))(historyIsEnabled, (lambda enabled: _load_history(version) if enabled else pure(nothing)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyLoad)  #232 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _load_history(version: int) -> Action[Maybe[bytes]]:  #242 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: _look_in(  #242 (line in Coconut source)
        env,  #243 (line in Coconut source)
        version,  #244 (line in Coconut source)
        _put_key(env, _own_key(env)),  #245 (line in Coconut source)
        _key_directory(T.cast(T.Any, _root(env.shared.opts)).x, _put_key(env, _own_key(env))))))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_history)  #242 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _look_in(env: Env, version: int, key: bytes, directory: str) -> Action[Maybe[bytes]]:  #250 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(liftAction(IO(lambda: [  #251 (line in Coconut source)
        kept for kept in map(_load, _kept_in(directory))  #252 (line in Coconut source)
        if kept.key == key and kept.versions == (env.shared.opts.shakeVersion, env.version, version)])),  #253 (line in Coconut source)
        (lambda found: timed(_first_same(env, iter(found))))), _coconut_partial(_restored, env, directory))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look_in)  #250 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def _restored(env: Env, directory: str, found: Maybe[Kept]) -> Action[Maybe[bytes]]:  #257 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #259 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #259 (line in Coconut source)
            return pure(nothing)  #259 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #260 (line in Coconut source)
            kept = _coconut.fields_of(Just)(found)[0]  #260 (line in Coconut source)
            return (seqM)((seqM)(liftAction((seqM)(env.shared.diagnostic(lambda: f"History hit for {_shown(env)}"), IO(  #261 (line in Coconut source)
                lambda: _restore(directory, env.shared.opts.shakeSymlink, kept)))),  #262 (line in Coconut source)
                modifyLocal(_coconut.operator.methodcaller("_replace", depends=reduce(  #263 (line in Coconut source)
                lambda rest, group: (group, rest), T.cast(T.Any, _entries_of(env, kept)).x, ())))),  #264 (line in Coconut source)
                pure(Just(kept.result)))  #265 (line in Coconut source)


        raise _coconut.NotImplementedError  #257 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(env: Env, directory: str, found: Maybe[Kept]) -> None:  #257 (line in Coconut source)
        if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #257 (line in Coconut source)
            pass  #257 (line in Coconut source)
        else:  #257 (line in Coconut source)
            _coconut.match_must_be_total(found)  #257 (line in Coconut source)

else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('3 env, directory, found', {"env": 'Env', "directory": 'str', "found": 'Maybe[Kept]', "return": 'Action[Maybe[bytes]]'})  #258 (line in Coconut source)
    def _restored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #257 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
        if not _coconut_match_check_1:  #259 (line in Coconut source)
            if _coconut_match_args_len == 3:  #259 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing):  #259 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_1 = True  #259 (line in Coconut source)
            if _coconut_match_check_1:  #259 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #259 (line in Coconut source)

        if not _coconut_match_check_1:  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("env" not in _coconut_match_kwargs) and ("directory" not in _coconut_match_kwargs):  #260 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_set_name_directory = _coconut_match_args[1]  #260 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just):  #260 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_7[0]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_1 = True  #260 (line in Coconut source)
            if _coconut_match_check_1:  #260 (line in Coconut source)
                env = _coconut_match_set_name_env  #260 (line in Coconut source)
                directory = _coconut_match_set_name_directory  #260 (line in Coconut source)
                kept = _coconut_match_set_name_kept  #260 (line in Coconut source)

                return _coconut_tail_call_of((seqM))((seqM)(liftAction((seqM)(env.shared.diagnostic(lambda: f"History hit for {_shown(env)}"), IO(  #261 (line in Coconut source)
                    lambda: _restore(directory, env.shared.opts.shakeSymlink, kept)))),  #262 (line in Coconut source)
                    modifyLocal(_coconut.operator.methodcaller("_replace", depends=reduce(  #263 (line in Coconut source)
                    lambda rest, group: (group, rest), T.cast(T.Any, _entries_of(env, kept)).x, ())))),  #264 (line in Coconut source)
                    pure(Just(kept.result)))  #265 (line in Coconut source)



        if _coconut_match_check_1 is False:  #257 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _restored:', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)




@_coconut_tco  #268 (line in Coconut source)
def _entries_of(env: Env, kept: Kept) -> Maybe[T.List[T.Tuple[Entry, ...]]]:  #268 (line in Coconut source)
    _coconut_where_keys_0 = [[_get_key(env, key) for key, _ in group] for group in kept.depends]  #273 (line in Coconut source)


    if any(((isinstance)(key, Nothing) for group in _coconut_where_keys_0 for key in group)):  #270 (line in Coconut source)
        return nothing  #270 (line in Coconut source)
    return _coconut_tail_call_of(Just)([tuple((entryOf(env.shared.database, T.cast(T.Any, key).x) for key in group)) for group in _coconut_where_keys_0])  #271 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries_of)  #268 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _first_same(env: Env, found: T.Iterator[Kept]) -> Action[Maybe[Kept]]:  #276 (line in Coconut source)
    if (kept := next(found, None)) is None:  #278 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #278 (line in Coconut source)
    return _coconut_tail_call_of((bind))(maybe(pure(False), lambda groups: _all_same(env, zip(groups, kept.depends)), _entries_of(env, kept)),  #279 (line in Coconut source)
            (lambda same: pure(Just(kept)) if same else _first_same(env, found)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_same)  #276 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def _all_same(env: Env, groups: T.Iterator[(_coconut.typing.Tuple[T.Tuple[Entry, ...], T.Tuple[(_coconut.typing.Tuple[bytes, bytes]), ...]])]) -> Action[bool]:  #285 (line in Coconut source)
    if (group := next(groups, None)) is None:  #288 (line in Coconut source)
        return _coconut_tail_call_of(pure)(True)  #288 (line in Coconut source)
    return _coconut_tail_call_of((bind))(demandAll(group[0], _failed, False),  #289 (line in Coconut source)
            (lambda failed: _all_same(env, groups) if failed == nothing and all(  #290 (line in Coconut source)
                (_identity(env, entry.key, T.cast(T.Any, statusOf(entry)).result) == Just(wanted)  #291 (line in Coconut source)
                for entry, (_, wanted) in zip(*group))  #292 (line in Coconut source)
            ) else pure(False)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_same)  #285 (line in Coconut source)


def _failed(result: Either[BaseException, Result]) -> bool:  #298 (line in Coconut source)
    return (isinstance)(result, Left)  #298 (line in Coconut source)


# Looking at a shared directory:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #298 (line in Coconut source)


def _directories(opts: ShakeOptions) -> T.List[str]:  #304 (line in Coconut source)
    _coconut_where_root_0 = _root(opts)  #309 (line in Coconut source)


    return [  #305 (line in Coconut source)
        _os.path.join(path, name) for path in ([_coconut_where_root_0.x,] if (isinstance)(_coconut_where_root_0, Just) and _os.path.isdir(_coconut_where_root_0.x) else [])  #306 (line in Coconut source)
        for name in sorted(_os.listdir(path))]  #307 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _describe(env: Env, kept: Kept) -> str:  #312 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("<unknown>", showKey, _get_key(env, kept.key))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #312 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def _listed(env: Env, details: _coconut.typing.Callable[[Kept], (_coconut.typing.Callable[[str], _coconut.typing.Sequence[str]])]) -> Action[Unit]:  #315 (line in Coconut source)
    return _coconut_tail_call_of(liftAction)(  #316 (line in Coconut source)
        (bind)  #324 (line in Coconut source)
        (IO(lambda: [  #316 (line in Coconut source)
        line for directory in _directories(env.shared.opts) for line in [  #317 (line in Coconut source)
            f"Directory: {directory}", *(  #318 (line in Coconut source)
                line for kept in map(_load, _kept_in(directory))  #320 (line in Coconut source)
                for line in [f"  Key: {_describe(env, kept)}", *details(kept)(directory)])]]),  #321 (line in Coconut source)
        _coconut_partial(mapM_, putStrLn)))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #315 (line in Coconut source)


def _checked(directory: str, name: str) -> str:  #327 (line in Coconut source)
    _coconut_where_path_0 = _os.path.join(directory, name)  #333 (line in Coconut source)


#: actionShareList :: Action ()
#: -- prints what's in shakeShare
    return (  #328 (line in Coconut source)
        "Error: cache file does not exist" if not _os.path.isfile(_coconut_where_path_0)  #329 (line in Coconut source)
        else "Error: cache file hash does not match stored hash" if _hash_file(_coconut_where_path_0) != name  #330 (line in Coconut source)
        else "OK")  #331 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #327 (line in Coconut source)


actionShareList: Action[Unit] = (bind)(getEnv, (lambda env: _listed(env, lambda kept:  #338 (line in Coconut source)
    (lambda _: [f"    File: {path}" for path, _name in kept.files]))))  #339 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #338 (line in Coconut source)


#: actionShareSanity :: Action ()
#: -- checks that the files in shakeShare are what they were
actionShareSanity: Action[Unit] = (bind)(getEnv, (lambda env: _listed(env, lambda kept:  #345 (line in Coconut source)
    (lambda directory: [f"    File: {path}\n      {_checked(directory, name)}" for path, name in kept.files]))))  #346 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #345 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def actionShareRemove(parts: _coconut.typing.Sequence[str]) -> Action[Unit]:  #350 (line in Coconut source)
    """
    actionShareRemove :: [String] -> Action ()
    -- removes everything whose key contains one of parts from shakeShare
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: liftAction((bind)(IO(lambda: _remove(env, parts)),  #355 (line in Coconut source)
        (lambda removed: putStrLn(f"Deleted {removed} entries"))))))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionShareRemove)  #350 (line in Coconut source)


def _remove(env: Env, parts: _coconut.typing.Sequence[str]) -> int:  #360 (line in Coconut source)
    found = [  #361 (line in Coconut source)
        directory for directory in _directories(env.shared.opts)  #362 (line in Coconut source)
        if any((part in _describe(env, _load(path)) for path in _kept_in(directory) for part in parts))]  #363 (line in Coconut source)
    consume(map(_shutil.rmtree, found))  #365 (line in Coconut source)
    return len(found)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #360 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #369 (line in Coconut source)
def withHistory(version: int, act: Action[_coconut_typevar_A_0], again: Action[_coconut_typevar_A_0]) -> Action[_coconut_typevar_A_0]:  #369 (line in Coconut source)
    """act, which makes files, or again if they were in shakeShare."""  #370 (line in Coconut source)
    return _coconut_tail_call_of(historyLoad(version).__bind__)(  #371 (line in Coconut source)
        lambda found: again if (isinstance)(found, Just)  #372 (line in Coconut source)
        else act.__bind__(lambda x: (fmap)(lambda _: x, historySave(version, b""))))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHistory)  #369 (line in Coconut source)


__all__ = [  #377 (line in Coconut source)
    "Kept",  #378 (line in Coconut source)
    "kindName",  #379 (line in Coconut source)
    "historyDisable",  #380 (line in Coconut source)
    "historyIsEnabled",  #381 (line in Coconut source)
    "historySave",  #382 (line in Coconut source)
    "historyLoad",  #383 (line in Coconut source)
    "actionShareList",  #384 (line in Coconut source)
    "actionShareSanity",  #385 (line in Coconut source)
    "actionShareRemove",  #386 (line in Coconut source)
    "withHistory"]  #387 (line in Coconut source)
