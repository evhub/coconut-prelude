#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x36a3aa2d

# Compiled with Coconut version 3.4.0-post_dev144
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



import hashlib as _hashlib  #10 (line in Coconut source)
import os as _os  #11 (line in Coconut source)
import shutil as _shutil  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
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



# of all of the rules, of the kind of rule, and of the rule
# the keys that the rule needed and what identified their values
class Kept(_coconut.NamedTuple("Kept", [("key", 'bytes'), ("versions", '(_coconut.typing.Tuple[str, int, int])'), ("depends", '_Groups'), ("result", 'bytes'), ("files", 'T.Tuple[(_coconut.typing.Tuple[str, str]), ...]')])):  #47 (line in Coconut source)
    """What a rule gave when its dependencies were these."""  #56 (line in Coconut source)


    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ('key', 'versions', 'depends', 'result', 'files')  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #47 (line in Coconut source)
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
    return (f"{tp.__module__}.{tp.__qualname__}:{rule.version}")  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kindName)  #70 (line in Coconut source)


def _put_key(env: Env, key: T.Any) -> bytes:  #75 (line in Coconut source)
    _coconut_where_rule_0 = ruleFor(env.shared.rules, key)  #77 (line in Coconut source)


    return kindName(type(key), _coconut_where_rule_0).encode() + b"\0" + _coconut_where_rule_0.binary.putOp(key)  #76 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_key)  #75 (line in Coconut source)


def _get_key(env: Env, data: bytes) -> Maybe[T.Any]:  #80 (line in Coconut source)
    _coconut_where_kind_0, _coconut_where___0, _coconut_where_encoded_0 = data.partition(b"\0")  #87 (line in Coconut source)


    # The directory:


    return next((  #81 (line in Coconut source)
        Just(rule.binary.getOp(_coconut_where_encoded_0))  #82 (line in Coconut source)
        for tp,  #83 (line in Coconut source)
        rule in env.shared.rules.builtinRules.items()  #84 (line in Coconut source)
        if kindName(tp, rule).encode() == _coconut_where_kind_0)  #85 (line in Coconut source)
        , nothing)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get_key)  #80 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def _root(opts: ShakeOptions) -> Maybe[str]:  #93 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #93 (line in Coconut source)
        lambda path: _os.path.join(path, ".shake.cache"),  #94 (line in Coconut source)
        opts.shakeShare)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_root)  #93 (line in Coconut source)


def _kept_in(directory: str) -> T.List[str]:  #98 (line in Coconut source)
    """The files of results in a key's directory, from the newest."""  #99 (line in Coconut source)
    keys = _os.path.join(directory, "_key")  #100 (line in Coconut source)
    return sorted(  #101 (line in Coconut source)
        (_os.path.join(keys, name) for name in _os.listdir(keys) if "." not in name),  #102 (line in Coconut source)
        key=_os.path.getmtime,  #103 (line in Coconut source)
        reverse=True  #104 (line in Coconut source)
        ) if _os.path.isdir(keys) else []  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_in)  #98 (line in Coconut source)


def _load(path: str) -> Kept:  #108 (line in Coconut source)
    with open(path, "rb") as file:  #109 (line in Coconut source)
        return decode(Kept, file.read())  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load)  #108 (line in Coconut source)


def _linked(old: str, new: str) -> bool:  #113 (line in Coconut source)
    try:  #114 (line in Coconut source)
        _os.link(old, new)  #115 (line in Coconut source)
        return True  #116 (line in Coconut source)
    except OSError:  #117 (line in Coconut source)
        return False  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_linked)  #113 (line in Coconut source)


def _delete(path: str) -> None:  #121 (line in Coconut source)
    # (writing to a link would write to what it links to)
    if _os.path.lexists(path):  #123 (line in Coconut source)
        if _os.name == "nt" and not _os.path.islink(path):  #124 (line in Coconut source)
            # (a file that can't be written to can't be removed there either)
            _os.chmod(path, 0o666)  #126 (line in Coconut source)
        _os.remove(path)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_delete)  #121 (line in Coconut source)


def _copy(old: str, new: str, link: bool) -> None:  #130 (line in Coconut source)
    """Copies or links old to new, whatever new was."""  #131 (line in Coconut source)
    _os.makedirs(_os.path.dirname(new) or ".", exist_ok=True)  #132 (line in Coconut source)
    _delete(new)  #133 (line in Coconut source)
    if link and _linked(old, new):  #134 (line in Coconut source)
        # (since whoever changed one of them would change the other)
        consume((_os.chmod(path, _os.stat(path).st_mode & ~0o222) for path in (old, new)))  #136 (line in Coconut source)
    else:  #137 (line in Coconut source)
        _shutil.copy(old, new)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_copy)  #130 (line in Coconut source)


def _write_whole(path: str, write: _coconut.typing.Callable[[str], None]) -> None:  #141 (line in Coconut source)
    """Writes a file so that nobody else sees half of it."""  #142 (line in Coconut source)
    temporary = f"{path}.{_uuid.uuid4().hex}"  #143 (line in Coconut source)
    write(temporary)  #144 (line in Coconut source)
    _os.replace(temporary, path)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_whole)  #141 (line in Coconut source)


def _write_bytes(data: bytes, path: str) -> None:  #148 (line in Coconut source)
    with open(path, "wb") as file:  #149 (line in Coconut source)
        file.write(data)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_bytes)  #148 (line in Coconut source)


def _save(directory: str, link: bool, kept: Kept) -> (_coconut.typing.Tuple[()]):  #153 (line in Coconut source)
    keys = _os.path.join(directory, "_key")  #154 (line in Coconut source)
    _os.makedirs(keys, exist_ok=True)  #155 (line in Coconut source)
    consume(  #156 (line in Coconut source)
        (_write_whole(stored, lambda to: _copy(path, to, link))  #157 (line in Coconut source)
        for path,  #158 (line in Coconut source)
        name in kept.files for stored in [  #159 (line in Coconut source)
            _os.path.join(directory, name),  #160 (line in Coconut source)
        ] if not _os.path.exists(stored)))  #161 (line in Coconut source)
    data = encode(kept)  #163 (line in Coconut source)
    _write_whole(_os.path.join(keys, _hashed(data)), _coconut_partial(_write_bytes, data))  #164 (line in Coconut source)
    return ()  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save)  #153 (line in Coconut source)


def _restore(directory: str, link: bool, kept: Kept) -> (_coconut.typing.Tuple[()]):  #168 (line in Coconut source)
    return ((lambda _: ())(  #173 (line in Coconut source)
        consume(  #169 (line in Coconut source)
            (_copy(_os.path.join(directory, name), path, link)  #170 (line in Coconut source)
            for path, name in kept.files))))  #171 (line in Coconut source)


# In a rule:


#: historyDisable :: Action ()
#: -- the result of this rule isn't kept in shakeShare
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_restore)  #168 (line in Coconut source)


historyDisable: Action[Unit] = modifyLocal(((lambda _coconut_obj: _coconut_obj._replace(history=False)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", history=False)))  #182 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #182 (line in Coconut source)


#: historyIsEnabled :: Action Bool
#: -- whether there's a shakeShare, and this rule hasn't used historyDisable
historyIsEnabled: Action[bool] = (bind)(getEnv,  #187 (line in Coconut source)
    (lambda env: getLocal(  #188 (line in Coconut source)
        lambda local: local.history and (isinstance)(env.shared.opts.shakeShare, Just))))  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _key_directory(root: str, key: bytes) -> str:  #194 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(root, _hashed(key))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_key_directory)  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def historySave(version: int, result: bytes) -> Action[Unit]:  #197 (line in Coconut source)
    """
    historySave :: Int -> ByteString -> Action ()
    -- keeps the result of a rule, for historyLoad in other builds. It has to
    --  be the last thing that the rule does, after it has said which files it
    --  made with produces.
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of((bind))(historyIsEnabled,  #204 (line in Coconut source)
        (lambda enabled: withEnv(_coconut_partial(_save_history, version, result)) if enabled else pure(())))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historySave)  #197 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _save_history(  #209 (line in Coconut source)
    version: int,  #210 (line in Coconut source)
    result: bytes,  #211 (line in Coconut source)
    env: Env  #212 (line in Coconut source)
    ) -> IO[Unit]:  #213 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readIORef(env.local),  #213 (line in Coconut source)
        (lambda local: _save_result(version, result, env, local, _identities(env, local))))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_save_history)  #209 (line in Coconut source)


if TYPE_CHECKING:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    def _save_result(version: int, result: bytes, env: Env, local: Local, depends: Maybe[_Groups]) -> IO[Unit]:  #218 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #218 (line in Coconut source)
            if _coconut.isinstance(depends, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(depends, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #218 (line in Coconut source)
                pass  #218 (line in Coconut source)
            else:  #218 (line in Coconut source)
                _coconut.match_must_be_total(depends)  #218 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #238 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #226 (line in Coconut source)
        if _coconut.is_instance(depends, _coconut_case_instance_0):  #226 (line in Coconut source)
            return env.shared.diagnostic(  #226 (line in Coconut source)
                lambda: f"Dependency with no identity for {_shown(env)}")  #227 (line in Coconut source)
        if not all((_os.path.isfile(path) for _, path in local.produces)):  #235 (line in Coconut source)
            return env.shared.diagnostic(lambda: f"Files that weren't made for {_shown(env)}")  #237 (line in Coconut source)
        if _coconut.isinstance(depends, Just):  # type: ignore  #238 (line in Coconut source)
            _coconut_case_depends_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(depends))[0]  # type: ignore  #238 (line in Coconut source)
            _coconut_where_opts_0 = T.cast(T.Any, env.shared.opts)  #249 (line in Coconut source)
            _coconut_where_key_0 = _put_key(env, _own_key(env))  #250 (line in Coconut source)


            return (seqM)(IO(lambda: _save(_key_directory(_root(_coconut_where_opts_0).x, _coconut_where_key_0), _coconut_where_opts_0.shakeSymlink, Kept(_coconut_where_key_0, (_coconut_where_opts_0.shakeVersion, env.version, version), _coconut_case_depends_0, result, tuple(((path, _hash_file(path)) for _, path in local.produces))))), env.shared.diagnostic(lambda: f"History saved for {_shown(env)}"))  # type: ignore  #238 (line in Coconut source)

        raise _coconut.NotImplementedError  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    @_coconut_tco  #218 (line in Coconut source)
    @_coconut_match_params('5 version, result, env, local, depends', {"version": 'int', "result": 'bytes', "env": 'Env', "local": 'Local', "depends": 'Maybe[_Groups]', "return": 'IO[Unit]'})  #218 (line in Coconut source)
    def _save_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #218 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #218 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #218 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #218 (line in Coconut source)
        if not _coconut_match_check_0:  #226 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("env" not in _coconut_match_kwargs):  #226 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  #226 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[4]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #226 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_0 = True  #226 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #226 (line in Coconut source)
                        _coconut_match_check_0 = None  #226 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #226 (line in Coconut source)
            if _coconut_match_check_0:  #226 (line in Coconut source)
                env = _coconut_match_set_name_env  #226 (line in Coconut source)

                return _coconut_tail_call_of(env.shared.diagnostic)(  #226 (line in Coconut source)
                    lambda: f"Dependency with no identity for {_shown(env)}")  #227 (line in Coconut source)

        if not _coconut_match_check_0:  #229 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("env" not in _coconut_match_kwargs) and ("local" not in _coconut_match_kwargs):  #229 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  #229 (line in Coconut source)
                _coconut_match_set_name_local = _coconut_match_args[3]  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_match_check_0:  #229 (line in Coconut source)
                env = _coconut_match_set_name_env  #229 (line in Coconut source)
                local = _coconut_match_set_name_local  #229 (line in Coconut source)
                if not all((_os.path.isfile(path) for _, path in local.produces)):  #235 (line in Coconut source)

                    return _coconut_tail_call_of(env.shared.diagnostic)(lambda: f"Files that weren't made for {_shown(env)}")  #237 (line in Coconut source)
                else:  #235 (line in Coconut source)
                    _coconut_match_check_0 = False  #229 (line in Coconut source)

        if not _coconut_match_check_0:  # type: ignore  #238 (line in Coconut source)
            if _coconut_match_args_len == 5 and not _coconut_match_kwargs or (_coconut_match_args_len == 5) and ("version" not in _coconut_match_kwargs) and ("result" not in _coconut_match_kwargs) and ("env" not in _coconut_match_kwargs) and ("local" not in _coconut_match_kwargs):  # type: ignore  #238 (line in Coconut source)
                _coconut_match_set_name_version = _coconut_match_args[0]  # type: ignore  #238 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_args[1]  # type: ignore  #238 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[2]  # type: ignore  #238 (line in Coconut source)
                _coconut_match_set_name_local = _coconut_match_args[3]  # type: ignore  #238 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4]  # type: ignore  #238 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  # type: ignore  #238 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #238 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  # type: ignore  #238 (line in Coconut source)
                        _coconut_match_set_name_depends = _coconut_match_temp_3[0]  # type: ignore  #238 (line in Coconut source)
                        if not _coconut_match_kwargs:  # type: ignore  #238 (line in Coconut source)
                            _coconut_match_check_0 = True  # type: ignore  #238 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  # type: ignore  #238 (line in Coconut source)
                        _coconut_match_check_0 = None  # type: ignore  #238 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  # type: ignore  #238 (line in Coconut source)
            if _coconut_match_check_0:  # type: ignore  #238 (line in Coconut source)
                version = _coconut_match_set_name_version  # type: ignore  #238 (line in Coconut source)
                result = _coconut_match_set_name_result  # type: ignore  #238 (line in Coconut source)
                env = _coconut_match_set_name_env  # type: ignore  #238 (line in Coconut source)
                local = _coconut_match_set_name_local  # type: ignore  #238 (line in Coconut source)
                depends = _coconut_match_set_name_depends  # type: ignore  #238 (line in Coconut source)

                _coconut_where_opts_0 = T.cast(T.Any, env.shared.opts)  #249 (line in Coconut source)
                _coconut_where_key_0 = _put_key(env, _own_key(env))  #250 (line in Coconut source)


                return _coconut_tail_call_of((seqM))(IO(lambda: _save(_key_directory(_root(_coconut_where_opts_0).x, _coconut_where_key_0), _coconut_where_opts_0.shakeSymlink, Kept(_coconut_where_key_0, (_coconut_where_opts_0.shakeVersion, env.version, version), depends, result, tuple(((path, _hash_file(path)) for _, path in local.produces))))), env.shared.diagnostic(lambda: f"History saved for {_shown(env)}"))  # type: ignore  #238 (line in Coconut source)


        if not _coconut_match_check_0:  #218 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _save_result', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #218 (line in Coconut source)




def _own_key(env: Env) -> T.Any:  #253 (line in Coconut source)
    return T.cast(T.Any, topKey(env)).x  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_own_key)  #253 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _shown(env: Env) -> str:  #256 (line in Coconut source)
    return _coconut_tail_call_of(showKey)(_own_key(env))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown)  #256 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def _identity(env: Env, key: T.Any, result: Result) -> Maybe[bytes]:  #259 (line in Coconut source)
    return _coconut_tail_call_of(ruleFor(env.shared.rules, key).identity)(key, result.value)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identity)  #259 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def _identities(env: Env, local: Local) -> Maybe[_Groups]:  #263 (line in Coconut source)
    _coconut_where_groups_0 = [[(  #273 (line in Coconut source)
                _put_key(env, entry.key),  #276 (line in Coconut source)
                _identity(env, entry.key, T.cast(T.Any, statusOf(entry)).result))  #277 (line in Coconut source)
            for entry in group]  #279 (line in Coconut source)
        for group in flattenDepends(local.depends)]  #281 (line in Coconut source)


    if any(((isinstance)(found, Nothing) for group in _coconut_where_groups_0 for _, found in group)):  #265 (line in Coconut source)
        return nothing  #264 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #266 (line in Coconut source)
            tuple(  #267 (line in Coconut source)
                (tuple(((key, T.cast(T.Any, found).x) for key, found in group)) for group in _coconut_where_groups_0)))  #268 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_identities)  #263 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def historyLoad(version: int) -> Action[Maybe[bytes]]:  #285 (line in Coconut source)
    """
    historyLoad :: Int -> Action (Maybe ByteString)
    -- what historySave kept in a build where everything that the rule needed
    --  was the same as it is now, if there was one, once the files that it
    --  made are put back
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of((bind))(historyIsEnabled,  #292 (line in Coconut source)
        (lambda enabled: _load_history(version) if enabled else pure(nothing)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(historyLoad)  #285 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _load_history(version: int) -> Action[Maybe[bytes]]:  #297 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: _look_in(  #297 (line in Coconut source)
        env,  #298 (line in Coconut source)
        version,  #299 (line in Coconut source)
        _put_key(env, _own_key(env)),  #300 (line in Coconut source)
        _key_directory(T.cast(T.Any, _root(env.shared.opts)).x, _put_key(env, _own_key(env))))))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_load_history)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _look_in(  #305 (line in Coconut source)
    env: Env,  #306 (line in Coconut source)
    version: int,  #307 (line in Coconut source)
    key: bytes,  #308 (line in Coconut source)
    directory: str  #309 (line in Coconut source)
    ) -> Action[Maybe[bytes]]:  #310 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(liftAction(IO(lambda: [  #311 (line in Coconut source)
        kept for kept in map(_load, _kept_in(directory))  #312 (line in Coconut source)
        if kept.key == key and kept.versions == (  #313 (line in Coconut source)
            env.shared.opts.shakeVersion, env.version, version)])),  #314 (line in Coconut source)
        (lambda found: timed(_first_same(env, iter(found))))), _coconut_partial(_restored, env, directory))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_look_in)  #305 (line in Coconut source)


if TYPE_CHECKING:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    def _restored(env: Env, directory: str, found: Maybe[Kept]) -> Action[Maybe[bytes]]:  #319 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #319 (line in Coconut source)
            if _coconut.isinstance(found, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(found, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #319 (line in Coconut source)
                pass  #319 (line in Coconut source)
            else:  #319 (line in Coconut source)
                _coconut.match_must_be_total(found)  #319 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #321 (line in Coconut source)
        if _coconut.is_instance(found, _coconut_case_instance_1):  #321 (line in Coconut source)
            return pure(nothing)  #321 (line in Coconut source)
        if _coconut.isinstance(found, Just):  #322 (line in Coconut source)
            kept = _coconut.data_fields_tuple(_coconut.fields_of(Just)(found))[0]  #322 (line in Coconut source)
            return (seqM)((seqM)(liftAction((seqM)(env.shared.diagnostic(lambda: f"History hit for {_shown(env)}"), IO(  #323 (line in Coconut source)
                lambda: _restore(directory, env.shared.opts.shakeSymlink, kept)))),  #324 (line in Coconut source)
                modifyLocal(_coconut.operator.methodcaller("_replace", depends=reduce(  #325 (line in Coconut source)
                lambda rest, group: (group, rest), T.cast(T.Any, _entries_of(env, kept)).x, ())))),  #326 (line in Coconut source)
                pure(Just(kept.result)))  #327 (line in Coconut source)


        raise _coconut.NotImplementedError  #319 (line in Coconut source)
else:  #319 (line in Coconut source)
    @_coconut_tco  #319 (line in Coconut source)
    @_coconut_match_params('3 env, directory, found', {"env": 'Env', "directory": 'str', "found": 'Maybe[Kept]', "return": 'Action[Maybe[bytes]]'})  #319 (line in Coconut source)
    def _restored(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #319 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
        if not _coconut_match_check_1:  #321 (line in Coconut source)
            if _coconut_match_args_len == 3:  #321 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #321 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_1 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #321 (line in Coconut source)
                        _coconut_match_check_1 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #321 (line in Coconut source)
            if _coconut_match_check_1:  #321 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #321 (line in Coconut source)

        if not _coconut_match_check_1:  #322 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("env" not in _coconut_match_kwargs) and ("directory" not in _coconut_match_kwargs):  #322 (line in Coconut source)
                _coconut_match_set_name_env = _coconut_match_args[0]  #322 (line in Coconut source)
                _coconut_match_set_name_directory = _coconut_match_args[1]  #322 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[2]  #322 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #322 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #322 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #322 (line in Coconut source)
                        _coconut_match_set_name_kept = _coconut_match_temp_7[0]  #322 (line in Coconut source)
                        if not _coconut_match_kwargs:  #322 (line in Coconut source)
                            _coconut_match_check_1 = True  #322 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #322 (line in Coconut source)
                        _coconut_match_check_1 = None  #322 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #322 (line in Coconut source)
            if _coconut_match_check_1:  #322 (line in Coconut source)
                env = _coconut_match_set_name_env  #322 (line in Coconut source)
                directory = _coconut_match_set_name_directory  #322 (line in Coconut source)
                kept = _coconut_match_set_name_kept  #322 (line in Coconut source)

                return _coconut_tail_call_of((seqM))((seqM)(liftAction((seqM)(env.shared.diagnostic(lambda: f"History hit for {_shown(env)}"), IO(  #323 (line in Coconut source)
                    lambda: _restore(directory, env.shared.opts.shakeSymlink, kept)))),  #324 (line in Coconut source)
                    modifyLocal(_coconut.operator.methodcaller("_replace", depends=reduce(  #325 (line in Coconut source)
                    lambda rest, group: (group, rest), T.cast(T.Any, _entries_of(env, kept)).x, ())))),  #326 (line in Coconut source)
                    pure(Just(kept.result)))  #327 (line in Coconut source)



        if not _coconut_match_check_1:  #319 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _restored', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #319 (line in Coconut source)




@_coconut_tco  #330 (line in Coconut source)
def _entries_of(env: Env, kept: Kept) -> Maybe[T.List[T.Tuple[Entry, ...]]]:  #330 (line in Coconut source)
    _coconut_where_keys_0 = [[_get_key(env, key) for key, _ in group] for group in kept.depends]  #341 (line in Coconut source)


    if any(((isinstance)(key, Nothing) for group in _coconut_where_keys_0 for key in group)):  #331 (line in Coconut source)
        return nothing  #331 (line in Coconut source)
    return _coconut_tail_call_of(Just)([  #332 (line in Coconut source)
                tuple(  #334 (line in Coconut source)
                    (entryOf(env.shared.database, T.cast(T.Any, key).x) for key in group)) for group in _coconut_where_keys_0])  #335 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_entries_of)  #330 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _first_same(env: Env, found: T.Iterator[Kept]) -> Action[Maybe[Kept]]:  #344 (line in Coconut source)
    if (kept := next(found, None)) is None:  #345 (line in Coconut source)
        return _coconut_tail_call_of(pure)(nothing)  #345 (line in Coconut source)
    return _coconut_tail_call_of((bind))(maybe(pure(False), lambda groups: _all_same(env, zip(groups, kept.depends)), _entries_of(env, kept)),  #346 (line in Coconut source)
            (lambda same: pure(Just(kept)) if same else _first_same(env, found)))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_same)  #344 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def _all_same(  #352 (line in Coconut source)
    env: Env,  #353 (line in Coconut source)
    groups: T.Iterator[(_coconut.typing.Tuple[T.Tuple[Entry, ...], T.Tuple[(_coconut.typing.Tuple[bytes, bytes]), ...]])]  #354 (line in Coconut source)
    ) -> Action[bool]:  #355 (line in Coconut source)
    # (what's needed later might depend on what's earlier, so this goes in order)
    if (group := next(groups, None)) is None:  #358 (line in Coconut source)
        return _coconut_tail_call_of(pure)(True)  #358 (line in Coconut source)
    return _coconut_tail_call_of((bind))(demandAll(group[0], _failed, False),  #359 (line in Coconut source)
            (lambda failed: _all_same(env, groups) if failed == nothing and all(  #360 (line in Coconut source)
                (_identity(env, entry.key, T.cast(T.Any, statusOf(entry)).result) == Just(  #361 (line in Coconut source)
                    wanted)  #362 (line in Coconut source)
                for entry, (_, wanted) in zip(*group))  #364 (line in Coconut source)
            ) else pure(False)))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_all_same)  #352 (line in Coconut source)


def _failed(result: Either[BaseException, Result]) -> bool:  #370 (line in Coconut source)
    return (isinstance)(result, Left)  #370 (line in Coconut source)


# Looking at a shared directory:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failed)  #370 (line in Coconut source)


def _directories(opts: ShakeOptions) -> T.List[str]:  #376 (line in Coconut source)
    _coconut_where_root_0 = _root(opts)  #383 (line in Coconut source)


    return [  #377 (line in Coconut source)
        _os.path.join(path, name) for path in (  #378 (line in Coconut source)
            [_coconut_where_root_0.x,] if (isinstance)(_coconut_where_root_0, Just) and _os.path.isdir(_coconut_where_root_0.x) else [])  #379 (line in Coconut source)
        for name in sorted(_os.listdir(path))]  #381 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directories)  #376 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def _describe(env: Env, kept: Kept) -> str:  #386 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #386 (line in Coconut source)
        "<unknown>", showKey, _get_key(env, kept.key))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_describe)  #386 (line in Coconut source)


@_coconut_tco  #391 (line in Coconut source)
def _listed(env: Env, details: _coconut.typing.Callable[[Kept], (_coconut.typing.Callable[[str], _coconut.typing.Sequence[str]])]) -> Action[Unit]:  #391 (line in Coconut source)
    return _coconut_tail_call_of(liftAction)(  #392 (line in Coconut source)
        (bind)  #400 (line in Coconut source)
        (IO(lambda: [  #392 (line in Coconut source)
        line for directory in _directories(env.shared.opts) for line in [  #393 (line in Coconut source)
            f"Directory: {directory}", *(  #394 (line in Coconut source)
                line for kept in map(_load, _kept_in(directory))  #396 (line in Coconut source)
                for line in [f"  Key: {_describe(env, kept)}", *details(kept)(directory)])]]),  #397 (line in Coconut source)
        _coconut_partial(mapM_, putStrLn)))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_listed)  #391 (line in Coconut source)


def _checked(directory: str, name: str) -> str:  #403 (line in Coconut source)
    _coconut_where_path_0 = _os.path.join(directory, name)  #410 (line in Coconut source)


    #: actionShareList :: Action ()
    #: -- prints what's in shakeShare
    return ("Error: cache file does not exist" if not _os.path.isfile(_coconut_where_path_0)  #404 (line in Coconut source)
        else "Error: cache file hash does not match stored hash" if _hash_file(  #405 (line in Coconut source)
        _coconut_where_path_0) != name  #407 (line in Coconut source)
        else "OK")  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #403 (line in Coconut source)


actionShareList: Action[Unit] = (bind)(getEnv, (lambda env: _listed(env, lambda kept:  #415 (line in Coconut source)
    (lambda _: [f"    File: {path}" for path, _name in kept.files]))))  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #415 (line in Coconut source)


#: actionShareSanity :: Action ()
#: -- checks that the files in shakeShare are what they were
actionShareSanity: Action[Unit] = (bind)(getEnv, (lambda env: _listed(env, lambda kept:  #422 (line in Coconut source)
    (lambda directory: [  #423 (line in Coconut source)
        f"    File: {path}\n      {_checked(directory, name)}"  #424 (line in Coconut source)
        for path, name in kept.files]))))  #425 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #422 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def actionShareRemove(parts: _coconut.typing.Sequence[str]) -> Action[Unit]:  #430 (line in Coconut source)
    """
    actionShareRemove :: [String] -> Action ()
    -- removes everything whose key contains one of parts from shakeShare
    """  #434 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getEnv, (lambda env: liftAction((bind)(IO(lambda: _remove(env, parts)),  #435 (line in Coconut source)
        (lambda removed: putStrLn(f"Deleted {removed} entries"))))))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(actionShareRemove)  #430 (line in Coconut source)


def _remove(env: Env, parts: _coconut.typing.Sequence[str]) -> int:  #440 (line in Coconut source)
    found = [  #441 (line in Coconut source)
        directory for directory in _directories(env.shared.opts)  #442 (line in Coconut source)
        if any(  #443 (line in Coconut source)
            (part in _describe(env, _load(path))  #444 (line in Coconut source)
            for path in _kept_in(directory)  #445 (line in Coconut source)
            for part in parts))]  #446 (line in Coconut source)
    consume(map(_shutil.rmtree, found))  #449 (line in Coconut source)
    return len(found)  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove)  #440 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #453 (line in Coconut source)

@_coconut_tco  #454 (line in Coconut source)
def withHistory(version: int, act: Action[_coconut_typevar_A_0], again: Action[_coconut_typevar_A_0]) -> Action[_coconut_typevar_A_0]:  #453 (line in Coconut source)
    """act, which makes files, or again if they were in shakeShare."""  #454 (line in Coconut source)
    return _coconut_tail_call_of(historyLoad(version).__bind__)(  #455 (line in Coconut source)
        lambda found: again if (isinstance)(found, Just)  #456 (line in Coconut source)
        else act.__bind__(lambda x: (fmap)(lambda _: x, historySave(version, b""))))  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withHistory)  #453 (line in Coconut source)


__all__ = [  #461 (line in Coconut source)
    "Kept",  #462 (line in Coconut source)
    "kindName",  #463 (line in Coconut source)
    "historyDisable",  #464 (line in Coconut source)
    "historyIsEnabled",  #465 (line in Coconut source)
    "historySave",  #466 (line in Coconut source)
    "historyLoad",  #467 (line in Coconut source)
    "actionShareList",  #468 (line in Coconut source)
    "actionShareSanity",  #469 (line in Coconut source)
    "actionShareRemove",  #470 (line in Coconut source)
    "withHistory"]  #471 (line in Coconut source)
